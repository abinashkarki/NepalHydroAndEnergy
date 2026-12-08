#!/usr/bin/env python3
"""Lightweight repository validation for portfolio-facing hygiene."""
from __future__ import annotations

import csv as csv_module
import datetime as dt
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hydropower_status import load_display_points, reconcile_layers_on  # noqa: E402

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parent.parent
WIKI_PAGES = ROOT / "wiki" / "pages"
INDEX = ROOT / "wiki" / "explorer" / "shared" / "wiki-page-index.json"
SEARCH_INDEX = ROOT / "wiki" / "explorer" / "shared" / "wiki-search-index.json"
FACT_INDEX = ROOT / "wiki" / "explorer" / "shared" / "wiki-fact-index.json"
VECTOR_INDEX = ROOT / "wiki" / "explorer" / "shared" / "wiki-vector-index.json"
BACKLINKS = ROOT / "wiki" / "explorer" / "shared" / "wiki-backlinks.json"
MANIFEST = ROOT / "wiki" / "explorer" / "shared" / "layer-manifest.json"
FIGURE_MANIFEST = ROOT / "wiki" / "explorer" / "shared" / "wiki-figure-manifest.json"
BINDINGS = ROOT / "wiki" / "explorer" / "shared" / "bindings.json"
WIKI_INDEX_MD = ROOT / "wiki" / "index.md"
CORE_PAGES = ROOT / "wiki" / "core-pages.json"
PUBLIC_TEXT_FILES = [
    ROOT / "README.md",
    ROOT / "wiki" / "index.md",
    ROOT / "wiki" / "schema.md",
    ROOT / "wiki" / "log.md",
]

WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
FENCED_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
PAGE_CATEGORIES = ["sources", "entities", "concepts", "syntheses", "claims", "data", "interventions"]
FORBIDDEN_TRACKED_PREFIXES = (
    ".playwright-cli/",
    "output/playwright/",
    "tmp/",
    "wiki/explorer/shots/",
    "wiki/explorer/screenshots",
    "wiki/explorer/lib/cesium/",
)
FORBIDDEN_TRACKED_SUFFIXES = (
    ".DS_Store",
    ".404-stub.bak",
    ".backup-proposal2",
)
FORBIDDEN_TRACKED_EXACT = {
    "wiki/explorer/3d-terrain.html",
    "wiki/explorer/3d-terrain.README.md",
    "wiki/explorer/3d-terrain.TESTLOG.md",
}
PUBLIC_FORBIDDEN_PATTERNS = {
    "personal wiki": re.compile(r"\bpersonal wiki\b", re.I),
    "video essay": re.compile(r"\bvideo essay\b", re.I),
    "DeepResearch": re.compile(r"\bDeepResearch\b"),
    "AI provider label": re.compile(r"\b(Hermes|Claude|Codex|Gemini)\b"),
    "auto-generated stub": re.compile(r"\bauto-generated stub\b", re.I),
    "draft instruction": re.compile(r"\badd narrative\b", re.I),
    "internal consistency": re.compile(r"\bfor internal consistency\b", re.I),
    "wiki-internal": re.compile(r"\bwiki-internal\b", re.I),
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"{path.relative_to(ROOT)} is not valid JSON: {exc}")


def strip_ignored_markdown(text: str) -> str:
    text = FENCED_RE.sub(" ", text)
    return INLINE_CODE_RE.sub(" ", text)


def wiki_page_slugs() -> set[str]:
    slugs: set[str] = set()
    for category in PAGE_CATEGORIES:
        for page in (WIKI_PAGES / category).glob("*.md"):
            slugs.add(page.stem)
    return slugs


def validate_wiki_links(slugs: set[str]) -> None:
    broken: list[str] = []
    for category in PAGE_CATEGORIES:
        for page in sorted((WIKI_PAGES / category).glob("*.md")):
            text = strip_ignored_markdown(page.read_text(encoding="utf-8"))
            for match in WIKILINK_RE.finditer(text):
                target = match.group(1).strip()
                if target not in slugs:
                    broken.append(f"{page.relative_to(ROOT)} -> [[{target}]]")
    if broken:
        fail("broken wikilinks:\n" + "\n".join(broken[:50]))


def validate_frontmatter_yaml() -> None:
    """Frontmatter must parse as strict YAML, not only with the tolerant loader.

    Unquoted values containing ": " (e.g. ``title: Layer: Basin``) load in the
    explorer but break standard static-site generators.
    """
    if yaml is None:
        warn("skipping strict frontmatter YAML check because PyYAML is not installed")
        return
    invalid: list[str] = []
    for category in PAGE_CATEGORIES:
        for page in sorted((WIKI_PAGES / category).glob("*.md")):
            match = re.match(r"---\n(.*?)\n---", page.read_text(encoding="utf-8"), re.S)
            if not match:
                continue
            try:
                yaml.safe_load(match.group(1))
            except yaml.YAMLError as exc:
                invalid.append(f"{page.relative_to(ROOT)}: {str(exc).splitlines()[0]}")
    if invalid:
        fail("frontmatter is not valid YAML (quote values containing ': '):\n" + "\n".join(invalid[:50]))


def validate_caches(slugs: set[str]) -> None:
    index = load_json(INDEX)
    if index.get("totalPages") != len(slugs):
        fail(f"wiki-page-index totalPages={index.get('totalPages')} but found {len(slugs)} pages")

    search = load_json(SEARCH_INDEX)
    search_slugs = {p.get("s") for p in search.get("pages", [])}
    if search_slugs != slugs:
        missing = sorted(slugs - search_slugs)
        extra = sorted(search_slugs - slugs)
        msg = []
        if missing:
            msg.append("missing: " + ", ".join(missing[:20]))
        if extra:
            msg.append("extra: " + ", ".join(extra[:20]))
        fail("wiki-search-index slugs do not match wiki pages (" + "; ".join(msg) + ")")
    if search.get("version") != 1 or not search.get("postings") or not search.get("neighbors"):
        fail("wiki-search-index is missing required static search fields")

    facts = load_json(FACT_INDEX)
    if facts.get("version") != 1 or not facts.get("facts"):
        fail("wiki-fact-index is missing required fact fields")
    for fact in facts.get("facts", []):
        slug = fact.get("slug")
        if slug and slug not in slugs:
            fail(f"wiki-fact-index points to missing slug: {slug}")

    vector = load_json(VECTOR_INDEX)
    if vector.get("version") != 1 or not vector.get("chunks"):
        fail("wiki-vector-index is missing required vector fields")
    if vector.get("model", {}).get("dtype") != "int8_unit":
        fail("wiki-vector-index must ship quantized int8 unit vectors")
    vector_pages = {search["pages"][chunk.get("p", -1)]["s"] for chunk in vector.get("chunks", []) if 0 <= chunk.get("p", -1) < len(search["pages"])}
    if not slugs.issubset(vector_pages):
        missing = sorted(slugs - vector_pages)
        fail("wiki-vector-index has no chunks for pages: " + ", ".join(missing[:20]))

    backlinks = load_json(BACKLINKS).get("backlinks", {})
    broken_refs = [
        f"{target} <- {ref.get('slug')}"
        for target, refs in backlinks.items()
        for ref in refs
        if not ref.get("target_exists", False)
    ]
    if broken_refs:
        fail("cached backlinks contain broken refs:\n" + "\n".join(broken_refs[:50]))


def validate_public_index(slugs: set[str]) -> None:
    text = WIKI_INDEX_MD.read_text(encoding="utf-8")
    match = re.search(r"currently indexes\s+(\d+)\s+wiki pages", text)
    if not match:
        fail("wiki/index.md must state the current indexed wiki page count")
    count = int(match.group(1))
    if count != len(slugs):
        fail(f"wiki/index.md says {count} pages but found {len(slugs)} pages")


def validate_public_language() -> None:
    files = list(PUBLIC_TEXT_FILES)
    for category in PAGE_CATEGORIES:
        files.extend(sorted((WIKI_PAGES / category).glob("*.md")))
    offenders: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for label, pattern in PUBLIC_FORBIDDEN_PATTERNS.items():
            for match in pattern.finditer(text):
                line_no = text.count("\n", 0, match.start()) + 1
                offenders.append(f"{path.relative_to(ROOT)}:{line_no}: {label}")
                break
    if offenders:
        fail("public-facing internal/draft language:\n" + "\n".join(offenders[:80]))


def validate_map_manifest() -> None:
    manifest = load_json(MANIFEST)
    layers = manifest.get("layers", {})
    for layer_id, layer in layers.items():
        rel = layer.get("path")
        if not rel or not rel.startswith("../../../"):
            continue
        target = ROOT / rel.replace("../../../", "")
        if not target.exists():
            fail(f"manifest layer {layer_id} points to missing file {target.relative_to(ROOT)}")
        if target.suffix in {".json", ".geojson"}:
            load_json(target)


