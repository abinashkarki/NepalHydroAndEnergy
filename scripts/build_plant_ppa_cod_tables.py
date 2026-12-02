#!/usr/bin/env python3
"""Build data/plant_ppa_terms.csv and data/plant_cod_history.csv for operating hydropower plants.

Sources (PDFs are gitignored; pass --repo-root of a checkout that has them):
- NEA FY 2025/26 annual report, Power Trade Department annex "Status of IPPs and NEA's Subsidiary Companies
  owned Power Projects (Operation) as of FY 2082/83": developer, project, capacity, PPA date and commercial
  operation date (all Bikram Sambat) for every operating IPP and subsidiary plant.
- NEA FY 2019/20 and FY 2020/21 annual reports, annex "IPPs' Hydropower Projects (Under Construction)":
  the PPA's *required* commercial operation date. The earliest report listing a plant is taken as the
  original target.
- DoED operating-plants register (data/processed/tables/doed_hydropower_registry.csv) for actual COD.
- Plant-specific PPA rates and contract energy from research source pages (see PLANT_SPECIFIC).

Rate rule: ppa_standard_rates.csv rows ror-opt1-wet / ror-opt1-dry are applied (rate_basis
standard-rate-assumed) only when the annex PPA date is on or after the posted-rate effective date
2074/01/14 BS (2017-04-27) and the plant type is RoR or not recorded as something else. Earlier PPAs
get blank rates (rate_basis not-sourced) because the earlier schedules are not on disk.

Usage: python scripts/build_plant_ppa_cod_tables.py [--repo-root PATH] [--check]
"""
from __future__ import annotations

import argparse
import csv
import io
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED_ON = "2026-12-01"
PPA_OUT = Path("data/plant_ppa_terms.csv")
COD_OUT = Path("data/plant_cod_history.csv")
R26 = "nea-annual-report-fy2025-26"
R21 = "nea-annual-report-fy2020-21"
R20 = "nea-annual-report-fy2019-20"
PDFS = {
    R26: Path("data/raw/nea_annual_reports/nea_annual_report_2025_26.pdf"),
    R21: Path("data/raw/nea_annual_reports/fy2020_21/nea_annual_report_fy2020_21.pdf"),
    R20: Path("data/raw/nea_annual_reports/fy2019_20/nea_annual_report_fy2019_20.pdf"),
}
RATE_EFFECTIVE_BS = (2074, 1, 14)
D = r"\d{4}\.\d{1,2}\.\d{1,2}"

