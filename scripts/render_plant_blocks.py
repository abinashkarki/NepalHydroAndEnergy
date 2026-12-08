#!/usr/bin/env python3
"""Render generated data blocks into plant entity pages (plan Phase 1).

Each block lives in its own marker pair::

    <!-- generated:NAME:start -->
    ...
    <!-- generated:NAME:end -->

Blocks (all rendered only from repo CSVs; a block with no data is not
inserted, and is removed if it was present before):

    status       status badge, plant class, provenance (specs + DoED overlay)
    owner        company, ticker, other plants by the same owner
    grid         evacuating substation / line (explicit joins only)
    performance  fiscal-year delivered vs design table
    timeline     dated events (data/project_events.csv)
    blockers     data/project_blockers.csv
    hazards      2026 flood register, past hazard events, explicitly-joined GLOF lakes
    specs        (solar pages only) data/solar_project_specs.csv

Prose outside the markers is never rewritten. Hydro ``generated:specs`` and
``generated:sources`` blocks stay owned by ``gen_wiki_stubs.py``.

Optional inputs (the code degrades gracefully when absent): the Phase 0
columns ``plant_class, owner_company_slug, nepse_ticker, grid_substation_slug,
ppa_date, ppa_contract_energy_gwh, licence_expiry_bs, original_cod_year`` in
``data/project_specs.csv`` and ``data/listed_hydro_companies.csv`` (Phase 3).

Usage:
  python3 scripts/render_plant_blocks.py                       # dry-run, all plant pages
  python3 scripts/render_plant_blocks.py --report PATH         # write the dry-run report
  python3 scripts/render_plant_blocks.py --write --scope solar # write solar pages only
  python3 scripts/render_plant_blocks.py --write --slugs a,b   # write named pages
  python3 scripts/render_plant_blocks.py --write              # refresh pages that already carry blocks
  python3 scripts/render_plant_blocks.py --check              # fail if a managed page is stale
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gen_wiki_stubs as gws  # noqa: E402
import plant_classify as pc  # noqa: E402

try:  # BS calendar converter; dates are shown AD-only when it is unavailable
    import bs_date  # noqa: E402
except ImportError:  # pragma: no cover
    bs_date = None

ROOT = Path(__file__).resolve().parent.parent
ENTITIES = ROOT / "wiki" / "pages" / "entities"
DATA = ROOT / "data"

BLOCK_ORDER = ["owner", "grid", "performance", "timeline", "blockers", "hazards", "status"]
SOLAR_SPECS = "specs"
ALL_BLOCK_NAMES = BLOCK_ORDER + [SOLAR_SPECS]

# Headings that mark the "late" part of a page (everything after the data
# sections). Performance/timeline/blockers/hazards are inserted before the first
# of these that follows the earlier blocks.
LATE_HEADING_RE = re.compile(
    r"^##\s+(?:significance|why it matters|limitations|controvers|related|see also|notes?\b|sources|references|further reading|what to watch)",
    re.IGNORECASE | re.MULTILINE,
)
H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
MARKER_ANY_RE = re.compile(r"^<!-- generated:(\w+):start -->", re.MULTILINE)


def marker_start(name: str) -> str:
    return f"<!-- generated:{name}:start -->"


def marker_end(name: str) -> str:
    return f"<!-- generated:{name}:end -->"


def block_re(name: str) -> re.Pattern[str]:
    return re.compile(re.escape(marker_start(name)) + r".*?" + re.escape(marker_end(name)), re.DOTALL)


# --------------------------------------------------------------------------- #
#  Data loading                                                                #
# --------------------------------------------------------------------------- #
def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return [
            {k.strip(): (v or "").strip() for k, v in row.items() if k is not None and k.strip()}
            for row in csv.DictReader(fh)
        ]


def split_list(value: str | None) -> list[str]:
    return [p.strip() for p in re.split(r"[;|]", value or "") if p.strip()]


def to_float(value: str | None) -> float | None:
    try:
        return float(str(value).replace(",", "")) if str(value or "").strip() else None
    except ValueError:
        return None


def slugify(value: str) -> str:
    return gws.slugify(value)


@dataclass
class PlantData:
    """All repo inputs, keyed for per-slug lookup. Build with ``load_data``."""

    specs: dict[str, dict] = field(default_factory=dict)
    solar: dict[str, dict] = field(default_factory=dict)
    overlay_by_slug: dict[str, dict] = field(default_factory=dict)
    events: dict[str, list[dict]] = field(default_factory=dict)
    blockers: dict[str, list[dict]] = field(default_factory=dict)
    perf: dict[str, list[dict]] = field(default_factory=dict)
    flood: dict[str, list[dict]] = field(default_factory=dict)
    hazard_events: dict[str, list[dict]] = field(default_factory=dict)
    glof_by_slug: dict[str, list[dict]] = field(default_factory=dict)
    substations: dict[str, dict] = field(default_factory=dict)
    grid_conn: dict[str, list[dict]] = field(default_factory=dict)
    corridors: dict[str, list[dict]] = field(default_factory=dict)
    companies: dict[str, dict] = field(default_factory=dict)
    company_by_plant: dict[str, dict] = field(default_factory=dict)
    known_slugs: set[str] = field(default_factory=set)
    plant_slugs: set[str] = field(default_factory=set)
    source_titles: dict[str, str] = field(default_factory=dict)
    aliases: dict[str, str] = field(default_factory=dict)


# Only these bases are rendered; "inferred-excluded" rows document name-only
# matches that were deliberately not published.
GRID_RENDER_BASES = {"stated", "ppa-connection-point"}
GRID_BASIS_LABEL = {"stated": "Stated in source", "ppa-connection-point": "PPA connection point"}


def index_by(rows: list[dict], key: str) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        if r.get(key):
            out[r[key]].append(r)
    return dict(out)


def resolve_name_slug(name: str, plant_slugs: set[str], aliases: dict[str, str]) -> str:
    """Exact name -> page-slug match (no fuzzy matching)."""
    s = slugify(gws.clean_project_name(name))
    s = aliases.get(s, s)
    return s if s in plant_slugs else ""


def build_overlay_index(
    rows: list[dict], specs: dict[str, dict], plant_slugs: set[str], aliases: dict[str, str]
) -> dict[str, dict]:
    """DoED status overlay rows -> one row per page slug.

    A row is attached only when its name maps to a page slug exactly and it is
    not 'unmatched'. When several rows map to one slug, the one whose capacity
    agrees with the specs row (within 1 MW) wins; ambiguous slugs are dropped.
    """
    cands: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        if r.get("match_status") == "unmatched":
            continue
        slug = resolve_name_slug(r.get("local_project", ""), plant_slugs, aliases)
        if slug:
            cands[slug].append(r)
    out: dict[str, dict] = {}
    for slug, rs in cands.items():
        if len(rs) == 1:
            out[slug] = rs[0]
            continue
        cap = to_float((specs.get(slug) or {}).get("capacity_mw"))
        fit = []
        for r in rs:
            lcap = to_float(r.get("local_capacity_mw"))
            if cap is not None and lcap is not None and abs(lcap - cap) <= 1.0:
                fit.append(r)
        if len(fit) == 1:
            out[slug] = fit[0]
    return out


def normalise_perf_rows(plant_rows: list[dict], nepse_rows: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for r in plant_rows:
        slug = r.get("project_slug", "")
        if not slug or not r.get("fiscal_year_ad"):
            continue
        out[slug].append({
            "fy": r["fiscal_year_ad"], "fy_bs": "",
            "design": to_float(r.get("contracted_or_design_gwh")),
            "actual": to_float(r.get("actual_generation_gwh")),
            "plf": to_float(r.get("implied_plf_pct")),
            "cap_mw": to_float(r.get("installed_capacity_mw")),
            "source_slug": r.get("source_slug", ""), "locator": r.get("source_locator", ""),
            "verified_on": r.get("verified_on", ""), "confidence": r.get("confidence", ""),
            "origin": "plant_annual_generation",
        })
    for r in nepse_rows:
        slug = r.get("project_slug", "")
        if not slug or not r.get("fiscal_year_ad"):
            continue
        out[slug].append({
            "fy": r["fiscal_year_ad"], "fy_bs": r.get("fiscal_year_bs", ""),
            "design": to_float(r.get("contracted_or_design_gwh")),
            "actual": to_float(r.get("actual_generation_gwh")),
            "plf": None,
            "cap_mw": to_float(r.get("installed_mw")),
            "source_slug": r.get("source_slug", ""), "locator": r.get("source_locator", ""),
            "verified_on": r.get("verified_on", ""), "confidence": r.get("confidence", ""),
            "origin": "nepse_hydro_performance",
        })
    return dict(out)


def load_data(root: Path = ROOT) -> PlantData:
    d = root / "data"
    pd = PlantData()
    pd.specs = {r["slug"]: r for r in read_csv(d / "project_specs.csv") if r.get("slug")}
    pd.solar = {r["slug"]: r for r in read_csv(d / "solar_project_specs.csv") if r.get("slug")}
    ents = root / "wiki" / "pages"
    for cat in ("entities", "concepts", "syntheses", "claims", "sources", "data"):
        folder = ents / cat
        if folder.is_dir():
            pd.known_slugs.update(p.stem for p in folder.glob("*.md"))
    alias_path = root / "wiki" / "explorer" / "shared" / "hydropower-slug-aliases.json"
    pd.aliases = json.loads(alias_path.read_text(encoding="utf-8")) if alias_path.exists() else {}
    index_path = root / "wiki" / "explorer" / "shared" / "wiki-page-index.json"
    if index_path.exists():
        pd.source_titles = json.loads(index_path.read_text(encoding="utf-8")).get("slugToTitle", {})
    entity_slugs = {p.stem for p in (ents / "entities").glob("*.md")} if (ents / "entities").is_dir() else set()
    pd.plant_slugs = entity_slugs
    overlay = read_csv(d / "processed" / "tables" / "doed_project_status_overlay.csv")
    pd.overlay_by_slug = build_overlay_index(overlay, pd.specs, entity_slugs, pd.aliases)
    pd.events = index_by(read_csv(d / "project_events.csv"), "project_slug")
    pd.blockers = index_by(read_csv(d / "project_blockers.csv"), "project_slug")
    pd.perf = normalise_perf_rows(read_csv(d / "plant_annual_generation.csv"),
                                  read_csv(d / "nepse_hydro_performance.csv"))
    for r in read_csv(d / "flood_2026_08_impact_register.csv"):
        # Prefer the curated project_slug column; fall back to exact name matching.
        slug = r.get("project_slug", "")
        if slug not in entity_slugs:
            slug = (resolve_name_slug(r.get("match_name", ""), entity_slugs, pd.aliases)
                    or resolve_name_slug(r.get("project", ""), entity_slugs, pd.aliases))
        if slug:
            pd.flood.setdefault(slug, []).append(r)
    pd.hazard_events = index_by(read_csv(d / "infrastructure_hazard_events.csv"), "asset_slug")
    # GLOF: lake -> plant links come from downstream_hydro_exposure, labelled by
    # exposure_basis (river-network-derived by scripts/derive_glof_downstream_exposure.py).
    for r in read_csv(d / "glof_dangerous_lakes.csv"):
        for s in split_list(r.get("downstream_hydro_exposure")):
            pd.glof_by_slug.setdefault(s, []).append(r)
    pd.substations = {r["slug"]: r for r in read_csv(d / "substation_specs.csv") if r.get("slug")}
    pd.grid_conn = index_by(
        [r for r in read_csv(d / "plant_grid_connections.csv") if r.get("basis") in GRID_RENDER_BASES],
        "project_slug")
    pd.corridors = index_by(read_csv(d / "corridor_specs.csv"), "slug")
    for r in read_csv(d / "listed_hydro_companies.csv"):
        if r.get("company_slug"):
            pd.companies[r["company_slug"]] = r
            plants = split_list(r.get("plants") or r.get("plants_owned") or r.get("project_slugs"))
            for p in plants:
                pd.company_by_plant[p] = r
    return pd


# --------------------------------------------------------------------------- #
#  Formatting helpers                                                          #
# --------------------------------------------------------------------------- #
def cell(value: object) -> str:
    return re.sub(r"\s+", " ", str(value if value is not None else "")).replace("|", "\\|").strip()


def fmt_num(v: float | None, places: int = 2) -> str:
    if v is None:
        return "—"
    s = f"{v:,.{places}f}"
    return s.rstrip("0").rstrip(".") if "." in s else s


def link_source(slug: str, data: PlantData) -> str:
    if not slug:
        return ""
    if slug in data.known_slugs:
        return f"[[{slug}]]"
    return cell(slug)


def md_link(url: str, title: str) -> str:
    title = cell(title) or url
    return f"[{title}]({url})" if re.match(r"^https?://", url or "") else title


ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def fmt_date(value: str | None) -> str:
    """'YYYY-MM-DD' -> 'YYYY-MM-DD (BS YYYY-MM-DD)' when the BS date is computable."""
    v = (value or "").strip()
    if bs_date is None or not ISO_DATE_RE.match(v):
        return cell(v)
    try:
        y, m, d = bs_date.ad_to_bs(dt.date.fromisoformat(v))
    except (ValueError, KeyError):
        return cell(v)
    return f"{v} (BS {y}-{m:02d}-{d:02d})"


def table(headers: list[str], rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def norm_heading(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


# --------------------------------------------------------------------------- #
#  Context                                                                     #
# --------------------------------------------------------------------------- #
@dataclass
class Context:
    slug: str
    title: str
    tags: list[str]
    generator: str
    data: PlantData
    hand_h2: set[str]
    specs: dict
    solar: dict
    plant_class: str
    status: str
    hand_topics: dict = field(default_factory=dict)
    skip: set = field(default_factory=set)


FRONT_RE = re.compile(r"\A---\n(.*?)\n---", re.DOTALL)


def parse_front(text: str) -> dict[str, str]:
    m = FRONT_RE.match(text)
    front = m.group(1) if m else ""
    out: dict[str, str] = {}
    for key in ("title", "generator", "tags", "plant_blocks_skip"):
        mm = re.search(rf"^{key}:\s*(.+?)\s*$", front, re.MULTILINE)
        out[key] = mm.group(1).strip().strip('"').strip("'") if mm else ""
    return out


def parse_tags(raw: str) -> list[str]:
    raw = raw.strip()
    if raw.startswith("["):
        raw = raw[1:-1] if raw.endswith("]") else raw[1:]
    return [t.strip().strip('"').strip("'") for t in raw.split(",") if t.strip()]


def strip_generated(text: str) -> str:
    for name in ALL_BLOCK_NAMES + ["sources"]:
        text = block_re(name).sub("", text)
    return text


def hand_headings(text: str) -> set[str]:
    """Normalised H2 headings written by hand (outside generated blocks)."""
    body = strip_generated(text)
    return {norm_heading(h) for h in H2_RE.findall(body)}


# Hand-written H2 headings that cover the same ground as a generated block.
TOPIC_HEADINGS: dict[str, re.Pattern[str]] = {
    "status": re.compile(r"^(?:current )?status\b"),
    "timeline": re.compile(r"^(?:recent updates|timeline|chronology|performance timeline)\b"),
    "blockers": re.compile(r"^blockers\b"),
    "performance": re.compile(r"^(?:generation |plant )?performance(?:\s+timeline)?\b(?!\s+(?:of|vs))"),
}
TABLE_RE = re.compile(r"^\s*\|.*\|\s*\n\s*\|[\s:|-]+\|", re.MULTILINE)


@dataclass
class HandSection:
    h2: str          # normalised heading
    start: int       # offset of the H2 line
    end: int         # offset of the next H2 (or EOF), generated blocks included
    has_table: bool


def hand_sections(text: str) -> dict[str, HandSection]:
    """Hand-written H2 sections that match a generated-block topic (first match wins)."""
    masked = strip_generated_keep_len(text)
    heads = list(re.finditer(r"^##\s+(.+?)\s*$", masked, re.MULTILINE))
    out: dict[str, HandSection] = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(masked)
        norm = norm_heading(m.group(1))
        for topic, rx in TOPIC_HEADINGS.items():
            if topic not in out and rx.match(norm):
                out[topic] = HandSection(norm, m.start(), end, bool(TABLE_RE.search(masked[m.end():end])))
    return out


def parse_skip(raw: str) -> set[str]:
    return {t for t in parse_tags(raw) if t in BLOCK_ORDER}


TOPIC_H3_LABELS = {
    "owner": "Ownership",
    "grid": "Grid Connection",
    "performance": "Generation Record",
    "timeline": "Key Dates",
    "blockers": "Tracked Blockers",
    "hazards": "Hazard Exposure",
}


def data_h3(ctx: "Context", topic: str) -> str | None:
    """H3 for a block that lands inside a hand-written section (None when there is none)."""
    sec = ctx.hand_topics.get(topic)
    if not sec:
        return None
    return f"### {TOPIC_H3_LABELS.get(topic, 'Recorded Data')}"


def make_context(slug: str, text: str, data: PlantData) -> Context:
    front = parse_front(text)
    tags = parse_tags(front["tags"])
    specs = data.specs.get(slug, {})
    solar = data.solar.get(slug, {})
    plant_class = pc.derive_plant_class(slug, tags, specs or None, solar or None)
    status = pc.derive_status(tags, specs or None, solar or None)
    topics = hand_sections(text)
    # A hand-written section on the same topic that already has a table wins:
    # the generated block is skipped (and removed if present). A hand section
    # without a table hosts the block as an H3 inside it.
    skip = parse_skip(front["plant_blocks_skip"])
    skip |= {t for t, sec in topics.items() if sec.has_table}
    topics = {t: sec for t, sec in topics.items() if not sec.has_table}
    return Context(
        slug=slug, title=front["title"] or slug, tags=tags, generator=front["generator"],
        data=data, hand_h2=hand_headings(text), specs=specs, solar=solar,
        plant_class=plant_class, status=status, hand_topics=topics, skip=skip,
    )


def heading(ctx: Context, h2: str, h3: str, *, group: set[str] | None = None) -> str:
    """H2 unless a hand-written H2 for the same topic already exists."""
    names = {norm_heading(h2)} | (group or set())
    if ctx.hand_h2 & names:
        return f"### {h3}"
    return f"## {h2}"


def pt_head(ctx: Context, h3: str, *, lead: bool) -> str:
    """Heading for the Performance / Timeline section.

    The canonical H2 is "Performance / Timeline". The first block of the pair
    present on the page (``lead``) opens it; the other nests as an H3. If the
    page already has a hand-written H2 for it, only the H3 is emitted.
    """
    if not lead or ctx.hand_h2 & {"performance timeline", "performance", "timeline"}:
        return f"### {h3}"
    return f"## Performance / Timeline\n\n### {h3}"


# --------------------------------------------------------------------------- #
#  Block renderers (pure: Context -> inner markdown or None)                   #
# --------------------------------------------------------------------------- #
DOED_TO_STATUS = {
    "Operating record": "operating",
    "Generation licence": "licensed",
    "Survey licence": "survey",
}


def out_of_service_line(ctx: Context) -> str:
    """Reason, onset date and sources for an out-of-service plant.

    Reads the 2026 flood register row for the page (tier destroyed or severe);
    the onset date is the register-linked hazard event's date, else the row's
    as-of date. Falls back to the specs source note when no register row exists.
    """
    d = ctx.data
    rows = [r for r in d.flood.get(ctx.slug, []) if r.get("status_tier") in {"destroyed", "severe"}]
    if not rows:
        note = ctx.specs.get("source_note", "")
        return "- Out of service: reason and date not recorded in a structured source" + (f" ({note})" if note else "")
    r = rows[0]
    onset = ""
    for evs in d.hazard_events.values():
        for e in evs:
            if "flood_2026_08_impact_register" in e.get("affected_asset_name", "") and e.get("event_date"):
                onset = e["event_date"]
    when = fmt_date(onset) if onset else fmt_date(r.get("as_of"))
    src = ", ".join(link_source(x, d) for x in split_list(r.get("sources")))
    line = (f"- Out of service since {when} ({cell(r.get('status_tier'))}, {cell(r.get('confidence'))}): "
            f"{cell(r.get('impact_summary'))} Latest source dated {fmt_date(r.get('as_of'))}; "
            "no restoration reported in the sources cited")
    return line + (f". Sources: {src}" if src else "")


def render_status(ctx: Context) -> str | None:
    if not ctx.status and not ctx.plant_class:
        return None
    d = ctx.data
    summary_bits = []
    if ctx.status:
        summary_bits.append(pc.status_label(ctx.status))
    if ctx.plant_class:
        summary_bits.append(pc.PLANT_CLASS_LABEL[ctx.plant_class])
    prov: list[str] = []
    row = ctx.specs
    if row.get("status") or row.get("source_note"):
        bits = []
        if row.get("source_note"):
            bits.append(row["source_note"])
        if row.get("last_updated"):
            bits.append(f"as of {row['last_updated']}")
        prov.append("- **Project record:** " + "; ".join(bits) if bits else "- **Project record:** Structured specifications")
    s = ctx.solar
    if s:
        bits = []
        if s.get("source_note"):
            bits.append(s["source_note"])
        if s.get("source_slug"):
            bits.append(f"source {link_source(s['source_slug'], d)}")
        asof = s.get("status_as_of") or s.get("verified_on")
        if asof:
            bits.append(f"as of {asof}")
        if s.get("confidence"):
            bits.append(f"confidence {s['confidence']}")
        prov.append("- **Solar record:** " + "; ".join(bits))
        if s.get("delivery_verification_note"):
            prov.append(f"- **Delivery check:** {s['delivery_verification_note']}")
    ov = d.overlay_by_slug.get(ctx.slug)
    if ov:
        bits = [ov.get("doed_status_display") or "no DoED status"]
        if ov.get("doed_source_updated_on"):
            bits.append(f"table updated {ov['doed_source_updated_on']}")
        bits.append(f"{ov.get('match_status', '')} name match ({ov.get('match_confidence', '')} confidence)")
        line = "- **DoED registry:** " + "; ".join(b for b in bits if b.strip(" ()"))
        mapped = DOED_TO_STATUS.get(ov.get("doed_status_display", ""))
        if mapped and ctx.status and mapped != ctx.status:
            line += ". Curated project specs and DoED registry differ on status; curated value is shown"
        prov.append(line)
    if ctx.status == "out-of-service":
        prov.insert(0, out_of_service_line(ctx))
    if not prov and ctx.status:
        prov.append("- Classified from the page's own description; no structured project record or registry match yet.")
    summary_label = "Verification &amp; Registry Record"
    if summary_bits:
        summary_label += " — " + " · ".join(summary_bits)
    lines = [
        '<details class="wiki-provenance">',
        f"<summary>{summary_label}</summary>",
        "",
        *prov,
        "",
        "</details>",
    ]
    return "\n".join(lines)


def render_timeline(ctx: Context) -> str | None:
    rows = ctx.data.events.get(ctx.slug)
    if not rows:
        return None
    rows = sorted(rows, key=lambda r: (r.get("event_date", ""), r.get("event_id", "")), reverse=True)
    body = []
    for r in rows:
        ev = f"**{cell(r.get('title'))}**"
        if r.get("event_type"):
            ev += f" ({cell(r['event_type'])})"
        if r.get("description"):
            ev += f" — {cell(r['description'])}"
        src = md_link(r.get("source_url", ""), r.get("source_title", ""))
        body.append([fmt_date(r.get("event_date")), ev, cell(r.get("status_after")) or "—", src, cell(r.get("confidence")) or "—"])
    verified = max((r.get("verified_on", "") for r in rows), default="")
    lines = [data_h3(ctx, "timeline") or pt_head(ctx, "Timeline", lead=not has_performance(ctx)), ""]
    lines += table(["Date", "Event", "Status after", "Source", "Confidence"], body)
    if verified:
        lines += ["", f"_Events last verified {verified}._"]
    return "\n".join(lines)


BLOCKER_STATUS_ORDER = {"active": 0, "monitoring": 1, "resolved": 2}


def render_blockers(ctx: Context) -> str | None:
    rows = ctx.data.blockers.get(ctx.slug)
    if not rows:
        return None
    rows = sorted(rows, key=lambda r: (BLOCKER_STATUS_ORDER.get(r.get("status", ""), 9), r.get("category", ""), r.get("blocker_id", "")))
    body = []
    for r in rows:
        body.append([
            cell(r.get("category")), cell(r.get("status")), cell(r.get("blocked_milestone")),
            cell(r.get("description")), cell(r.get("last_verified_date")) or "—",
            md_link(r.get("source_url", ""), r.get("source_title", "")),
        ])
    lines = [data_h3(ctx, "blockers") or heading(ctx, "Blockers & Risks", "Tracked blockers"), ""]
    lines += table(["Category", "Status", "Blocked milestone", "Detail", "Last verified", "Source"], body)
    return "\n".join(lines)


def _confidence_rank(value: str) -> int:
    return {"audited": 5, "regulator": 4, "high": 4, "unaudited-quarterly": 3, "medium": 3,
            "rating-rationale": 2, "low": 2, "secondary": 1}.get((value or "").lower(), 3)


def resolve_performance(ctx: Context) -> tuple[list[dict], list[str]]:
    """De-duplicate by (slug, FY): highest confidence, then latest verified_on.

    Returns (chosen rows sorted by FY, footnotes describing disagreements).
    """
    rows = ctx.data.perf.get(ctx.slug, [])
    by_fy: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_fy[r["fy"]].append(r)
    chosen: list[dict] = []
    notes: list[str] = []
    spec_design = to_float(ctx.specs.get("annual_design_energy_gwh"))
    spec_cap = to_float(ctx.specs.get("capacity_mw"))
    for fy in sorted(by_fy):
        group = sorted(by_fy[fy], key=lambda r: (_confidence_rank(r["confidence"]), r["verified_on"], r["design"] is not None), reverse=True)
        best = dict(group[0])
        if best["design"] is None:
            alt = next((g["design"] for g in group[1:] if g["design"] is not None), None)
            if alt is not None:
                best["design"], best["design_from"] = alt, group[1]["source_slug"]
            elif spec_design is not None:
                best["design"], best["design_from"] = spec_design, "project specs"
        if best["cap_mw"] is None:
            best["cap_mw"] = spec_cap
        chosen.append(best)
        for other in group[1:]:
            diffs = []
            for key, label in (("actual", "delivered"), ("design", "design")):
                a, b = best.get(key), other.get(key)
                if a is not None and b is not None and abs(a - b) > max(0.005 * abs(a), 0.01):
                    diffs.append(f"{label} {fmt_num(b)} GWh vs {fmt_num(a)} GWh shown")
            if diffs:
                notes.append(
                    f"FY {fy}: showing {best['source_slug'] or best['origin']} "
                    f"(confidence {best['confidence'] or 'unstated'}, verified {best['verified_on'] or 'n/a'}); "
                    f"{other['source_slug'] or other['origin']} "
                    f"(confidence {other['confidence'] or 'unstated'}, verified {other['verified_on'] or 'n/a'}) reports "
                    + "; ".join(diffs) + "."
                )
    return chosen, notes


def has_performance(ctx: Context) -> bool:
    chosen, _ = resolve_performance(ctx)
    return any(r["actual"] is not None for r in chosen)


PERF_ORIGIN_LABEL = {
    "plant_annual_generation": "Plant generation register",
    "nepse_hydro_performance": "Listed-company annual report",
}


def render_performance(ctx: Context) -> str | None:
    chosen, notes = resolve_performance(ctx)
    chosen = [r for r in chosen if r["actual"] is not None]
    if not chosen:
        return None
    d = ctx.data
    body = []
    computed_plf = False
    design_from_specs = False
    for r in chosen:
        pct = (r["actual"] / r["design"] * 100) if r["design"] else None
        plf = r["plf"]
        mark = ""
        if plf is None and r["cap_mw"]:
            plf = r["actual"] * 1000 / (r["cap_mw"] * 8760) * 100
            mark, computed_plf = "*", True
        design_cell = fmt_num(r["design"])
        if r.get("design_from") == "project specs":
            design_cell += "†"
            design_from_specs = True
        fy = f"FY {r['fy']}" + (f" ({r['fy_bs']} BS)" if r["fy_bs"] else "")
        body.append([
            fy, design_cell, fmt_num(r["actual"]),
            f"{pct:.1f}%" if pct is not None else "—",
            (f"{plf:.1f}%{mark}" if plf is not None else "—"),
            link_source(r["source_slug"], d) or PERF_ORIGIN_LABEL.get(r["origin"], "Project data"),
        ])
    lines = [data_h3(ctx, "performance") or pt_head(ctx, "Performance", lead=True), ""]
    lines += table(["Fiscal year", "Design (GWh)", "Delivered (GWh)", "% of design", "Implied PLF", "Source"], body)
    foot = []
    if computed_plf:
        foot.append("\\* PLF computed from delivered GWh and installed MW over 8,760 h; source rows without a stated PLF.")
    if design_from_specs:
        foot.append("† Design energy taken from the project specs table, not the source row.")
    foot += notes
    by_loc: dict[str, list[str]] = {}
    for r in chosen:
        if r["locator"]:
            by_loc.setdefault(r["locator"], []).append(r["fy"])
    locs = [f"FY {', '.join(fys)}: {loc}" for loc, fys in by_loc.items()]
    lines.append("")
    for f in foot:
        lines.append(f"- {f}")
    if locs:
        lines.append("- Locators: " + " · ".join(cell(l) for l in locs))
    return "\n".join(lines)


GLOF_BASIS_LABEL = {
    "river-network-derived": "GLOF lake upstream (downstream on the river network; derived, HydroRIVERS)",
    "explicit": "GLOF lake upstream (stated in source)",
}


def render_hazards(ctx: Context) -> str | None:
    d = ctx.data
    rows: list[list[str]] = []
    for r in d.flood.get(ctx.slug, []):
        src = ", ".join(link_source(s, d) for s in split_list(r.get("sources")))
        impact = f"**{cell(r.get('status_tier'))}** — {cell(r.get('impact_summary'))}"
        rows.append([fmt_date(r.get("as_of")), "Flood (Aug 2026 register)", impact, cell(r.get("confidence")) or "—", src or "—"])
    for r in d.hazard_events.get(ctx.slug, []):
        if "flood_2026_08_impact_register" in r.get("affected_asset_name", ""):
            continue  # cross-reference row; detail lives in the register
        impact = cell(r.get("impact_summary"))
        extra = []
        if r.get("outage_days"):
            extra.append(f"outage {r['outage_days']} days")
        if r.get("estimated_damage_npr_m"):
            extra.append(f"damage NPR {r['estimated_damage_npr_m']} m")
        if r.get("estimated_damage_usd_m"):
            extra.append(f"USD {r['estimated_damage_usd_m']} m")
        if extra:
            impact += " (" + "; ".join(extra) + ")"
        rows.append([fmt_date(r.get("event_date")), cell(r.get("hazard_type")).capitalize(), impact,
                     cell(r.get("confidence")) or "—", md_link(r.get("source_url", ""), r.get("source_title", ""))])
    for r in d.glof_by_slug.get(ctx.slug, []):
        lake = r.get("lake_name") or r.get("lake_id")
        basis = r.get("exposure_basis", "")
        label = GLOF_BASIS_LABEL.get(basis, "GLOF lake upstream (basis not stated)")
        impact = (f"ICIMOD-listed potentially dangerous lake {cell(lake)} "
                  f"({cell(r.get('river_basin'))}/{cell(r.get('sub_basin'))}, rank {cell(r.get('rank'))})")
        if basis == "river-network-derived":
            impact += "; indicative river-network proximity, not a flood-routing result"
        rows.append([fmt_date(r.get("verified_on")), label, impact,
                     cell(r.get("confidence")) or "—", link_source(r.get("source_slug", ""), d) or "—"])
    if not rows:
        return None
    rows.sort(key=lambda r: r[0], reverse=True)
    blockers_present = ctx.slug in d.blockers
    if blockers_present:
        head = "### Hazard exposure"
    elif any(TOPIC_HEADINGS["blockers"].match(h) for h in ctx.hand_h2):
        head = "### Hazard exposure"
    else:
        head = "## Blockers & Risks\n\n### Hazard exposure"
    lines = [head, ""]
    lines += table(["Date", "Hazard", "Impact", "Confidence", "Source"], rows)
    note = "_Sources: the 2026 flood impact register and the infrastructure hazard register."
    if any(r.get("exposure_basis") == "river-network-derived" for r in d.glof_by_slug.get(ctx.slug, [])):
        note += (" Glacial-lake links are derived by tracing the river network downstream of each ICIMOD-listed lake "
                 "(HydroRIVERS, 150 km) and are indicative only.")
    lines += ["", note + "_"]
    return "\n".join(lines)


def _sub_line(slug: str, data: PlantData) -> str:
    sub = data.substations.get(slug)
    label = f"[[{slug}]]" if slug in data.known_slugs else slug
    if not sub:
        return f"- Evacuating substation: {label}"
    bits = [sub.get("substation_name") or slug]
    if sub.get("highest_voltage_kv"):
        bits.append(f"{sub['highest_voltage_kv']} kV")
    if sub.get("installed_mva"):
        bits.append(f"{sub['installed_mva']} MVA")
    if sub.get("status"):
        bits.append(f"{sub['status']}" + (f" as of {sub['status_as_of']}" if sub.get("status_as_of") else ""))
    place = ", ".join(x for x in (sub.get("district"), sub.get("province")) if x)
    if place:
        bits.append(place)
    return f"- Evacuating substation: {label} — " + "; ".join(bits)


def _corridor_lines(sub: dict, data: PlantData) -> list[str]:
    out = []
    for cslug in split_list(sub.get("corridor_slugs")):
        segs = data.corridors.get(cslug, [])
        label = f"[[{cslug}]]" if cslug in data.known_slugs else cslug
        if not segs:
            out.append(f"- Line: {label}")
            continue
        names = "; ".join(
            f"{s.get('segment_name') or s.get('corridor_name')} ({s.get('voltage_kv')} kV, {s.get('status')}"
            + (f", {s['length_km']} km" if s.get("length_km") else "") + ")"
            for s in segs
        )
        out.append(f"- Line: {label} — {names}")
    return out


PUBLIC_GRID_BASIS = {
    "grid_substation_slug in project specs": "substation recorded in the project specifications",
    "substation named in solar_project_specs.csv": "substation named in the solar project record",
    "plant named explicitly in substation_specs.csv notes": "plant named explicitly in the substation record",
}


def find_explicit_grid(ctx: Context) -> tuple[list[str], str]:
    """(substation slugs, basis). Explicit joins only; never nearest-neighbour."""
    d = ctx.data
    declared = split_list(ctx.specs.get("grid_substation_slug"))
    if declared:
        return declared, "grid_substation_slug in project specs"
    if ctx.solar and ctx.solar.get("substation"):
        name = ctx.solar["substation"].strip().lower()
        hits = [s for s, r in d.substations.items() if (r.get("substation_name") or "").strip().lower() == name]
        return (hits, "substation named in solar_project_specs.csv") if hits else ([], "")
    names = {n for n in (ctx.title, ctx.slug.replace("-", " ")) if len(n) >= 6}
    hits = []
    for s, r in d.substations.items():
        text = " ".join([r.get("notes", "")])
        # Require the plant to be named as a plant ("Chilime hydropower ..."), not
        # merely as part of a substation or corridor label.
        if any(re.search(rf"(?<![A-Za-z0-9]){re.escape(n)}\s+(?:hydropower|hydroelectric|hydro|HPP|HEP|power\s?(?:house|station|plant)|project|plant)\b",
                         text, re.IGNORECASE) for n in names):
            hits.append(s)
    return hits, "plant named explicitly in substation_specs.csv notes"


def _render_grid_connections(ctx: Context, rows: list[dict]) -> str:
    d = ctx.data
    body = []
    for r in rows:
        sub = r.get("substation_slug", "")
        name = cell(r.get("substation_name") or (d.substations.get(sub, {}).get("substation_name", "")) or sub)
        sub_cell = f"[[{sub}]] ({name})" if sub and sub in d.known_slugs else name
        line = cell(r.get("line_name")) or "—"
        cor = r.get("corridor_slug", "")
        if cor and cor in d.known_slugs:
            line += f" — [[{cor}]]"
        src = link_source(r.get("source_slug", ""), d) or "—"
        if r.get("source_locator"):
            src += f" ({cell(r['source_locator'])})"
        body.append([sub_cell, cell(r.get("connection_voltage_kv")) or "—", line,
                     GRID_BASIS_LABEL.get(r.get("basis", ""), cell(r.get("basis"))), src])
    verified = max((r.get("verified_on", "") for r in rows), default="")
    lines = ["### Grid evacuation", ""]
    lines += table(["Substation", "kV", "Line / corridor", "Basis", "Source"], body)
    if verified:
        lines += ["", f"_Connection points last checked {verified}. Only connections stated in a cited source are shown._"]
    return "\n".join(lines)


def render_grid(ctx: Context) -> str | None:
    d = ctx.data
    conn = d.grid_conn.get(ctx.slug)
    if conn:
        return _render_grid_connections(ctx, conn)
    subs, basis = find_explicit_grid(ctx)
    if not subs:
        if ctx.solar and ctx.solar.get("substation"):
            lines = ["### Grid evacuation", "",
                     f"- Interconnection substation (name as given in the solar record): {cell(ctx.solar['substation'])}",
                     "", "_Source: the solar project registry record; not matched to a row in the substation registry._"]
            return "\n".join(lines)
        return None
    lines = ["### Grid evacuation", ""]
    for s in subs:
        lines.append(_sub_line(s, d))
        sub = d.substations.get(s)
        if sub:
            lines += _corridor_lines(sub, d)
            if sub.get("source_slug"):
                lines.append(f"  - Substation source: {link_source(sub['source_slug'], d)}")
    lines += ["", f"_Basis: {PUBLIC_GRID_BASIS.get(basis, basis)}._"]
    return "\n".join(lines)


def owner_key(ctx_row: dict, is_solar: bool) -> tuple[str, str]:
    """(group key, display name). owner_company_slug first, else slugified developer."""
    if is_solar:
        name = ctx_row.get("owner", "")
        return (slugify(name), name) if name else ("", "")
    ocs = ctx_row.get("owner_company_slug", "")
    dev = ctx_row.get("developer", "")
    if ocs:
        return ocs, dev or ocs
    cleaned = re.sub(r"\(.*?\)", "", dev).strip()
    return (slugify(cleaned), dev) if cleaned else ("", "")


MAX_OTHER_PLANTS = 25

# Company slugs whose wiki page lives under a different slug.
COMPANY_PAGE_ALIASES = {"nepal-electricity-authority": "nea"}


def company_page_slug(company_slug: str, d) -> str:
    """Return the entity page slug for a company, or "" if it has no page."""
    page = COMPANY_PAGE_ALIASES.get(company_slug, company_slug)
    return page if page and page in d.plant_slugs else ""


def render_owner(ctx: Context) -> str | None:
    d = ctx.data
    is_solar = bool(ctx.solar) and not ctx.specs
    row = ctx.solar if is_solar else ctx.specs
    key, display = owner_key(row, is_solar)
    company = d.companies.get(row.get("owner_company_slug", "")) or d.company_by_plant.get(ctx.slug)
    if not key and not company:
        return None
    lines = ["### Ownership", ""]
    name = cell((company or {}).get("company_name") or display)
    company_slug = (company or {}).get("company_slug") or row.get("owner_company_slug", "")
    parts = [f"- Owner / developer: {name}"]
    page = company_page_slug(company_slug, d)
    if page:
        parts[0] = f"- Owner / developer: [[{page}|{name}]]"
    if is_solar and ctx.solar.get("developer_type"):
        parts[0] += f" ({cell(ctx.solar['developer_type'])})"
    ticker = row.get("nepse_ticker") or (company or {}).get("nepse_ticker", "")
    if ticker:
        parts.append(f"- NEPSE ticker: {cell(ticker)}" + (f"; listed {fmt_date(company['listing_date'])}" if company and company.get("listing_date") else ""))
    if company and company.get("parent_group"):
        parts.append(f"- Parent group: {cell(company['parent_group'])}")
    lines += parts
    # Other plants owned by the same company.
    others: dict[str, str] = {}
    pool = d.solar if is_solar else d.specs
    for slug, r in pool.items():
        if slug == ctx.slug or slug not in d.plant_slugs:
            continue
        if r.get("plant_class") == "umbrella":
            continue  # umbrella pages aggregate member plants; listing them double-counts capacity
        k, _ = owner_key(r, is_solar)
        if (key and k == key) or (company and r.get("owner_company_slug") == company.get("company_slug")):
            others[slug] = _plant_summary(r, is_solar)
    if company:
        for s in split_list(company.get("plants") or company.get("plants_owned") or company.get("project_slugs")):
            if s != ctx.slug and s in d.plant_slugs and s not in others and (d.specs.get(s) or {}).get("plant_class") != "umbrella":
                others[s] = _plant_summary(d.specs.get(s) or d.solar.get(s) or {}, s in d.solar and s not in d.specs)
    if others:
        def cap_of(item: tuple[str, str]) -> float:
            row_ = d.specs.get(item[0]) or d.solar.get(item[0]) or {}
            return -(to_float(row_.get("capacity_mw")) or 0.0)
        ordered = sorted(others.items(), key=lambda kv: (cap_of(kv), kv[0]))
        lines += ["", "Other plants owned by this company:", ""]
        for slug, summ in ordered[:MAX_OTHER_PLANTS]:
            lines.append(f"- [[{slug}]]" + (f" — {summ}" if summ else ""))
        if len(ordered) > MAX_OTHER_PLANTS:
            lines.append(f"- … and {len(ordered) - MAX_OTHER_PLANTS} more")
    return "\n".join(lines)


def _plant_summary(row: dict, is_solar: bool) -> str:
    bits = []
    cap = row.get("capacity_mw")
    if cap:
        bits.append(f"{cap} MW")
    st = pc.status_label(pc.norm_status(row.get("status")) or row.get("status"))
    if st:
        bits.append(st.lower())
    return ", ".join(bits)


# --- Solar specs (1.8) ------------------------------------------------------- #
SOLAR_SECTIONS: list[tuple[str, list[tuple[str, str, str]]]] = [
    ("Capacity & output", [
        ("capacity_mwp", "Capacity (DC)", " MWp"),
        ("capacity_mw", "Capacity", " MW"),
        ("capacity_basis", "Capacity basis", ""),
        ("expected_annual_generation_gwh", "Expected annual generation", " GWh"),
        ("expected_generation_basis", "Generation basis", ""),
    ]),
    ("Commercial", [
        ("tariff_npr_kwh", "Tariff", " NPR/kWh"),
        ("procurement_stage", "Procurement stage", ""),
        ("bidder", "Bidder", ""),
    ]),
    ("Location & grid", [
        ("district", "District", ""),
        ("province", "Province", ""),
        ("municipality", "Municipality", ""),
        ("substation", "Substation", ""),
        ("resource_zone", "Resource zone", ""),
        ("siting_archetype", "Siting archetype", ""),
        ("precision_label", "Location precision", ""),
        ("location_basis", "Location basis", ""),
    ]),
    ("Ownership", [
        ("owner", "Owner", ""),
        ("developer_type", "Developer type", ""),
    ]),
    ("Record", [
        ("status", "Status", ""),
        ("status_as_of", "Status as of", ""),
        ("source_note", "Source note", ""),
        ("source_slug", "Source", ""),
        ("confidence", "Confidence", ""),
        ("verified_on", "Verified on", ""),
    ]),
]


def render_solar_specs(ctx: Context, *, h2: bool = True) -> str | None:
    row = ctx.solar
    if not row:
        return None
    sections = []
    for sname, fields in SOLAR_SECTIONS:
        rows = []
        for col, label, suffix in fields:
            val = row.get(col, "")
            if not val:
                continue
            if col == "source_slug":
                disp = link_source(val, ctx.data)
            else:
                disp = cell(val) + suffix
            rows.append(f"| {label} | {disp} |")
        if rows:
            sections.append(f"### {sname}\n\n| Parameter | Value |\n|-----------|-------|\n" + "\n".join(rows))
    if not sections:
        return None
    head = "## Specifications" if h2 else "### Registry Specifications"
    body = "\n\n".join(s if h2 else s.replace("### ", "#### ", 1) for s in sections)
    return head + "\n\n" + body


RENDERERS = {
    "status": render_status,
    "owner": render_owner,
    "grid": render_grid,
    "performance": render_performance,
    "timeline": render_timeline,
    "blockers": render_blockers,
    "hazards": render_hazards,
}


def wrap(name: str, inner: str) -> str:
    return f"{marker_start(name)}\n\n{inner.strip()}\n\n{marker_end(name)}"


def render_all(ctx: Context) -> dict[str, str | None]:
    out: dict[str, str | None] = {n: (None if n in ctx.skip else RENDERERS[n](ctx)) for n in BLOCK_ORDER}
    if ctx.solar:
        out[SOLAR_SPECS] = render_solar_specs(ctx, h2=(ctx.generator != "manual"))
    return out


# --------------------------------------------------------------------------- #
#  Page surgery                                                                #
# --------------------------------------------------------------------------- #
def block_span(text: str, name: str) -> tuple[int, int] | None:
    m = block_re(name).search(text)
    return (m.start(), m.end()) if m else None


def section_end(text: str, start: int) -> int:
    """Index of the next H2 or generated marker after `start` (or EOF)."""
    m = re.compile(r"^(?:##\s|<!-- generated:\w+:start -->)", re.MULTILINE).search(text, start)
    return m.start() if m else len(text)


def find_h2(text: str, pattern: str) -> re.Match[str] | None:
    return re.search(rf"^##\s+(?:{pattern})\b.*$", strip_generated_keep_len(text), re.IGNORECASE | re.MULTILINE)


def strip_generated_keep_len(text: str) -> str:
    """Blank out generated blocks with spaces so offsets stay valid but headings inside vanish."""
    def blank(m: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))
    for name in ALL_BLOCK_NAMES + ["sources"]:
        text = block_re(name).sub(blank, text)
    return text


def first_content_anchor(text: str) -> int:
    """Start of the first H2 or generated marker after the H1 / lead (or EOF)."""
    m = FRONT_RE.match(text)
    start = m.end() if m else 0
    mm = re.compile(r"^(?:##\s|<!-- generated:\w+:start -->)", re.MULTILINE).search(text, start)
    return mm.start() if mm else len(text)


def anchor_end_of_specs(text: str) -> int | None:
    span = block_span(text, "specs")
    if span:
        return span[1]
    m = find_h2(text, "specifications?")
    if m:
        return section_end(text, m.end())
    return None


def hand_section_index(text: str, name: str) -> int | None:
    """End of the hand-written section a block belongs in, or None.

    Blocks of the same section keep canonical order: the index hops over any
    earlier block that already sits at the end of the section.
    """
    if name == "status":
        return None
    topic = "blockers" if name == "hazards" else name
    sec = hand_sections(text).get(topic)
    if not sec:
        return None
    idx = section_end(text, sec.start + 1)
    while True:
        m = re.compile(r"\s*<!-- generated:(\w+):start -->").match(text, idx)
        if not m or m.group(1) not in BLOCK_ORDER or BLOCK_ORDER.index(m.group(1)) >= BLOCK_ORDER.index(name):
            return idx
        sp = block_span(text, m.group(1))
        idx = sp[1] if sp else idx + len(m.group(0))


def insertion_index(text: str, name: str) -> int:
    if name == "status":
        return len(text)
    in_section = hand_section_index(text, name)
    if in_section is not None:
        return in_section
    present_before = []
    for earlier in BLOCK_ORDER[: BLOCK_ORDER.index(name)]:
        sp = block_span(text, earlier)
        if sp:
            present_before.append(sp[1])
    floor_blocks = max(present_before) if present_before else None
    specs_end = anchor_end_of_specs(text)
    if name in ("owner", "grid"):
        cands = [x for x in (floor_blocks, specs_end) if x is not None]
        if cands:
            return max(cands)
        m = find_h2(text, "summary")
        return section_end(text, m.end()) if m else first_content_anchor(text)
    floor_cands = [x for x in (floor_blocks, specs_end) if x is not None]
    floor = max(floor_cands) if floor_cands else 0
    if floor == 0:
        m = find_h2(text, "summary")
        floor = section_end(text, m.end()) if m else first_content_anchor(text)
    masked = strip_generated_keep_len(text)
    late = LATE_HEADING_RE.search(masked, floor)
    if late:
        return late.start()
    sources = block_span(text, "sources")
    if sources and sources[0] >= floor:
        return sources[0]
    return len(text)


def insert_block(text: str, idx: int, block: str) -> str:
    before, after = text[:idx], text[idx:]
    if before and not before.endswith("\n\n"):
        before += "\n" if before.endswith("\n") else "\n\n"
    if not after:
        return before + block + "\n"
    gap = "" if after.startswith("\n\n") else ("\n" if after.startswith("\n") else "\n\n")
    return before + block + gap + after


def remove_block(text: str, name: str) -> str:
    return re.sub(block_re(name).pattern + r"(?:\n\n|\n)?", "", text, count=1, flags=re.DOTALL)


def set_block(text: str, name: str, inner: str | None) -> str:
    """Insert, replace or remove one generated block. Text outside the markers is untouched."""
    present = block_span(text, name)
    if inner is None:
        return remove_block(text, name) if present else text
    block = wrap(name, inner)
    if present:
        return text[: present[0]] + block + text[present[1]:]
    if name == SOLAR_SPECS:
        return text  # handled by migrate_solar_specs
    return insert_block(text, insertion_index(text, name), block)


def migrate_solar_specs(text: str, inner: str | None, generator: str) -> str:
    """Put solar specs inside generated:specs markers.

    auto-stub pages: the hand-format `## Specifications` section is replaced by
    the marker block. manual pages: the hand table is kept as written (it
    carries hand-curated rows the CSV lacks) and the generated block is added
    right after it as an H3.
    """
    present = block_span(text, "specs")
    if inner is None:
        return remove_block(text, "specs") if present else text
    block = wrap("specs", inner)
    if present:
        return text[: present[0]] + block + text[present[1]:]
    masked = strip_generated_keep_len(text)
    m = re.search(r"^##\s+Specifications?\b.*$", masked, re.IGNORECASE | re.MULTILINE)
    if m:
        end = section_end(text, m.end())
        if generator == "manual":
            return insert_block(text, end, block)
        tail = text[end:]
        head = text[: m.start()]
        return head + block + ("\n\n" if tail and not tail.startswith("\n") else "\n") + tail
    return insert_block(text, first_content_anchor(text), block)


def ensure_sources_block(text: str) -> str:
    """Append a generated sources block (from frontmatter) to auto-stub solar pages."""
    if block_span(text, "sources"):
        return text
    slugs = gws.extract_sources_from_frontmatter(text)
    if not slugs:
        return text
    return text.rstrip("\n") + "\n\n" + gws.render_source_block(slugs, gws.load_source_titles()) + "\n"


def move_sources_to_end(text: str) -> str:
    """Generated Sources block goes last among content sections (before trailing generated:status)."""
    sp = block_span(text, "sources")
    if not sp:
        return text
    rest = text[sp[1]:]
    if not block_re("status").sub("", rest).strip():
        return text
    return text[: sp[0]].rstrip("\n") + "\n\n" + rest.strip("\n") + "\n\n" + text[sp[0]: sp[1]] + "\n"


def move_status_to_end(text: str) -> str:
    """Generated verification block goes very last (after Sources)."""
    sp = block_span(text, "status")
    if not sp:
        return text
    rest = text[sp[1]:]
    if not rest.strip():
        return text
    return text[: sp[0]].rstrip("\n") + "\n\n" + rest.strip("\n") + "\n\n" + text[sp[0]: sp[1]] + "\n"


def bump_updated(text: str, today: str) -> str:
    return re.sub(r"^updated:\s*.+$", f"updated: {today}", text, count=1, flags=re.MULTILINE)


def process_page(text: str, slug: str, data: PlantData, *, blocks: set[str] | None = None) -> tuple[str, dict[str, str]]:
    """Return (new_text, {block: 'added'|'updated'|'removed'|'unchanged'})."""
    ctx = make_context(slug, text, data)
    rendered = render_all(ctx)
    actions: dict[str, str] = {}
    new = text
    if SOLAR_SPECS in rendered and (blocks is None or SOLAR_SPECS in blocks):
        before = new
        new = migrate_solar_specs(new, rendered[SOLAR_SPECS], ctx.generator)
        if ctx.generator == "auto-stub":
            new = ensure_sources_block(new)
        actions[SOLAR_SPECS] = ("added" if block_span(before, "specs") is None and block_span(new, "specs")
                                else "updated" if new != before else "unchanged")
    for name in BLOCK_ORDER:
        if blocks is not None and name not in blocks:
            continue
        inner = rendered[name]
        was = block_span(new, name) is not None
        before = new
        new = set_block(new, name, inner)
        if inner is None:
            actions[name] = "removed" if was else "none"
        else:
            actions[name] = "added" if not was else ("updated" if new != before else "unchanged")
    if block_span(new, "sources"):
        moved = move_sources_to_end(new)
        if moved != new:
            actions["sources"] = "moved"
            new = moved
    if block_span(new, "status"):
        moved_status = move_status_to_end(new)
        if moved_status != new:
            if actions.get("status") == "unchanged":
                actions["status"] = "moved"
            new = moved_status
    return new, actions


# --------------------------------------------------------------------------- #
#  Page discovery                                                              #
# --------------------------------------------------------------------------- #
def is_plant_page(slug: str, text: str, data: PlantData) -> bool:
    if slug in data.specs or slug in data.solar:
        return True
    tags = {t.lower() for t in parse_tags(parse_front(text)["tags"])}
    return "project" in tags


def is_managed(text: str) -> bool:
    return any(block_span(text, n) for n in BLOCK_ORDER)


def discover(data: PlantData, root: Path = ROOT) -> list[tuple[str, Path]]:
    out = []
    for p in sorted((root / "wiki" / "pages" / "entities").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        if is_plant_page(p.stem, text, data):
            out.append((p.stem, p))
    return out


def write_report(path: Path, results: list[dict], data: PlantData) -> None:
    counts: dict[str, int] = defaultdict(int)
    for r in results:
        for b, a in r["actions"].items():
            if a in {"added", "updated", "unchanged"}:
                counts[b] += 1
    classes: dict[str, int] = defaultdict(int)
    for r in results:
        classes[r["plant_class"] or "(unclassified)"] += 1
    lines = [
        "# Plant blocks dry-run report",
        "",
        "Generated by `python3 scripts/render_plant_blocks.py --report docs/audits/plant-blocks-dryrun.md`. "
        "Each page lists the blocks that would be present after a write (`add` = not on the page yet, `refresh` = block exists and would change, `same` = exists and current). "
        "The snapshot was taken before any page was written in the Phase 1 branch; the solar pages and the showcase pages `upper-tamakoshi`, `chilime` and `mai` were then written, "
        "and the remaining hydro pages are written after Phase 0 and Phase 1 merge. Block counts below include blocks that would be added to every plant page.",
        "",
        f"Plant pages scanned: {len(results)}.",
        "",
        "## Block coverage (pages that would carry the block)",
        "",
        "| Block | Pages |",
        "|---|---:|",
    ]
    for b in ALL_BLOCK_NAMES:
        if counts.get(b):
            lines.append(f"| `{b}` | {counts[b]} |")
    lines += ["", "## Plant class distribution", "", "| Class | Pages |", "|---|---:|"]
    for c, n in sorted(classes.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"| {c} | {n} |")
    lines += ["", "## Per page", "", "| Page | Class | Add | Refresh | Same | Remove |", "|---|---|---|---|---|---|"]
    for r in results:
        add = ", ".join(b for b, a in r["actions"].items() if a == "added")
        ref = ", ".join(b for b, a in r["actions"].items() if a == "updated")
        same = ", ".join(b for b, a in r["actions"].items() if a == "unchanged")
        rem = ", ".join(b for b, a in r["actions"].items() if a == "removed")
        lines.append(f"| [[{r['slug']}]] | {r['plant_class'] or '—'} | {add or '—'} | {ref or '—'} | {same or '—'} | {rem or '—'} |")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="write pages (default: dry-run)")
    ap.add_argument("--check", action="store_true", help="exit 1 if a page that already carries blocks is stale")
    ap.add_argument("--scope", choices=["all", "solar", "managed"], default=None,
                    help="pages to write (default with --write: managed = pages that already carry blocks)")
    ap.add_argument("--slugs", default="", help="comma-separated slugs to restrict to (overrides scope)")
    ap.add_argument("--blocks", default="", help="comma-separated block names to restrict to")
    ap.add_argument("--report", default="", help="write a markdown dry-run report to this path")
    ap.add_argument("--today", default="", help="override today's date (YYYY-MM-DD) for the updated: stamp")
    args = ap.parse_args(argv)

    data = load_data()
    today = args.today or dt.date.today().isoformat()
    only_slugs = {s for s in args.slugs.split(",") if s}
    only_blocks = {b for b in args.blocks.split(",") if b} or None
    results: list[dict] = []
    stale: list[str] = []
    written = 0
    for slug, path in discover(data):
        text = path.read_text(encoding="utf-8")
        new, actions = process_page(text, slug, data, blocks=only_blocks)
        ctx = make_context(slug, text, data)
        results.append({"slug": slug, "plant_class": ctx.plant_class, "actions": actions})
        managed = is_managed(text) or (slug in data.solar)
        if args.check and managed and new != text:
            stale.append(slug)
        if args.write:
            scope = args.scope or "managed"
            allowed = (
                slug in only_slugs if only_slugs
                else scope == "all" or (scope == "solar" and slug in data.solar) or (scope == "managed" and is_managed(text))
            )
            if allowed and new != text:
                path.write_text(bump_updated(new, today), encoding="utf-8")
                written += 1
    if args.report:
        write_report(ROOT / args.report if not Path(args.report).is_absolute() else Path(args.report), results, data)
    if args.check:
        if stale:
            print("stale plant blocks (run `make plant-blocks WRITE=1`): " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"OK: generated plant blocks are current on managed pages ({len(results)} plant pages scanned)")
        return 0
    tallies: dict[str, int] = defaultdict(int)
    for r in results:
        for b, a in r["actions"].items():
            if a in {"added", "updated"}:
                tallies[b] += 1
    mode = "wrote" if args.write else "[dry-run] would change"
    print(f"{len(results)} plant pages scanned; {mode} blocks: " + (", ".join(f"{b}={n}" for b, n in sorted(tallies.items())) or "none"))
    if args.write:
        print(f"{written} page file(s) written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