def resolve_explorer_path(path: str) -> Path:
    return (ROOT / "wiki" / "explorer" / path).resolve()


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_figure_manifest() -> None:
    if not FIGURE_MANIFEST.exists():
        return
    manifest = load_json(FIGURE_MANIFEST)
    if manifest.get("version") != 1:
        fail("wiki-figure-manifest version must be 1")
    figures = manifest.get("figures")
    if not isinstance(figures, dict):
        fail("wiki-figure-manifest must contain a figures object")

    for figure_id, entry in figures.items():
        if not isinstance(entry, dict):
            fail(f"figure manifest entry {figure_id} must be an object")
        if entry.get("figure_id") != figure_id:
            fail(f"figure manifest key {figure_id} does not match figure_id field")
        rel_path = entry.get("path")
        if not isinstance(rel_path, str) or not rel_path:
            fail(f"figure manifest entry {figure_id} missing path")
        figure_path = resolve_explorer_path(rel_path)
        if not figure_path.exists():
            fail(f"figure manifest entry {figure_id} points to missing file: {rel_path}")
        if figure_path.suffix.lower() != ".svg" and not entry.get("raster_ok"):
            warn(f"figure {figure_id} is not SVG: {rel_path}")

        source_files = entry.get("source_files") or []
        if not isinstance(source_files, list):
            fail(f"figure manifest entry {figure_id} source_files must be a list")
        source_hashes = entry.get("source_file_hashes") or {}
        if source_hashes and not isinstance(source_hashes, dict):
            fail(f"figure manifest entry {figure_id} source_file_hashes must be an object")
        for source_file in source_files:
            if not isinstance(source_file, str):
                fail(f"figure manifest entry {figure_id} source_files contains a non-string")
            source_path = ROOT / source_file
            if not source_path.exists():
                fail(f"figure manifest entry {figure_id} source file is missing: {source_file}")
            expected_hash = source_hashes.get(source_file)
            if isinstance(expected_hash, str) and expected_hash:
                actual_hash = file_sha256(source_path)
                if actual_hash != expected_hash:
                    warn(
                        f"figure {figure_id} may be stale: {source_file} content changed since "
                        f"{figure_path.relative_to(ROOT)} was generated"
                    )
            elif source_path.stat().st_mtime > figure_path.stat().st_mtime:
                warn(
                    f"figure {figure_id} may be stale: {source_file} is newer than "
                    f"{figure_path.relative_to(ROOT)}"
                )


def validate_wiki_figure_paths() -> None:
    offenders: list[str] = []
    pattern = re.compile(r"\]\(\.\./\.\./\.\./figures/|\bsrc=[\"']\.\./\.\./\.\./figures/")
    for category in PAGE_CATEGORIES:
        for page in sorted((WIKI_PAGES / category).glob("*.md")):
            text = page.read_text(encoding="utf-8")
            for match in pattern.finditer(text):
                line_no = text.count("\n", 0, match.start()) + 1
                offenders.append(f"{page.relative_to(ROOT)}:{line_no}")
    if offenders:
        fail(
            "wiki pages must reference published figures under wiki/assets/figures, "
            "not root figures/:\n" + "\n".join(offenders[:50])
        )


def resolve_binding_layers(layer_id: str, layers: dict) -> list[str]:
    out: list[str] = []
    if layer_id in layers:
        out.append(layer_id)
    for key, layer in layers.items():
        if key == layer_id:
            continue
        if layer_id in (layer.get("aliases") or []):
            out.append(key)
    return out


def layer_feature_ids(layer_id: str, layers: dict) -> set[str]:
    layer = layers.get(layer_id) or {}
    rel = layer.get("path")
    if not rel or not rel.startswith("../../../"):
        return set()
    target = ROOT / rel.replace("../../../", "")
    data = load_json(target)
    ids: set[str] = set()
    for feature in data.get("features", []):
        props = feature.get("properties") or {}
        for key in ("id", "corridor_id", "segment_id", "project", "name", "label_title"):
            value = props.get(key)
            if value is not None:
                ids.add(str(value))
    return ids


def validate_map_bindings() -> None:
    manifest = load_json(MANIFEST)
    layers = manifest.get("layers", {})
    bindings = load_json(BINDINGS)
    valid_selection = {None, "focus", "overview"}
    id_cache: dict[str, set[str]] = {}
    display_points = load_display_points()

    for slug, page in (bindings.get("pages") or {}).items():
        expected_layers = reconcile_layers_on(page, display_points)
        if expected_layers is not None and expected_layers != page.get("layers_on"):
            fail(
                f"binding {slug} layers_on {page.get('layers_on')} does not switch on the layer its "
                f"project is drawn on; expected {expected_layers} "
                "(run: python scripts/gen_wiki_stubs.py --write --no-new-stubs)"
            )
        selection = page.get("selection")
        if selection not in valid_selection:
            fail(f"binding {slug} has invalid selection={selection!r}; expected focus or overview")

        for key in page.get("layers_on") or []:
            if key not in layers:
                fail(f"binding {slug} layers_on references missing layer: {key}")

        features = page.get("features") or []
        primaries = [feature for feature in features if feature.get("primary")]
        if len(primaries) > 1:
            fail(f"binding {slug} has multiple primary features")
        if selection == "focus" and len(primaries) != 1:
            fail(f"binding {slug} selection=focus requires exactly one primary feature")
        if selection == "overview" and primaries:
            fail(f"binding {slug} selection=overview must not mark a primary feature")
        if page.get("category") == "geopolitics" and len(features) > 1 and selection is None:
            fail(f"binding {slug} geopolitics multi-feature page must declare selection=focus or selection=overview")
        if len(features) > 1 and not primaries and selection != "overview":
            fail(f"binding {slug} has multiple features but no primary feature or selection=overview")

        for feature in features:
            layer_ref = feature.get("layer")
            if not layer_ref:
                fail(f"binding {slug} has a feature without a layer")
            resolved = resolve_binding_layers(layer_ref, layers)
            if not resolved:
                fail(f"binding {slug} feature references missing layer or alias: {layer_ref}")
            feature_id = feature.get("id")
            if feature_id is not None:
                found = False
                for resolved_key in resolved:
                    if resolved_key not in id_cache:
                        id_cache[resolved_key] = layer_feature_ids(resolved_key, layers)
                    if str(feature_id) in id_cache[resolved_key]:
                        found = True
                        break
                if not found:
                    fail(f"binding {slug} feature id {feature_id!r} not found in layer {layer_ref}")


def validate_tracked_hygiene() -> None:
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    offenders = [
        path
        for path in tracked
        if path in FORBIDDEN_TRACKED_EXACT
        or path.startswith(FORBIDDEN_TRACKED_PREFIXES)
        or path.endswith(FORBIDDEN_TRACKED_SUFFIXES)
    ]
    if offenders:
        fail("tracked generated/clutter files:\n" + "\n".join(offenders[:50]))


SPECS_CSV_PATH = ROOT / "data" / "project_specs.csv"
SCHEMA_PATH = ROOT / "wiki" / "specs-schema.json"
SOLAR_SPECS_CSV_PATH = ROOT / "data" / "solar_project_specs.csv"
SOLAR_SCHEMA_PATH = ROOT / "wiki" / "solar-specs-schema.json"
MONITORING_SCHEMA_PATH = ROOT / "wiki" / "monitoring-schema.json"
MONITORING_DATA_DIR = ROOT / "data"

STATUS_ENUM = [
    "operating", "out-of-service", "under-construction", "survey", "pre-construction",
    "stalled", "cancelled", "conceptual",
]

# Columns appended in plant-pages Phase 0 (kept at the end so older readers still work).
PLANT_SPEC_COLUMNS = (
    "plant_class", "owner_company_slug", "nepse_ticker", "grid_substation_slug",
    "ppa_date", "ppa_contract_energy_gwh", "licence_expiry_bs", "original_cod_year",
)

# Canonical section order for plant entity pages (plan row 0.5).
PLANT_CANONICAL_HEADINGS = (
    "Summary", "Status & Provenance", "Specifications", "Performance / Timeline",
    "Blockers & Risks", "Significance", "Limitations & Controversies", "Related", "Sources",
)
# Non-canonical synonyms and the canonical heading each should become.
PLANT_HEADING_SYNONYMS = {
    "See also": "Related", "See Also": "Related",
    "Why It Matters": "Significance", "Why it matters": "Significance",
    "Active Blockers": "Blockers & Risks",
}

STATUS_TABLE_RE = re.compile(r"\|\s*Status\s*\|\s*(.+?)\s*\|")
STATUS_TO_ENUM: dict[str, str] = {
    "out of service": "out-of-service", "out-of-service": "out-of-service", "destroyed": "out-of-service",
    "operating": "operating", "operational": "operating", "commissioned": "operating",
    "generating": "operating",
    "under construction": "under-construction",
    "under-construction": "under-construction",
    "construction": "under-construction",
    "survey": "survey", "survey licence": "survey", "feasibility": "survey",
    "pre-construction": "pre-construction", "pre construction": "pre-construction",
    "stalled": "stalled",
    "cancelled": "cancelled", "canceled": "cancelled", "abandoned": "cancelled",
    "conceptual": "conceptual",
}

ENTITY_FRONTMATTER_END_RE = re.compile(r"\n---\s*\n", re.MULTILINE)