# Annex rows that cannot be matched to a slug through the DoED COD date.
# slug -> (PPA date BS, kW) identifying the annex row.
MANUAL_ANNEX = {
    "upper-tamakoshi": ("2067.09.14", 456000),
    "chilime": ("2054.03.11", 22100),
    "sahas-urja": ("2071.11.13", 86000),
    "solu": ("2070.07.24", 23500),
    "upper-marsyangdi-a": ("2067.09.14", 50000),
    "rasuwagadhi": ("2068.07.28", 111000),
    "likhu-khola-a": ("2071.11.22", 29040),
}
# Plant-specific PPA facts from research source pages (override the standard-rate rule).
# slug -> dict(contract, wet, dry, escalation, source, locator, confidence, notes)
PLANT_SPECIFIC = {
    "upper-tamakoshi": dict(contract="2281", wet="3.74", dry="6.96", esc="Described as a flat, non-escalating tariff; first-year PPA rates",
        source="ukhl-financials-generation-fy2079-82",
        loc="Original compilation (data/raw/research 'UKHLL Financials and Generation Data'), PPA pricing section: NPR 3.74 wet / 6.96 dry; contracted energy per entity page upper-tamakoshi generation table (2,281 GWh)",
        conf="medium", notes="Contracted energy equals NEA-reported design energy (NEA FY2025/26 PDF p.110)"),
    "chilime": dict(contract="132.9", wet="", dry="", esc="Not seasonal: dual-tier billing, Regular energy NPR 8.17/kWh and Excess energy NPR 4.08/kWh; blended NPR 7.57 in FY2078/79",
        source="chilime-annual-report-fy2078-79", loc="Source page 'Dual-tier billing architecture' table and 'Generation overperformance' table (contracted 132.9 GWh/yr)",
        conf="high", notes="Wet/dry columns blank because the tariff is Regular/Excess, not seasonal; PPA signed 25 Jun 1997 per source page"),
    "khimti-i": dict(contract="350", wet="", dry="", esc="USD-denominated US$0.052/kWh initially, revised to US$0.059/kWh, escalated by US CPI; no seasonal split; 20-year BOOT term ended 2020-07-11",
        source="khimti-i-project-research", loc="Source page 'Key data extracted' (PPA and Generation bullets)",
        conf="medium", notes="Secondary research compilation; NPR wet/dry blank as the PPA is USD-denominated; post-2020 regime not stated"),
    "sahas-urja": dict(contract="520.2", wet="4.8", dry="8.4", esc="3% per year for 8 years; all 8 escalations retained (RCOD 2023-03-01)",
        source="sahas-urja-benchmark-icra-2026", loc="Source page 'Corporate Details': PPA signed Feb 25 2015, NPR 4.80/8.40, 3% x 8 years, contracted 520.20 GWh/yr",
        conf="high", notes="Rates are base rates before escalation; 25 Feb 2015 equals 2071.11.13 BS in the NEA annex"),
    "likhu-2": dict(contract="242.37", wet="4.8", dry="8.4", esc="3% annual escalation for the first 8 years; about 25% of contracted energy is take-and-pay",
        source="likhu-cascade-research-compilation",
        loc="Original compilation (data/raw/research 'Likhu Hydropower Cascade Data Request') sections 4.2 and 4.4-4.5: contracted 242.37 GWh, wet NPR 4.80 / dry NPR 8.40",
        conf="medium", notes=""),
    "likhu-khola-a": dict(contract="135.68", wet="", dry="", esc="Rates not stated in source",
        source="likhu-cascade-research-compilation",
        loc="Original compilation (data/raw/research 'Likhu Hydropower Cascade Data Request') section 5.3: PPA covers 24.2 MW (135.68 GWh/yr) take-or-pay; 4.84 MW uncontracted take-and-pay",
        conf="medium", notes="Contract energy is the take-or-pay portion only (24.2 of 29.04 MW)"),
    "rasuwagadhi": dict(contract="", wet="4.8", dry="8.4", esc="3% annual escalation cap for eight years (per entity page)",
        source="ppa-data-retrieval-icra-care-2026",
        loc="Source page 'PPA Rate Matrix (VERIFIED)': Rasuwagadhi 111 MW, 4.80 / 8.40, PPA year 2011; escalation per entity page rasuwagadhi 'PPA & Financial Model'",
        conf="medium", notes=""),
    "mai": dict(contract="", wet="4.8", dry="8.4", esc="Not stated in source",
        source="ppa-data-retrieval-icra-care-2026", loc="Source page 'PPA Rate Matrix (VERIFIED)': Sanima Mai (Phase 1) 22.0 MW, 4.80 / 8.40, PPA year 2010",
        conf="medium", notes="The 7 MW Sanima Mai Cascade (5.52 / 9.66, 2013) has no project slug in project_specs.csv"),
    "nyadi-khola": dict(contract="", wet="4.8", dry="8.4", esc="Not stated in source",
        source="ppa-data-retrieval-icra-care-2026", loc="Source page 'PPA Rate Matrix (VERIFIED)': Nyadi 30.0 MW, 4.80 / 8.40, PPA year 2015",
        conf="medium", notes=""),
}
# Original-target overrides where the annex row is split across lines (slug -> (target text, target date BS or None, source, locator)).
TARGET_OVERRIDE = {
    "chameliya-hydropower": ("2011-06 (June 2011)", None, "nea-generation-directorate-2081",
        "Entity page chameliya-hydropower: 'Original COD target: June 2011' (source page lacks page metadata)"),
}
NO_PPA = {"chameliya-hydropower", "upper-trishuli-3a", "kali-gandaki-a", "marsyangdi", "madhya-marsyangdi", "trishuli", "kulekhani-cascade"}

_pages: dict[str, list[str]] = {}


def pages(repo: Path, slug: str) -> list[str]:
    if slug not in _pages:
        pdf = repo / PDFS[slug]
        if not pdf.exists():
            raise SystemExit(f"missing PDF: {pdf} (PDFs are gitignored; pass --repo-root)")
        out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
        _pages[slug] = out.split("\f")
    return _pages[slug]


def bs_tuple(text: str) -> tuple[int, int, int]:
    y, m, d = (int(t) for t in text.replace("-", ".").split("."))
    return y, m, d


def bs_fmt(text: str) -> str:
    y, m, d = bs_tuple(text)
    return f"{y}-{m:02d}-{d:02d}"


def bs_days(text: str) -> float:
    y, m, d = bs_tuple(text)
    return y * 365.25 + (m - 1) * 30.4 + d


