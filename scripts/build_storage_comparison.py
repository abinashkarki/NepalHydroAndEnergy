#!/usr/bin/env python3
"""Render data/storage_comparison.csv into the storage-shortlist synthesis page.

Writes only the text between the ``generated:storage-comparison`` markers; prose
outside the markers is never touched. Use ``--check`` to fail when the page is stale.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "storage_comparison.csv"
PAGE = ROOT / "wiki" / "pages" / "syntheses" / "storage-shortlist-compared.md"
START = "<!-- generated:storage-comparison:start -->"
END = "<!-- generated:storage-comparison:end -->"


def fmt(value: str, places: int | None = None) -> str:
    if value in ("", None):
        return "n/a"
    if places is None:
        return value
    return f"{float(value):,.{places}f}"


def short_category(text: str) -> str:
    return text.split(";")[0].strip() if text else "n/a"


def render(rows: list[dict[str, str]]) -> str:
    ordered = sorted(rows, key=lambda r: (r["dry_energy_gwh"] == "", -float(r["dry_energy_gwh"] or 0), r["project_slug"]))
    lines = [
        START,
        "",
        "Sorted by dry-season energy (plants with no sourced dry figure last). `(c)` marks columns computed in this repo from the sourced inputs shown; `n/a` means no sourced value. Cost is not price-aligned: MP2014 rows are 2014 study estimates, Dudhkoshi and Tanahu are NEA 2025-26 estimates, and Karnali Chisapani is the 1989 feasibility estimate at 1988 prices.",
        "",
        "| Project | MW | Annual GWh | Dry GWh | Dry share % (c) | Effective storage MCM | MCM per MW (c) | Cost USD m | USD m per dry GWh (c) | Reservoir km2 | Households | JICA 2018 progress / risk or IPSDP status | Stage |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in ordered:
        slug = r["project_slug"]
        lines.append(
            "| [[{slug}]] | {mw} | {ann} | {dry} | {share} | {eff} | {per} | {cost} | {cpd} | {area} | {hh} | {ips} | {stage} |".format(
                slug=slug,
                mw=fmt(r["installed_mw"]),
                ann=fmt(r["annual_energy_gwh"]),
                dry=fmt(r["dry_energy_gwh"]),
                share=fmt(r["dry_share_pct_computed"]),
                eff=fmt(r["effective_storage_mcm"]),
                per=fmt(r["effective_storage_mcm_per_mw_computed"]),
                cost=fmt(r["total_cost_usd_m"]),
                cpd=fmt(r["cost_per_dry_gwh_usd_m_computed"]),
                area=fmt(r["inundation_area_km2"]),
                hh=fmt(r["households_displaced"]),
                ips=short_category(r["ipsdp_rank_or_category"]),
                stage=short_category(r["study_stage"]),
            )
        )
    lines += ["", f"{len(rows)} storage plants from [[hydropower-system]] specs. Full source locators, notes and verification dates are in `data/storage_comparison.csv`.", "", END]
    return "\n".join(lines)


def splice(text: str, block: str) -> str:
    if START not in text or END not in text:
        raise SystemExit(f"{PAGE} is missing the generated markers")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return head + block + tail


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 if the page block is stale")
    args = parser.parse_args(argv)
    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    text = PAGE.read_text(encoding="utf-8")
    new = splice(text, render(rows))
    if args.check:
        if new != text:
            print("storage comparison block is stale; run scripts/build_storage_comparison.py", file=sys.stderr)
            return 1
        return 0
    if new != text:
        PAGE.write_text(new, encoding="utf-8")
        print(f"updated {PAGE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