def normalized_token(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def entity_pages() -> list[Path]:
    return sorted((WIKI_PAGES / "entities").glob("*.md"))


def read_frontmatter_text(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    match = ENTITY_FRONTMATTER_END_RE.search(text, 4)
    if not match:
        return ""
    return text[4:match.start()]


def extract_frontmatter_list(text: str, key: str) -> list[str]:
    fm = read_frontmatter_text(text)
    if not fm:
        return []
    match = re.search(rf"^{re.escape(key)}:\s*\[(.*?)\]\s*$", fm, re.MULTILINE)
    if not match:
        return []
    raw = match.group(1).strip()
    if not raw:
        return []
    return [s.strip().strip("'\"") for s in raw.split(",") if s.strip()]


def extract_generator(text: str) -> str:
    fm = read_frontmatter_text(text)
    if not fm:
        return ""
    match = re.search(r"^generator:\s*(.+?)\s*$", fm, re.MULTILINE)
    return match.group(1).strip() if match else ""


def extract_page_quality(text: str) -> str:
    fm = read_frontmatter_text(text)
    if not fm:
        return ""
    match = re.search(r"^page_quality:\s*(.+?)\s*$", fm, re.MULTILINE)
    return match.group(1).strip().strip("'\"") if match else ""


def extract_title(text: str, fallback: str) -> str:
    match = re.search(r"^title:\s*(.+?)\s*$", text, re.MULTILINE)
    return match.group(1).strip().strip("'\"") if match else fallback


def warn(message: str) -> None:
    print(f"WARNING: {message}", file=sys.stderr)


def read_specs_csv() -> list[dict[str, str]] | None:
    if not SPECS_CSV_PATH.exists():
        return None
    with SPECS_CSV_PATH.open(newline="", encoding="utf-8-sig") as f:
        return list(csv_module.DictReader(f))


def validate_duplicate_entities(slugs: set[str]) -> None:
    corpus_collisions: list[str] = []
    title_index: dict[str, list[str]] = {}
    for page in entity_pages():
        text = page.read_text(encoding="utf-8")
        title = extract_title(text, page.stem)
        key = normalized_token(title)
        if not key:
            continue
        title_index.setdefault(key, []).append(f"{page.stem} ({title})")
    for key, items in sorted(title_index.items()):
        if len(items) > 1:
            corpus_collisions.append(" / ".join(items))
    if corpus_collisions:
        fail("duplicate/colliding entity titles in wiki/pages/entities:\n  "
             + "\n  ".join(corpus_collisions[:25]))

    rows = read_specs_csv()
    if not rows:
        return
    # Check duplicate slugs
    slug_counter: dict[str, int] = {}
    for row in rows:
        s = (row.get("slug") or "").strip()
        if s:
            slug_counter[s] = slug_counter.get(s, 0) + 1
    dupes = {k: v for k, v in slug_counter.items() if v > 1}
    if dupes:
        fail("duplicate slugs in project_specs.csv: " + ", ".join(
            f"{k} ({v}x)" for k, v in sorted(dupes.items())))
    # Fuzzy-duplicate names
    names = [(row.get("slug") or "").strip() for row in rows]
    names = [n for n in names if n]
    seen: list[str] = []
    fuzzy_dupes: list[str] = []
    for name in names:
        close = difflib.get_close_matches(name, [s for s in seen if s != name], n=1, cutoff=0.75)
        if close:
            fuzzy_dupes.append(f"{name} ~ {close[0]}")
        seen.append(name)
    if fuzzy_dupes:
        warn("fuzzy-duplicate entity names in CSV: " + ", ".join(fuzzy_dupes[:20]))


def validate_page_generator(slugs: set[str]) -> None:
    missing: list[str] = []
    for page in entity_pages():
        text = page.read_text(encoding="utf-8")
        if not extract_generator(text):
            missing.append(page.stem)
    if missing:
        fail(f"{len(missing)} entity pages missing 'generator:' frontmatter field: "
             + ", ".join(missing[:30]))


def validate_public_maturity_metadata() -> None:
    """Validate the opt-in V1 maturity contract without burdening legacy pages.

    Pages that do not yet declare ``maturity`` continue to use the explorer's
    documented legacy fallback. Only explicit Verified Core pages receive the
    stricter excerpt, freshness, and category-specific provenance checks.
    """
    allowed = {"verified-core", "working-page", "registry-record"}
    invalid: list[str] = []
    incomplete: list[str] = []

    for category in PAGE_CATEGORIES:
        for page in sorted((WIKI_PAGES / category).glob("*.md")):
            text = page.read_text(encoding="utf-8")
            maturity = _extract_frontmatter_field(text, "maturity").strip("'\"")
            if not maturity:
                continue
            label = str(page.relative_to(ROOT))
            if maturity not in allowed:
                invalid.append(f"{label}: {maturity}")
                continue
            if maturity != "verified-core":
                continue

            required = ["excerpt", "updated"]
            missing = [field for field in required if not _extract_frontmatter_field(text, field)]
            if not (_extract_frontmatter_field(text, "reviewed") or _extract_frontmatter_field(text, "verified_on")):
                missing.append("reviewed|verified_on")

            if category == "sources":
                for field in ("source_type", "source_date", "source_url"):
                    if not _extract_frontmatter_field(text, field):
                        missing.append(field)
                if not (_extract_frontmatter_field(text, "source_author") or _extract_frontmatter_field(text, "publisher")):
                    missing.append("source_author|publisher")
            elif category == "claims":
                for field in ("confidence", "status"):
                    if not _extract_frontmatter_field(text, field):
                        missing.append(field)
                if not extract_frontmatter_list(text, "sources"):
                    missing.append("sources")

            if missing:
                incomplete.append(f"{label}: {', '.join(missing)}")

    if invalid:
        fail("invalid public maturity values:\n" + "\n".join(invalid))
    if incomplete:
        fail("Verified Core pages missing V1 metadata:\n" + "\n".join(incomplete))


def validate_v1_core_pages(slugs: set[str]) -> None:
    """Validate only the governed V1 spine and dossier contract."""
    registry = load_json(CORE_PAGES)
    core = registry.get("pages") or []
    if not isinstance(core, list) or not 12 <= len(core) <= 15:
        fail("wiki/core-pages.json must list 12–15 core page slugs")
    if len(core) != len(set(core)):
        fail("wiki/core-pages.json contains duplicate slugs")
    missing_slugs = sorted(set(core) - slugs)
    if missing_slugs:
        fail("wiki/core-pages.json references missing pages: " + ", ".join(missing_slugs))

    files = {path.stem: path for path in WIKI_PAGES.rglob("*.md")}
    failures: list[str] = []
    for slug in core:
        path = files[slug]
        text = path.read_text(encoding="utf-8")
        required = ["excerpt", "updated", "review_due", "caveat"]
        missing = [field for field in required if not _extract_frontmatter_field(text, field)]
        if not (_extract_frontmatter_field(text, "reviewed") or _extract_frontmatter_field(text, "verified_on")):
            missing.append("reviewed|verified_on")
        if _extract_frontmatter_field(text, "maturity").strip("'\"") != "verified-core":
            missing.append("maturity=verified-core")
        # page_quality is earned against the rubric (scripts/assess_page_quality.py),
        # not granted by core membership.
        if not extract_frontmatter_list(text, "sources") and _extract_frontmatter_field(text, "evidence_register") != "true":
            missing.append("sources|evidence_register=true")
        if missing:
            failures.append(f"{slug}: {', '.join(missing)}")

    master = files["master-thesis"].read_text(encoding="utf-8")
    if _extract_frontmatter_field(master, "editorial_position") != "TransparentGov assessment":
        failures.append("master-thesis: editorial_position=TransparentGov assessment")

    if failures:
        fail("V1 core-page contract failed:\n" + "\n".join(failures))

    required_sections = [
        "Decision Question",
        "Established Facts",
        "Unknowns",
        "Response Options and Trade-offs",
        "TransparentGov Assessment",
    ]
    dossier_failures: list[str] = []
    for path in sorted((WIKI_PAGES / "interventions").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        missing = [heading for heading in required_sections if not re.search(rf"^## {re.escape(heading)}\s*$", text, re.MULTILINE)]
        if not re.search(r"^## Comparable Cases?\s*$", text, re.MULTILINE):
            missing.append("Comparable Case(s)")
        comparable = re.search(
            r"^## Comparable Cases?\s*$([\s\S]*?)^## Response Options and Trade-offs\s*$",
            text,
            re.MULTILINE,
        )
        if not comparable or "transfer limitation" not in comparable.group(1).lower():
            missing.append("explicit transfer limitation")
        if missing:
            dossier_failures.append(f"{path.stem}: {', '.join(missing)}")
    if dossier_failures:
        fail("Decision Dossier contract failed:\n" + "\n".join(dossier_failures))


def validate_source_blocks() -> None:
    source_pages = {
        p.stem for p in (WIKI_PAGES / "sources").glob("*.md")
    }

    missing_section: list[str] = []
    empty_frontmatter: list[str] = []
    no_primary_source: list[str] = []
    placeholder_blocks: list[str] = []

    for path in entity_pages():
        text = path.read_text(encoding="utf-8")
        slug = path.stem
        generator = extract_generator(text)
        if generator not in {"specs-refresh", "manual"}:
            continue
        tags = set(extract_frontmatter_list(text, "tags"))
        if "project" not in tags:
            continue
        # Check for ## Sources markdown section
        if not re.search(r"^## Sources\s*$", text, re.MULTILINE):
            missing_section.append(slug)
        # Check sources: frontmatter is non-empty
        source_slugs = extract_frontmatter_list(text, "sources")
        if not source_slugs:
            empty_frontmatter.append(slug)
        elif not any(s in source_pages for s in source_slugs):
            no_primary_source.append(slug)
        if "_No primary sources have been linked yet._" in text:
            placeholder_blocks.append(slug)

    if missing_section:
        fail(f"{len(missing_section)} flagship entities missing '## Sources' section: "
             + ", ".join(missing_section[:25]))
    if empty_frontmatter:
        fail(f"{len(empty_frontmatter)} flagship entities have empty 'sources:' frontmatter: "
             + ", ".join(empty_frontmatter[:25]))
    if no_primary_source:
        fail(f"{len(no_primary_source)} flagship entities have no primary source from "
             f"wiki/pages/sources/: " + ", ".join(no_primary_source[:25]))
    if placeholder_blocks:
        fail(f"{len(placeholder_blocks)} flagship entities still show placeholder source blocks: "
             + ", ".join(placeholder_blocks[:25]))


REQUIRED_SECTIONS: dict[str, list[str]] = {
    "claims": ["## Boundary Conditions"],
    "concepts": ["## Summary", "## Simple Explanation", "## Common Misunderstandings"],
    "data": ["## Summary", "## Coverage / Method", "## Caveats"],
    "entities": ["## Summary", "## Limitations & Controversies"],
    "sources": ["## Summary", "## Limitations"],
}


def validate_required_sections() -> None:
    """Warn when pages lack canonical section headings per TEMPLATES.md.

    Tier-aware: record-tier pages in entities/sources/data are exempt, since
    they are correctly minimal per QUALITY_RUBRIC.md. brief-tier entities are
    exempt from ## Limitations & Controversies.

    Emits a summary-by-category by default. Only lists individual pages when
    the total warning count is low enough to be readable, or when WIKI_VERBOSE=1.
    """
    warnings: list[str] = []
    category_counts: dict[str, dict[str, int]] = {}
    skipped_record = 0
    for category, required in REQUIRED_SECTIONS.items():
        category_counts[category] = {}
        for page in sorted((WIKI_PAGES / category).glob("*.md")):
            text = page.read_text(encoding="utf-8")
            tier = extract_page_quality(text)
            # Tier-aware filtering
            headings_to_check = list(required)
            if tier == "record" and category in ("entities", "sources", "data"):
                skipped_record += 1
                continue  # record-tier pages are correctly minimal
            if tier == "brief" and category == "entities":
                # brief-tier entities need Summary but not Limitations & Controversies
                headings_to_check = [h for h in headings_to_check if "Limitations & Controversies" not in h]
            for heading in headings_to_check:
                if heading not in text:
                    key = f"{category}: {heading}"
                    category_counts[category][heading] = category_counts[category].get(heading, 0) + 1
                    warnings.append(f"{category}/{page.name}: missing {heading}")
    if not warnings:
        if skipped_record:
            print(f"INFO: skipped {skipped_record} record-tier pages (correctly minimal)")
        return

    verbose = os.environ.get("WIKI_VERBOSE", "") == "1"
    total = len(warnings)

    # Always print category-level summary
    summary_lines: list[str] = []
    for category, headings in category_counts.items():
        for heading, count in sorted(headings.items()):
            if count:
                summary_lines.append(f"  {category}: {count} pages missing {heading}")

    header = "missing required sections (warning only — not a hard fail)"
    if skipped_record:
        header += f" — skipped {skipped_record} record-tier pages"

    if total <= 20 or verbose:
        warn(f"{header}:\n  "
             + "\n  ".join(summary_lines)
             + "\n  ---\n  "
             + "\n  ".join(warnings[:100]))
        if total > 100 and not verbose:
            warn(f"  ... ({total - 100} more lines suppressed; set WIKI_VERBOSE=1 to show all)")
    else:
        warn(f"{header}:\n  "
             + "\n  ".join(summary_lines)
             + f"\n  ---\n  ({total} total warnings; set WIKI_VERBOSE=1 to list individual pages)")


def plant_heading_issues(text: str) -> list[str]:
    """Return non-canonical heading findings for one plant entity page.

    Flags (a) known synonyms of canonical headings and (b) canonical headings
    that appear out of the canonical relative order. Topical headings that are
    not canonical names are left alone. Headings inside generated markers are
    ignored.
    """
    issues: list[str] = []
    inside = False
    seen: list[str] = []
    for line in text.splitlines():
        if re.match(r"<!-- generated:.*:start -->", line):
            inside = True
        elif re.match(r"<!-- generated:.*:end -->", line):
            inside = False
        match = re.match(r"^## (.*?)\s*$", line)
        if not match or inside:
            continue
        heading = match.group(1)
        if heading in PLANT_HEADING_SYNONYMS:
            issues.append(f"'{heading}' should be '{PLANT_HEADING_SYNONYMS[heading]}'")
        elif heading in PLANT_CANONICAL_HEADINGS:
            seen.append(heading)
    ranks = [PLANT_CANONICAL_HEADINGS.index(h) for h in seen]
    for prev, cur, name in zip(ranks, ranks[1:], seen[1:]):
        if cur < prev:
            issues.append(f"'{name}' appears after '{PLANT_CANONICAL_HEADINGS[prev]}' (canonical order: "
                          + " -> ".join(PLANT_CANONICAL_HEADINGS) + ")")
            break
    return issues


def is_plant_page(slug: str, text: str, spec_slugs: set[str], solar_slugs: set[str]) -> bool:
    tags = extract_frontmatter_list(text, "tags")
    return slug in spec_slugs or slug in solar_slugs or "project" in tags or "solar" in tags


GENERATED_BLOCK_ANY_RE = re.compile(
    r"<!-- generated:([a-z0-9_-]+):start -->.*?<!-- generated:\1:end -->",
    re.DOTALL,
)
FOURTH_WALL_LEAD_RE = re.compile(
    r"\b(this page|the page|the wiki|this wiki|this marker|this dependency zone|this slug is retained|pinned in the|priority[- ]watchlist|watchlist role)\b",
    re.IGNORECASE,
)
INTERNAL_LEAK_RE = re.compile(
    r"\b(Sprint\s*\d|sources on disk|our arithmetic|earlier text that|wording on this page)\b",
    re.IGNORECASE,
)
GENERATED_HEADING_RE = re.compile(r"^#{1,6}\s+.*\(generated\)", re.IGNORECASE | re.MULTILINE)
RAW_CSV_PATH_RE = re.compile(r"\bdata/[a-zA-Z0-9_/-]+\.csv\b", re.IGNORECASE)
LEGACY_META_H2_RE = re.compile(r"^##\s+(Map Interpretation|Status And Timing|Registry note)\s*$", re.IGNORECASE | re.MULTILINE)


def _strip_frontmatter_and_generated(text: str) -> tuple[str, str]:
    fm = read_frontmatter_text(text)
    body = text[4 + len(fm):] if fm else text
    if body.startswith("\n---"):
        body = body.split("\n---", 1)[-1]
    body_no_gen = GENERATED_BLOCK_ANY_RE.sub("## __generated__\n", body)
    return fm, body_no_gen


def _prose_paragraphs(body: str, *, lead_only: bool = True) -> list[str]:
    if lead_only:
        # Take everything from after H1 up to the first H2 that is NOT ## Summary.
        no_h1 = re.sub(r"^#\s+[^\n]*\n*", "", body, count=1)
        lines: list[str] = []
        for line in no_h1.splitlines():
            m_h2 = re.match(r"^##\s+(.+?)\s*$", line)
            if m_h2:
                if m_h2.group(1).strip().lower() == "summary":
                    continue
                break
            lines.append(line)
        chunk = "\n".join(lines)
    else:
        chunk = re.sub(r"^#\s+[^\n]*\n*", "", body, count=1)
    paras: list[str] = []
    for block in re.split(r"\n\s*\n", chunk):
        s = block.strip()
        if not s:
            continue
        if s.startswith(("#", "|", "- ", "* ", "<!--", "<figure", "<details", ">")):
            continue
        paras.append(s)
    return paras


VOICE_RULES = ("duplicate-lead", "fourth-wall-lead", "fourth-wall-body", "internal-leak", "legacy-meta-heading")
FOURTH_WALL_BODY_RE = re.compile(
    r"\b(?:this|the) (?:page|wiki|marker)(?:'s)?\b",
    re.IGNORECASE,
)
FOURTH_WALL_BODY_EXTRA_RE = re.compile(
    r"\b(?:(?:in|on|from|across) (?:the|this) wiki|the wiki's|wiki's (?:view|earlier|existing)|"
    r"(?:the|this) repo(?:'s|sitory)?\b(?! pattern)|on this page|this dependency zone|this slug is retained|"
    r"earlier (?:text|note|version|wording) (?:on|of|in|that)|(?:profiled|tracked|covered) (?:in|on) the wiki)",
    re.IGNORECASE,
)
VOICE_FOURTH_WALL_CATEGORIES = ("entities", "concepts", "syntheses", "claims", "interventions")
VOICE_CSV_EXEMPT_CATEGORIES = ("data", "sources")


def _mask_frontmatter_and_generated(text: str) -> str:
    """Blank out frontmatter and generated blocks, preserving line numbers."""
    masked = text
    if masked.startswith("---\n"):
        close = masked.find("\n---", 4)
        if close != -1:
            close_end = masked.find("\n", close + 4)
            close_end = len(masked) if close_end == -1 else close_end
            masked = "\n" * masked[:close_end].count("\n") + masked[close_end:]
    return GENERATED_BLOCK_ANY_RE.sub(lambda m: "\n" * m.group(0).count("\n"), masked)


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _paragraph_at(text: str, pos: int) -> str:
    start = text.rfind("\n\n", 0, pos)
    end = text.find("\n\n", pos)
    return text[(start + 2 if start != -1 else 0):(end if end != -1 else len(text))].strip()


def voice_hygiene_issues(path: Path | str, text: str, category: str) -> list[tuple[str, str]]:
    """Return voice/hygiene findings as (rule, detail) tuples, one per match.

    Details start with ``L<line>:`` where a line is known. Frontmatter
    ``voice_lint_skip: [rule, ...]`` suppresses whole rules for a page.
    """
    issues: list[tuple[str, str]] = []
    fm, body = _strip_frontmatter_and_generated(text)
    role_match = re.search(r"^page_role:\s*(\S+)", fm, re.MULTILINE)
    page_role = role_match.group(1).strip() if role_match else ""
    skip = set(extract_frontmatter_list(text, "voice_lint_skip"))
    masked = _mask_frontmatter_and_generated(text)

    lead_paras = _prose_paragraphs(body, lead_only=True)
    if category in ("entities", "data"):
        dup_found = False
        if len(lead_paras) >= 2:
            w1 = re.findall(r"\w+", lead_paras[0].lower())
            w2 = re.findall(r"\w+", lead_paras[1].lower())
            if len(w1) >= 5 and w1[:5] == w2[:5]:
                dup_found = True
        if not dup_found and lead_paras:
            all_paras = _prose_paragraphs(body, lead_only=False)
            w_lead = re.findall(r"\w+", lead_paras[0].lower())
            if len(w_lead) >= 8:
                for p in all_paras[1:]:
                    if re.findall(r"\w+", p.lower())[:8] == w_lead[:8]:
                        dup_found = True
                        break
        if dup_found:
            issues.append(("duplicate-lead", "opening summary paragraph is duplicated"))

    lead_two = [p.strip() for p in lead_paras[:2]]
    if category in VOICE_FOURTH_WALL_CATEGORIES and page_role != "meta":
        for para in lead_two:
            for m in FOURTH_WALL_LEAD_RE.finditer(para):
                pos = masked.find(para)
                line = f"L{_line_of(masked, pos)}: " if pos != -1 else ""
                issues.append(("fourth-wall-lead", f"{line}opening paragraphs contain '{m.group(0)}'"))
        body_hits = sorted(
            [*FOURTH_WALL_BODY_RE.finditer(masked), *FOURTH_WALL_BODY_EXTRA_RE.finditer(masked)],
            key=lambda m: m.start(),
        )
        last_end = -1
        for m in body_hits:
            if m.start() < last_end:
                continue
            last_end = m.end()
            if _paragraph_at(masked, m.start()) in lead_two:
                continue
            issues.append(("fourth-wall-body", f"L{_line_of(masked, m.start())}: body prose contains '{m.group(0)}'"))

    for m in INTERNAL_LEAK_RE.finditer(masked):
        issues.append(("internal-leak", f"L{_line_of(masked, m.start())}: prose contains internal phrase '{m.group(0)}'"))
    for m in GENERATED_HEADING_RE.finditer(masked):
        issues.append(("internal-leak", f"L{_line_of(masked, m.start())}: heading contains '(generated)': {m.group(0).strip()}"))
    if category not in VOICE_CSV_EXEMPT_CATEGORIES:
        for m in RAW_CSV_PATH_RE.finditer(masked):
            issues.append(("internal-leak", f"L{_line_of(masked, m.start())}: prose cites repo CSV path '{m.group(0)}'"))

    if category == "entities":
        for m_h in LEGACY_META_H2_RE.finditer(masked):
            issues.append(("legacy-meta-heading", f"L{_line_of(masked, m_h.start())}: legacy meta heading '## {m_h.group(1)}'"))

    return [(rule, detail) for rule, detail in issues if rule not in skip]


def validate_voice_hygiene() -> dict[tuple[str, str], int]:
    """Fail on fourth-wall prose, duplicate leads, internal leaks and legacy map headings.

    Enforced since the two-plane voice pass (Dec 2026). Suppress a rule on one
    page with frontmatter ``voice_lint_skip: [rule]`` and justify it in review.
    """
    counts: dict[tuple[str, str], int] = {}
    findings: list[str] = []
    for category in PAGE_CATEGORIES:
        cat_dir = WIKI_PAGES / category
        if not cat_dir.is_dir():
            continue
        for page in sorted(cat_dir.glob("*.md")):
            text = page.read_text(encoding="utf-8")
            for rule, detail in voice_hygiene_issues(page, text, category):
                counts[(category, rule)] = counts.get((category, rule), 0) + 1
                findings.append(f"{category}/{page.name}: [{rule}] {detail}")
    if findings:
        summary = ", ".join(f"{cat}:{rule}={cnt}" for (cat, rule), cnt in sorted(counts.items()))
        fail(f"voice hygiene ({len(findings)} findings: {summary}; see docs/plant-page-writing-guide.md "
             "Subject-First rule):\n  " + "\n  ".join(findings))
    return counts


def validate_plant_page_headings() -> None:
    """Plant pages must use canonical H2 headings in canonical order (enforced since v1.4)."""
    spec_slugs = {(r.get("slug") or "").strip() for r in (read_specs_csv() or [])}
    solar_slugs: set[str] = set()
    for row in read_solar_specs_csv() or []:
        solar_slugs.add((row.get("slug") or "").strip())
        solar_slugs.add((row.get("project_group_slug") or "").strip())
    findings: list[str] = []
    checked = 0
    for page in sorted((WIKI_PAGES / "entities").glob("*.md")):
        text = page.read_text(encoding="utf-8")
        if not is_plant_page(page.stem, text, spec_slugs, solar_slugs):
            continue
        checked += 1
        for issue in plant_heading_issues(text):
            findings.append(f"{page.name}: {issue}")
    if findings:
        shown = findings if os.environ.get("WIKI_VERBOSE") == "1" else findings[:15]
        fail(f"{len(findings)} non-canonical plant-page headings across {checked} plant pages "
             "(see docs/plant-page-writing-guide.md; set WIKI_VERBOSE=1 for all):\n  " + "\n  ".join(shown))


SPECS_BLOCK_RE = re.compile(r"<!-- generated:specs:start -->(.*?)<!-- generated:specs:end -->", re.DOTALL)


def stray_specs_block_headings(text: str) -> list[str]:
    """H2 headings inside a generated:specs block other than "## Specifications".

    gen_wiki_stubs only writes "## Specifications" there; any other H2 (a pasted
    "## Summary", for instance) is hand prose that the next refresh would delete.
    """
    found: list[str] = []
    for m in SPECS_BLOCK_RE.finditer(text):
        found += [h for h in re.findall(r"^## (.+?)\s*$", m.group(1), re.MULTILINE) if h != "Specifications"]
    return found


def validate_specs_block_purity() -> None:
    bad = []
    for path in sorted((WIKI_PAGES / "entities").glob("*.md")):
        stray = stray_specs_block_headings(path.read_text(encoding="utf-8"))
        if stray:
            bad.append(f"{path.stem}: {', '.join(stray)}")
    if bad:
        fail("hand-written sections inside generated:specs blocks (move them outside the markers):\n  " + "\n  ".join(bad[:30]))


def validate_status_consistency() -> None:
    rows = read_specs_csv()
    if not rows:
        return
    # Validate CSV status values match schema enum
    invalid_status: list[str] = []
    for row in rows:
        slug = (row.get("slug") or "").strip()
        status = (row.get("status") or "").strip()
        if status and status not in STATUS_ENUM:
            invalid_status.append(f"{slug}: '{status}'")
    if invalid_status:
        fail("invalid status values in project_specs.csv (must match schema enum):\n  "
             + "\n  ".join(invalid_status[:25]))

    # Check entity page spec tables for stale/inconsistent status declarations
    mismatches: list[str] = []
    for row in rows:
        slug = (row.get("slug") or "").strip()
        csv_status = (row.get("status") or "").strip().lower()
        if not slug or not csv_status:
            continue
        path = WIKI_PAGES / "entities" / f"{slug}.md"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        # Look for explicit Status table row: | Status | <value> |
        for m in STATUS_TABLE_RE.finditer(text):
            page_status_raw = m.group(1).strip().lower()
            # Remove parenthetical notes like "(Generation licence)"
            page_status_raw = re.sub(r"\(.*?\)", "", page_status_raw).strip()
            page_status_enum = STATUS_TO_ENUM.get(page_status_raw)
            if page_status_enum and page_status_enum != csv_status:
                mismatches.append(
                    f"{slug}: CSV says '{csv_status}' but spec table says "
                    f"'{page_status_raw}' → maps to '{page_status_enum}'"
                )
                break  # One mismatch per page is enough
    if mismatches:
        fail(f"{len(mismatches)} entities with status mismatch between CSV and spec "
             f"table:\n  " + "\n  ".join(mismatches[:30]))


def validate_specs_csv(slugs: set[str]) -> None:
    rows = read_specs_csv()
    if not rows:
        return
    if not rows:
        fail("data/project_specs.csv is empty")
    fieldnames = set(rows[0].keys())
    if "slug" not in fieldnames:
        fail("data/project_specs.csv missing required 'slug' column")
    # Check required schema columns
    required_cols = {"slug", "gross_head_m", "annual_design_energy_gwh", "project_type"} | set(PLANT_SPEC_COLUMNS)
    missing = required_cols - fieldnames
    if missing:
        fail(f"data/project_specs.csv missing columns: {', '.join(sorted(missing))}")
    # Controlled vocabularies come from the schema so CSV and schema cannot drift.
    schema_props = load_json(SCHEMA_PATH).get("properties", {})
    enum_errors: list[str] = []
    for column in ("project_type", "plant_class"):
        allowed = set(schema_props.get(column, {}).get("enum", []))
        for row in rows:
            value = (row.get(column) or "").strip()
            if value and allowed and value not in allowed:
                enum_errors.append(f"{row.get('slug', '')}: {column}='{value}'")
    for row in rows:
        if not (row.get("plant_class") or "").strip():
            enum_errors.append(f"{row.get('slug', '')}: plant_class is blank (derive it from status + project_type)")
    if enum_errors:
        fail("project_specs.csv violates schema enums:\n  " + "\n  ".join(enum_errors[:30]))
    # Collect referenced slugs and check against wiki pages
    spec_slugs = {row.get("slug", "").strip() for row in rows if row.get("slug", "").strip()}
    orphaned = spec_slugs - slugs
    if orphaned:
        print(f"WARNING: {len(orphaned)} specs CSV slugs with no wiki page: {', '.join(sorted(orphaned)[:20])}")
    print(f"specs CSV: {len(spec_slugs)} project slugs, {len(fieldnames)} columns")


# ---------------------------------------------------------------------------
# Solar specs validation
# ---------------------------------------------------------------------------

SOLAR_STATUS_ENUM = ["operating", "planned", "under-construction", "cancelled", "unknown"]
SOLAR_PROCUREMENT_STAGE_ENUM = ["commissioned", "loi-awarded", "ppa-signed", "planned", "unknown"]
SOLAR_IS_OPERATING_ENUM = ["TRUE", "FALSE"]
SOLAR_DEVELOPER_TYPE_ENUM = ["NEA", "IPP", "public-utility", "unknown"]
SOLAR_CONFIDENCE_ENUM = ["high", "medium", "low", "low-medium"]
SOLAR_RESOURCE_ZONE_ENUM = ["A", "B1", "B2", "B3", "C1", "C2", "C3", "C4", "D", "E"]
SOLAR_SITING_ARCHETYPE_ENUM = ["substation-adjacent", "hydro-co-location", "floating-pv", "rooftop-distributed", "off-grid-minigrid", "unknown"]

SOLAR_REQUIRED_COLS = {"slug", "feature_id", "status", "capacity_mwp", "capacity_mw"}


def read_solar_specs_csv() -> list[dict[str, str]] | None:
    if not SOLAR_SPECS_CSV_PATH.exists():
        return None
    with SOLAR_SPECS_CSV_PATH.open(newline="", encoding="utf-8-sig") as f:
        return list(csv_module.DictReader(f))


def _validate_solar_schema_contract(fieldnames: set[str], rows: list[dict[str, str]]) -> list[str]:
    """Small no-dependency validator for the solar CSV's JSON-schema contract."""
    if not SOLAR_SCHEMA_PATH.exists():
        return []
    schema = load_json(SOLAR_SCHEMA_PATH)
    props = schema.get("properties", {})
    required = set(schema.get("required", []))
    allowed_cols = set(props)
    errs: list[str] = []

    extra_cols = fieldnames - allowed_cols
    missing_cols = allowed_cols - fieldnames
    if schema.get("additionalProperties") is False and extra_cols:
        errs.append("unexpected columns: " + ", ".join(sorted(extra_cols)))
    if missing_cols:
        errs.append("missing schema columns: " + ", ".join(sorted(missing_cols)))

    for i, row in enumerate(rows, start=2):
        label = (row.get("slug") or f"row {i}").strip()
        for col, spec in props.items():
            raw = (row.get(col) or "").strip()
            if col in required and not raw:
                errs.append(f"{label}: required field '{col}' is blank")
                continue
            if not raw:
                continue
            enum = spec.get("enum")
            if enum is not None and raw not in enum:
                errs.append(f"{label}: '{col}' value '{raw}' not in schema enum")
                continue
            typ = spec.get("type")
            if typ == "number":
                try:
                    float(raw)
                except ValueError:
                    errs.append(f"{label}: '{col}' must be numeric, got '{raw}'")
            elif typ == "string":
                pass
            else:
                errs.append(f"{label}: unsupported schema type for '{col}': {typ!r}")
            if spec.get("format") == "date":
                try:
                    dt.date.fromisoformat(raw)
                except ValueError:
                    errs.append(f"{label}: '{col}' must be ISO date YYYY-MM-DD, got '{raw}'")
    return errs


def validate_solar_specs_csv(slugs: set[str]) -> None:
    rows = read_solar_specs_csv()
    if not rows:
        return
    if not rows:
        fail("data/solar_project_specs.csv is empty")
    fieldnames = set(rows[0].keys())
    if "slug" not in fieldnames:
        fail("data/solar_project_specs.csv missing required 'slug' column")
    if "feature_id" not in fieldnames:
        fail("data/solar_project_specs.csv missing required 'feature_id' column")
    missing = SOLAR_REQUIRED_COLS - fieldnames
    if missing:
        fail(f"data/solar_project_specs.csv missing columns: {', '.join(sorted(missing))}")

    schema_errors = _validate_solar_schema_contract(fieldnames, rows)
    if schema_errors:
        fail("data/solar_project_specs.csv violates wiki/solar-specs-schema.json:\n  "
             + "\n  ".join(schema_errors[:40]))

    # Duplicate slugs
    slug_counter: dict[str, int] = {}
    for row in rows:
        s = (row.get("slug") or "").strip()
        if s:
            slug_counter[s] = slug_counter.get(s, 0) + 1
    dupes = {k: v for k, v in slug_counter.items() if v > 1}
    if dupes:
        fail("duplicate slugs in solar_project_specs.csv: " + ", ".join(
            f"{k} ({v}x)" for k, v in sorted(dupes.items())))

    # Duplicate feature_ids
    fid_counter: dict[str, int] = {}
    for row in rows:
        fid = (row.get("feature_id") or "").strip()
        if fid:
            fid_counter[fid] = fid_counter.get(fid, 0) + 1
    fid_dupes = {k: v for k, v in fid_counter.items() if v > 1}
    if fid_dupes:
        fail("duplicate feature_id in solar_project_specs.csv: " + ", ".join(
            f"{k} ({v}x)" for k, v in sorted(fid_dupes.items())))

    # Enum validation
    errs: list[str] = []
    for row in rows:
        s = (row.get("slug") or "").strip()
        v = (row.get("status") or "").strip().lower()
        if v and v not in SOLAR_STATUS_ENUM:
            errs.append(f"{s}: invalid status '{v}'")
        v = (row.get("procurement_stage") or "").strip().lower()
        if v and v not in SOLAR_PROCUREMENT_STAGE_ENUM:
            errs.append(f"{s}: invalid procurement_stage '{v}'")
        v = (row.get("is_operating") or "").strip()
        if v and v not in SOLAR_IS_OPERATING_ENUM:
            errs.append(f"{s}: invalid is_operating '{v}'")
        v = (row.get("developer_type") or "").strip()
        if v and v not in SOLAR_DEVELOPER_TYPE_ENUM:
            errs.append(f"{s}: invalid developer_type '{v}'")
        v = (row.get("confidence") or "").strip()
        if v and v not in SOLAR_CONFIDENCE_ENUM:
            errs.append(f"{s}: invalid confidence '{v}'")
        v = (row.get("resource_zone") or "").strip()
        if v and v not in SOLAR_RESOURCE_ZONE_ENUM:
            errs.append(f"{s}: invalid resource_zone '{v}'")
        v = (row.get("siting_archetype") or "").strip()
        if v and v not in SOLAR_SITING_ARCHETYPE_ENUM:
            errs.append(f"{s}: invalid siting_archetype '{v}'")
    if errs:
        fail("invalid solar CSV enum values:\n  " + "\n  ".join(errs[:30]))

    # Orphaned source_slug
    target_slugs: set[str] = set(slugs)
    orphaned: list[str] = []
    for row in rows:
        source_slug = (row.get("source_slug") or "").strip()
        if source_slug and source_slug not in target_slugs:
            s = (row.get("slug") or "").strip()
            orphaned.append(f"{s}: source_slug '{source_slug}' not found in wiki pages")
    if orphaned:
        fail("solar CSV references wiki pages that do not exist:\n  " + "\n  ".join(orphaned[:25]))

    # Collect slugs and check against wiki pages. Rows can be covered either by
    # their own page or by a canonical group page for tender/block records.
    spec_slugs = {row.get("slug", "").strip() for row in rows if row.get("slug", "").strip()}
    missing_groups: list[str] = []
    uncovered: list[str] = []
    for row in rows:
        row_slug = (row.get("slug") or "").strip()
        if not row_slug:
            continue
        group_slug = (row.get("project_group_slug") or "").strip()
        if group_slug and group_slug not in slugs:
            missing_groups.append(f"{row_slug}: project_group_slug '{group_slug}' not found in wiki pages")
        if row_slug not in slugs and (not group_slug or group_slug not in slugs):
            uncovered.append(row_slug)
    if missing_groups:
        fail("solar CSV references project_group_slug pages that do not exist:\n  " + "\n  ".join(missing_groups[:25]))
    if uncovered:
        print(f"WARNING: {len(uncovered)} solar CSV rows with no wiki or group page: {', '.join(sorted(uncovered)[:20])}")
    print(f"solar specs CSV: {len(spec_slugs)} project slugs, {len(fieldnames)} columns")


SUBSTATION_SPECS_CSV_PATH = ROOT / "data" / "substation_specs.csv"
SUBSTATION_SCHEMA_PATH = ROOT / "wiki" / "substation-specs-schema.json"


def substation_specs_errors(
    schema: dict, fieldnames: list[str], rows: list[dict[str, str]], slugs: set[str]
) -> list[str]:
    """Validate substation_specs.csv rows against its JSON-schema contract.

    Pure function (no I/O) so tests can exercise it with synthetic rows.
    Substation slugs do not need wiki pages; source_slug and corridor_slugs do.
    """
    props = schema.get("properties", {})
    required = set(schema.get("required", []))
    errs: list[str] = []
    cols = set(fieldnames)
    if schema.get("additionalProperties") is False and cols - set(props):
        errs.append("unexpected columns: " + ", ".join(sorted(cols - set(props))))
    if set(props) - cols:
        errs.append("missing schema columns: " + ", ".join(sorted(set(props) - cols)))
    if not rows:
        errs.append("no rows")

    seen: dict[str, int] = {}
    for i, row in enumerate(rows, start=2):
        label = (row.get("slug") or f"row {i}").strip()
        slug = (row.get("slug") or "").strip()
        if slug:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                errs.append(f"{label}: slug must be kebab-case")
            seen[slug] = seen.get(slug, 0) + 1
        for col, spec in props.items():
            raw = (row.get(col) or "").strip()
            if not raw:
                if col in required:
                    errs.append(f"{label}: required field '{col}' is blank")
                continue
            enum = spec.get("enum")
            if enum is not None and raw not in enum:
                errs.append(f"{label}: '{col}' value '{raw}' not in schema enum")
                continue
            if spec.get("type") == "number":
                try:
                    value = float(raw)
                except ValueError:
                    errs.append(f"{label}: '{col}' must be numeric, got '{raw}'")
                    continue
                if "minimum" in spec and value < spec["minimum"]:
                    errs.append(f"{label}: '{col}'={raw} below minimum {spec['minimum']}")
                if "maximum" in spec and value > spec["maximum"]:
                    errs.append(f"{label}: '{col}'={raw} above maximum {spec['maximum']}")
            if spec.get("format") == "date":
                try:
                    dt.date.fromisoformat(raw)
                except ValueError:
                    errs.append(f"{label}: '{col}' must be ISO date YYYY-MM-DD, got '{raw}'")
        has_lat = bool((row.get("latitude") or "").strip())
        has_lon = bool((row.get("longitude") or "").strip())
        if has_lat != has_lon:
            errs.append(f"{label}: latitude and longitude must both be set or both blank")
        if has_lat and not (row.get("coordinate_precision") or "").strip():
            errs.append(f"{label}: coordinates require coordinate_precision")
        if not has_lat and (row.get("coordinate_precision") or "").strip():
            errs.append(f"{label}: coordinate_precision set without coordinates")
        if (row.get("province") or "").strip() and not (row.get("district") or "").strip():
            errs.append(f"{label}: province requires a sourced district")
        status = (row.get("status") or "").strip()
        if status in {"operating", "partially-operational"} and not (row.get("voltage_ratios") or "").strip() \
                and (row.get("installed_mva") or "").strip() not in {"", "0"}:
            errs.append(f"{label}: installed_mva without voltage_ratios")
        if status in {"planned", "under-construction"} and (row.get("installed_mva") or "").strip() not in {"", "0"}:
            errs.append(f"{label}: {status} row must not report installed_mva")
        for ratio in filter(None, (row.get("voltage_ratios") or "").split(";")):
            if not re.fullmatch(r"\d{2,3}(?:/\d{2,3}){1,2}", ratio.strip()):
                errs.append(f"{label}: malformed voltage ratio '{ratio}'")
        source_slug = (row.get("source_slug") or "").strip()
        if source_slug and source_slug not in slugs:
            errs.append(f"{label}: source_slug '{source_slug}' not found in wiki pages")
        for corridor in filter(None, (row.get("corridor_slugs") or "").split(";")):
            if corridor.strip() not in slugs:
                errs.append(f"{label}: corridor slug '{corridor.strip()}' not found in wiki pages")
    dupes = sorted(k for k, v in seen.items() if v > 1)
    if dupes:
        errs.append("duplicate slugs: " + ", ".join(dupes))
    return errs


def validate_substation_specs_csv(slugs: set[str]) -> None:
    if not SUBSTATION_SPECS_CSV_PATH.exists():
        return
    with SUBSTATION_SPECS_CSV_PATH.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv_module.DictReader(handle)
        rows = list(reader)
        fieldnames = list(reader.fieldnames or [])
    errs = substation_specs_errors(load_json(SUBSTATION_SCHEMA_PATH), fieldnames, rows, slugs)
    if errs:
        fail("data/substation_specs.csv violates wiki/substation-specs-schema.json:\n  " + "\n  ".join(errs[:40]))
    print(f"substation specs CSV: {len(rows)} substations, {len(fieldnames)} columns")


def validate_monitoring_data(slugs: set[str]) -> None:
    schema = load_json(MONITORING_SCHEMA_PATH)
    datasets = schema.get("datasets") or {}
    enums = schema.get("enums") or {}
    confidence_values = set(enums.get("confidence") or [])
    delivery_values = set(enums.get("delivery_status") or [])
    blocker_values = set(enums.get("blocker_status") or [])
    date_fields = {
        "event_date", "source_date", "verified_on", "first_observed_date",
        "last_verified_date", "status_as_of",
    }
    date_re = re.compile(r"^\d{4}-\d{2}-\d{2}$")

    for filename, contract in datasets.items():
        path = MONITORING_DATA_DIR / filename
        if not path.exists():
            fail(f"missing monitoring dataset: data/{filename}")
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv_module.DictReader(handle)
            rows = list(reader)
            columns = set(reader.fieldnames or [])
        missing = set(contract.get("required") or []) - columns
        if missing:
            fail(f"data/{filename} missing columns: {', '.join(sorted(missing))}")
        if not rows:
            fail(f"data/{filename} is empty")
        for unique_field in contract.get("unique") or []:
            seen: set[str] = set()
            duplicates: set[str] = set()
            for row in rows:
                value = (row.get(unique_field) or "").strip()
                if value in seen:
                    duplicates.add(value)
                seen.add(value)
            if duplicates:
                fail(f"data/{filename} has duplicate {unique_field}: {', '.join(sorted(duplicates))}")
        slug_field = "project_slug" if "project_slug" in columns else "slug"
        unknown_slugs = sorted({(row.get(slug_field) or "").strip() for row in rows} - slugs)
        if unknown_slugs:
            fail(f"data/{filename} references missing wiki slugs: {', '.join(unknown_slugs)}")
        for row_number, row in enumerate(rows, start=2):
            if row.get("confidence") not in confidence_values:
                fail(f"data/{filename}:{row_number} has invalid confidence={row.get('confidence')!r}")
            if "status_after" in columns and row.get("status_after") not in delivery_values:
                fail(f"data/{filename}:{row_number} has invalid status_after={row.get('status_after')!r}")
            if filename == "corridor_specs.csv" and row.get("status") not in delivery_values:
                fail(f"data/{filename}:{row_number} has invalid status={row.get('status')!r}")
            if filename == "project_blockers.csv" and row.get("status") not in blocker_values:
                fail(f"data/{filename}:{row_number} has invalid blocker status={row.get('status')!r}")
            for field in date_fields & columns:
                value = (row.get(field) or "").strip()
                if value and not date_re.fullmatch(value):
                    fail(f"data/{filename}:{row_number} has invalid {field}={value!r}; expected YYYY-MM-DD")
            source_url = (row.get("source_url") or "").strip()
            if source_url and not source_url.startswith(("https://", "http://")):
                fail(f"data/{filename}:{row_number} has invalid source_url={source_url!r}")

# ---------------------------------------------------------------------------
# Claim integrity
# ---------------------------------------------------------------------------

REGISTRY_PATH = ROOT / "data" / "claim_registry.yaml"

DASH_NORMALIZE_TABLE = str.maketrans({
    "\u2013": "-",   # en dash
    "\u2014": "-",   # em dash
    "\u2012": "-",   # figure dash
    "\u2015": "-",   # horizontal bar
})


def _normalize_dashes(text: str) -> str:
    return text.translate(DASH_NORMALIZE_TABLE)


def _extract_frontmatter_field(text: str, field: str) -> str:
    match = re.search(rf"^{re.escape(field)}:\s*(.+?)\s*$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def _as_string_list(value: object, label: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        fail(f"{label} must be a list")
    out: list[str] = []
    for item in value:
        if not isinstance(item, str):
            fail(f"{label} must contain only strings")
        out.append(item)
    return out


def validate_claim_integrity(
    slugs: set[str],
    _registry: dict | None = None,
    _claim_data: dict | None = None,
    _source_dates: dict | None = None,
) -> None:
    if _registry is None:
        if not REGISTRY_PATH.exists():
            return
        if yaml is None:
            warn("skipping claim integrity because PyYAML is not installed; run with project dependencies to enforce it")
            return
        try:
            _registry = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            fail(f"data/claim_registry.yaml is not valid YAML: {exc}")

    registry = _registry
    if not isinstance(registry, dict):
        fail("data/claim_registry.yaml must be a YAML mapping")

    if registry.get("version") != 1:
        fail("data/claim_registry.yaml version must be 1")

    metrics: dict[str, dict] = registry.get("metrics") or {}
    claims: dict[str, dict] = registry.get("claims") or {}
    if not isinstance(metrics, dict):
        fail("data/claim_registry.yaml metrics must be a mapping")
    if not isinstance(claims, dict):
        fail("data/claim_registry.yaml claims must be a mapping")

    normalized_metrics: dict[str, dict[str, object]] = {}
    for metric_name, metric_entry in metrics.items():
        if not isinstance(metric_entry, dict):
            fail(f"data/claim_registry.yaml metric {metric_name} must be a mapping")
        normalized_metrics[metric_name] = {
            "source_slug": (metric_entry.get("source_slug") or "").strip(),
            "canonical_text": _as_string_list(
                metric_entry.get("canonical_text"),
                f"metric {metric_name} canonical_text",
            ),
            "deprecated_text": _as_string_list(
                metric_entry.get("deprecated_text"),
                f"metric {metric_name} deprecated_text",
            ),
        }

    if _claim_data is None:
        claim_pages: dict[str, str] = {}
        claim_texts: dict[str, str] = {}
        claim_updated: dict[str, str] = {}
        for page_path in sorted((WIKI_PAGES / "claims").glob("*.md")):
            text = page_path.read_text(encoding="utf-8")
            slug = page_path.stem
            cid = _extract_frontmatter_field(text, "claim_id")
            claim_texts[slug] = text
            claim_updated[slug] = _extract_frontmatter_field(text, "updated")
            if cid:
                claim_pages[slug] = cid
    else:
        claim_pages = {slug: d["claim_id"] for slug, d in _claim_data.items() if d.get("claim_id")}
        claim_texts = {slug: d["text"] for slug, d in _claim_data.items()}
        claim_updated = {slug: d["updated"] for slug, d in _claim_data.items()}

    cid_to_slugs: dict[str, list[str]] = {}
    for slug, cid in claim_pages.items():
        cid_to_slugs.setdefault(cid, []).append(slug)
    for cid, slug_list in cid_to_slugs.items():
        if len(slug_list) > 1:
            fail(f"duplicate claim_id {cid} on pages: {', '.join(slug_list)}")

    if _source_dates is not None:
        _source_date_cache: dict[str, str] = dict(_source_dates)
    else:
        _source_date_cache = {}

    def _source_updated(source_slug: str) -> str:
        if source_slug in _source_date_cache:
            return _source_date_cache[source_slug]
        for category in PAGE_CATEGORIES:
            path = WIKI_PAGES / category / f"{source_slug}.md"
            if path.exists():
                text = path.read_text(encoding="utf-8")
                date = _extract_frontmatter_field(text, "updated")
                _source_date_cache[source_slug] = date
                return date
        _source_date_cache[source_slug] = ""
        return ""

    registered_slugs: set[str] = set()
    used_metrics: set[str] = set()

    for claim_key, claim_entry in claims.items():
        if not isinstance(claim_entry, dict):
            fail(f"data/claim_registry.yaml claim {claim_key} must be a mapping")

        slug: str = (claim_entry.get("slug") or "").strip()
        tier: str = claim_entry.get("tier", "core")
        if tier not in {"core", "supporting"}:
            fail(f"data/claim_registry.yaml claim {claim_key} has invalid tier: {tier!r}")
        depends_on = _as_string_list(claim_entry.get("depends_on"), f"claim {claim_key} depends_on")
        required_text = _as_string_list(claim_entry.get("required_text"), f"claim {claim_key} required_text")
        forbidden_text = _as_string_list(claim_entry.get("forbidden_text"), f"claim {claim_key} forbidden_text")

        if not slug:
            fail(f"data/claim_registry.yaml claim {claim_key} has no slug")
        registered_slugs.add(slug)

        if slug not in slugs:
            fail(f"data/claim_registry.yaml claim {claim_key} points to missing slug: {slug}")

        page_cid = claim_pages.get(slug, "")
        if page_cid != claim_key:
            fail(f"claim page {slug} has claim_id '{page_cid}' but registry expects '{claim_key}'")

        is_core = tier == "core"

        for metric_name in depends_on:
            used_metrics.add(metric_name)
            if metric_name not in normalized_metrics:
                fail(f"claim {claim_key} depends on unknown metric: {metric_name}")
            metric = normalized_metrics[metric_name]
            source_slug = str(metric.get("source_slug") or "").strip()
            if not source_slug:
                fail(f"metric {metric_name} has no source_slug")
            if source_slug not in slugs:
                fail(f"metric {metric_name} source_slug '{source_slug}' does not exist in wiki")
            required_text.extend(metric["canonical_text"])  # type: ignore[arg-type]
            forbidden_text.extend(metric["deprecated_text"])  # type: ignore[arg-type]

        page_text = claim_texts.get(slug, "")
        normalized_text = _normalize_dashes(page_text)

        for rt in required_text:
            if _normalize_dashes(rt) not in normalized_text:
                msg = f"governed claim {slug} missing required text: {rt!r}"
                if is_core:
                    fail(msg)
                else:
                    warn(msg)

        for ft in forbidden_text:
            if _normalize_dashes(ft) in normalized_text:
                msg = f"governed claim {slug} contains forbidden text: {ft!r}"
                if is_core:
                    fail(msg)
                else:
                    warn(msg)

        claim_date = claim_updated.get(slug, "")
        if claim_date and depends_on:
            for metric_name in depends_on:
                source_slug = str(normalized_metrics[metric_name].get("source_slug") or "").strip()
                if not source_slug:
                    continue
                source_date = _source_updated(source_slug)
                if source_date and claim_date < source_date:
                    msg = (
                        f"governed claim {slug} (updated {claim_date}) is older than "
                        f"metric source {source_slug} (updated {source_date})"
                    )
                    if is_core:
                        fail(msg)
                    else:
                        warn(msg)

    if _claim_data is None:
        for page_path in sorted((WIKI_PAGES / "claims").glob("*.md")):
            if page_path.stem not in registered_slugs:
                warn(f"unregistered claim page: {page_path.stem}")
    else:
        for slug in sorted(_claim_data):
            if slug not in registered_slugs:
                warn(f"unregistered claim page: {slug}")

    for mn in sorted(set(metrics) - used_metrics):
        warn(f"metric defined but unused by any claim: {mn}")


def main() -> None:
    slugs = wiki_page_slugs()
    validate_wiki_links(slugs)
    validate_frontmatter_yaml()
    validate_caches(slugs)
    validate_public_index(slugs)
    validate_public_language()
    validate_map_manifest()
    validate_figure_manifest()
    validate_wiki_figure_paths()
    validate_map_bindings()
    validate_tracked_hygiene()
    validate_specs_csv(slugs)
    validate_solar_specs_csv(slugs)
    validate_substation_specs_csv(slugs)
    validate_monitoring_data(slugs)
    validate_duplicate_entities(slugs)
    validate_page_generator(slugs)
    validate_public_maturity_metadata()
    validate_v1_core_pages(slugs)
    validate_source_blocks()
    validate_required_sections()
    validate_status_consistency()
    validate_specs_block_purity()
    validate_plant_page_headings()
    validate_voice_hygiene()
    validate_claim_integrity(slugs)
    print(f"OK: {len(slugs)} wiki pages, caches valid, map manifest valid, tracked hygiene clean")


if __name__ == "__main__":
    main()