def annex_rows(repo: Path) -> list[dict]:
    rows = []
    active = False
    for pno, text in enumerate(pages(repo, R26), 1):
        flat = " ".join(text.split())
        if "(Operation) as of FY 2082/83" in flat:
            active = True
        if "(Under Construction) as of FY 2082/83" in flat:
            break
        if not active:
            continue
        for line in text.split("\n"):
            m = re.search(r"(" + D + r")\s+(" + D + r")\s*$", line)
            k = re.search(r"\s(\d{2,7}(?:\.\d)?)\s+" + D + r"\s+" + D + r"\s*$", line)
            if m and k and float(k.group(1)) > 1000:
                rows.append({"page": pno, "text": re.sub(r"\s+", " ", line[:m.start()]).strip(), "kw": float(k.group(1)),
                             "ppa": m.group(1), "cod": m.group(2)})
    return rows


def rcod_rows(repo: Path, slug: str, marker: str) -> list[dict]:
    rows = []
    active = False
    for pno, text in enumerate(pages(repo, slug), 1):
        flat = " ".join(text.split())
        if marker in flat:
            active = True
        if "Different Stages of" in flat and active:
            break
        if not active:
            continue
        for line in text.split("\n"):
            m = re.search(r"\s(\d{3,7})\s+(" + D + r")\s+(" + D + r")", line)
            if m:
                rows.append({"page": pno, "text": re.sub(r"\s+", " ", line[:m.start()]).strip(), "kw": float(m.group(1)),
                             "ppa": m.group(2), "rcod": m.group(3), "slug": slug})
    return rows


def find(rows: list[dict], ppa: str, kw: float, tol: float = 0.4) -> dict | None:
    hits = [r for r in rows if r["ppa"] == ppa and abs(r["kw"] - kw) / kw < tol]
    return hits[0] if len(hits) == 1 else None


def load_inputs(repo: Path) -> tuple[dict, dict, list[dict]]:
    specs = {r["slug"]: r for r in csv.DictReader((ROOT / "data/project_specs.csv").open(encoding="utf-8"))}
    reg = {r["record_id"]: r for r in csv.DictReader((ROOT / "data/processed/tables/doed_hydropower_registry.csv").open(encoding="utf-8"))}
    overlay = list(csv.DictReader((ROOT / "data/processed/tables/doed_project_status_overlay.csv").open(encoding="utf-8")))
    return specs, reg, overlay


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def doed_cod(slug: str, specs: dict, reg: dict, overlay: list[dict]) -> dict | None:
    page = next(ROOT.glob(f"wiki/pages/*/{slug}.md"))
    m = re.search(r'^title:\s*"?(.*?)"?\s*$', page.read_text(encoding="utf-8"), re.M)
    title = m.group(1) if m else slug
    for o in overlay:
        if norm(o["local_project"]) == norm(title):
            for rid in o["doed_record_ids"].split(";"):
                r = reg.get(rid.strip())
                if r and r["cod_date_bs"]:
                    return r
    mm = re.search(r"record (\w+), COD ([\d-]+) BS", specs[slug]["source_note"])
    if mm:
        for r in reg.values():
            if r["record_number"] == mm.group(1) and r["cod_date_bs"] == mm.group(2) and r["source_page_id"].startswith("operating"):
                return r
    return None


def ad_year(bs: str) -> str:
    y, m, _ = (int(t) for t in bs.split("-"))
    if m <= 8:
        return str(y - 57)
    if m >= 10:
        return str(y - 56)
    return ""


PPA_COLUMNS = ["project_slug", "ppa_date", "ppa_contract_energy_gwh", "wet_rate_npr_kwh", "dry_rate_npr_kwh", "rate_basis",
               "escalation_note", "source_slug", "source_locator", "verified_on", "confidence", "notes"]
COD_COLUMNS = ["project_slug", "original_cod_target", "actual_cod", "actual_cod_ad_year", "slip_years", "source_slug",
               "source_locator", "verified_on", "confidence", "notes"]


def build(repo: Path) -> tuple[list[dict], list[dict], list[str]]:
    specs, reg, overlay = load_inputs(repo)
    annex = annex_rows(repo)
    uc = rcod_rows(repo, R20, "(Under Construction) as of FY 2076/77") + rcod_rows(repo, R21, "(Under Construction) as of FY 2077/78")
    uc_by_ppa: dict[tuple[str, str], dict] = {}
    for r in uc:  # R20 first, so the earliest report wins
        uc_by_ppa.setdefault((r["ppa"], str(round(r["kw"]))), r)
    by_cod: dict[str, list[dict]] = {}
    for a in annex:
        by_cod.setdefault(bs_fmt(a["cod"]), []).append(a)
    operating = [s for s, r in specs.items() if r["status"] == "operating"] + ["rasuwagadhi"]
    ppa_rows, cod_rows, log = [], [], []
    for slug in sorted(set(operating)):
        spec = specs[slug]
        cap_kw = float(spec["capacity_mw"]) * 1000 if spec["capacity_mw"] else 0
        dr = doed_cod(slug, specs, reg, overlay)
        a = None
        if slug in MANUAL_ANNEX:
            ppa, kw = MANUAL_ANNEX[slug]
            a = next((x for x in annex if x["ppa"] == ppa and x["kw"] == kw), None)
        elif dr:
            cands = [x for x in by_cod.get(dr["cod_date_bs"], []) if cap_kw and abs(x["kw"] - cap_kw) / cap_kw < 0.4]
            a = cands[0] if len(cands) == 1 else None
        # ---------------- COD history
        cod_bs: str | None = None
        cod_src, cod_loc, cod_conf = "", "", "high"
        cod_notes: list[str] = []
        if a:
            cod_bs, cod_src, cod_loc, cod_conf = bs_fmt(a["cod"]), R26, f"PDF p.{a['page']} Power Trade Department annex 'Status of IPPs and NEA's Subsidiary Companies owned Power Projects (Operation) as of FY 2082/83', Commercial Operation Date column", "high"
            if dr and bs_fmt(dr["cod_date_bs"]) != cod_bs:
                cod_notes.append(f"DoED operating register prints {dr['cod_date_bs']} BS (record {dr['record_number']})")
        elif dr and not dr["cod_date_bs"].startswith("2024-") and int(dr["cod_date_bs"][:4]) >= 2000:
            cod_bs, cod_src = bs_fmt(dr["cod_date_bs"]), "doed-hydropower-registry"
            cod_loc = f"DoED operating-plants register (snapshot {dr['source_updated_on']}), record {dr['record_number']}, COD column (cod_date_bs)"
            cod_conf = "high"
        target_text, slip, tsrc, tloc = "", "", cod_src if cod_bs else "", ""
        notes = list(cod_notes) if cod_bs else []
        if slug in TARGET_OVERRIDE:
            target_text, _, tsrc, tloc = TARGET_OVERRIDE[slug]
        if a:
            u = uc_by_ppa.get((a["ppa"], str(round(a["kw"]))))
            if u is None:
                # capacity may differ slightly between reports; fall back to PPA date plus +-40% capacity
                u = find(uc, a["ppa"], a["kw"])
            if u:
                target_text = f"{bs_fmt(u['rcod'])} BS"
                slip_val = (bs_days(cod_bs.replace("-", ".")) - bs_days(u["rcod"])) / 365.25
                slip = f"{max(slip_val, 0):.1f}"
                tsrc = u["slug"]
                tloc = f"PDF p.{u['page']} IPPs' Hydropower Projects (Under Construction) annex, Required Commercial Operation Date column (earliest report listing this project)"
                notes.append("slip_years derived here as actual COD minus required COD, BS months approximated at 30.4 days" + ("; early completion shown as 0" if slip_val < 0 else ""))
        if cod_bs:
            if slug == "chilime":
                notes.append("DoED register prints 2065-05-07 BS; the NEA annex date is used")
            if tloc and tsrc != cod_src:
                loc = f"actual: {cod_loc}; target: {tloc}"
                src = f"{cod_src}; {tsrc}" if tsrc != cod_src else cod_src
            else:
                loc, src = cod_loc, cod_src
            cod_rows.append({
                "project_slug": slug, "original_cod_target": target_text, "actual_cod": cod_bs + " BS", "actual_cod_ad_year": ad_year(cod_bs),
                "slip_years": slip, "source_slug": cod_src, "source_locator": loc + (f"; target source {tsrc}" if tloc and tsrc != cod_src else ""),
                "verified_on": VERIFIED_ON, "confidence": cod_conf, "notes": "; ".join(notes),
            })
        elif slug == "chameliya-hydropower":
            cod_rows.append({"project_slug": slug, "original_cod_target": "2011-06 (June 2011)", "actual_cod": "2018-02-10", "actual_cod_ad_year": "2018",
                             "slip_years": "6.6", "source_slug": "nea-generation-directorate-2081",
                             "source_locator": "Entity page chameliya-hydropower: 'Original COD target: June 2011' and 'Actual COD: February 10, 2018' (source page lacks page metadata)",
                             "verified_on": VERIFIED_ON, "confidence": "low",
                             "notes": 'slip_years derived here: 2011-06-30 to 2018-02-10 = 6.6 years; the entity page also says "nearly a decade behind schedule", which does not match its own dates'})
        else:
            log.append(f"no COD source: {slug}")
        # ---------------- PPA terms
        if slug in NO_PPA or not a:
            if slug not in NO_PPA:
                log.append(f"no annex PPA row: {slug}")
            continue
        ppa_bs = bs_fmt(a["ppa"])
        ps = PLANT_SPECIFIC.get(slug)
        annex_loc = f"PDF p.{a['page']} Power Trade Department annex (Operation) as of FY 2082/83, PPA Date column"
        if ps:
            row = {"project_slug": slug, "ppa_date": f"{ppa_bs} BS", "ppa_contract_energy_gwh": ps["contract"], "wet_rate_npr_kwh": ps["wet"],
                   "dry_rate_npr_kwh": ps["dry"], "rate_basis": "plant-specific", "escalation_note": ps["esc"], "source_slug": ps["source"],
                   "source_locator": f"{ps['loc']}; PPA date from {R26} {annex_loc}", "verified_on": VERIFIED_ON, "confidence": ps["conf"],
                   "notes": ps["notes"]}
        else:
            y, m, d = bs_tuple(a["ppa"])
            ptype = spec["project_type"] if slug in specs else ""
            applies = (y, m, d) >= RATE_EFFECTIVE_BS and ptype in ("", "RoR")
            note = []
            if slug in specs and spec["ppa_rate_wet_npr_kwh"]:
                note.append(f"project_specs.csv lists {spec['ppa_rate_wet_npr_kwh']} / {spec['ppa_rate_dry_npr_kwh']} without a cited source")
            if applies:
                if ptype == "":
                    note.append("plant type not recorded; run-of-river rate row assumed")
                row = {"project_slug": slug, "ppa_date": f"{ppa_bs} BS", "ppa_contract_energy_gwh": "", "wet_rate_npr_kwh": "4.8", "dry_rate_npr_kwh": "8.4",
                       "rate_basis": "standard-rate-assumed",
                       "escalation_note": "Not stated; ppa_standard_rates.csv lists 'not stated in source' for escalation",
                       "source_slug": R26, "source_locator": f"{annex_loc}; rates from data/ppa_standard_rates.csv rows ror-opt1-wet and ror-opt1-dry (posted rates effective 2074/01/14 BS)",
                       "verified_on": VERIFIED_ON, "confidence": "low", "notes": "; ".join(note)}
            else:
                reason = "PPA signed before the 2074/01/14 BS posted-rate schedule; earlier schedules are not on disk" if (y, m, d) < RATE_EFFECTIVE_BS else f"project type '{ptype}' is not run-of-river"
                row = {"project_slug": slug, "ppa_date": f"{ppa_bs} BS", "ppa_contract_energy_gwh": "", "wet_rate_npr_kwh": "", "dry_rate_npr_kwh": "",
                       "rate_basis": "not-sourced", "escalation_note": "", "source_slug": R26, "source_locator": annex_loc,
                       "verified_on": VERIFIED_ON, "confidence": "high", "notes": "; ".join([reason] + note)}
        if a["kw"] and cap_kw and abs(a["kw"] - cap_kw) / cap_kw > 0.05:
            row["notes"] = (row["notes"] + "; " if row["notes"] else "") + f"annex capacity {a['kw'] / 1000:g} MW vs project_specs.csv {cap_kw / 1000:g} MW"
        ppa_rows.append(row)
    return ppa_rows, cod_rows, log


def render(rows: list[dict], columns: list[str]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n")
    w.writeheader()
    w.writerows(sorted(rows, key=lambda r: r["project_slug"]))
    return buf.getvalue()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo-root", type=Path, default=ROOT)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    ppa, cod, log = build(args.repo_root.resolve())
    print(f"ppa rows: {len(ppa)}; cod rows: {len(cod)}; with original target: {sum(1 for r in cod if r['original_cod_target'])}")
    for line in log:
        print("note:", line)
    outputs = {PPA_OUT: render(ppa, PPA_COLUMNS), COD_OUT: render(cod, COD_COLUMNS)}
    status = 0
    for path, text in outputs.items():
        target = ROOT / path
        if args.check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                print(f"FAIL: {path} is stale", file=sys.stderr)
                status = 1
            else:
                print(f"OK: {path}")
        else:
            target.write_text(text, encoding="utf-8")
            print(f"wrote {path}")
    return status


if __name__ == "__main__":
    sys.exit(main())
