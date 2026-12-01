#!/usr/bin/env python3
"""Render the "Promised vs. Delivered" cohort table into the listed-hydropower synthesis.

Joins data/ipo_promises.csv (what offering documents projected) with the later record in
data/plant_cod_history.csv, data/nepse_hydro_performance.csv and data/hydro_credit_ratings.csv.
One row per company with at least one offering record. A cell is filled only when every input
it needs is sourced in those files; projections are read out of the CSV note text, never typed
in here. Writes only the text between the ``generated:promised-vs-delivered`` markers; prose
outside the markers is never touched. Use ``--check`` to fail when the page is stale.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import bs_date  # noqa: E402

DATA = ROOT / "data"
PAGE = ROOT / "wiki" / "pages" / "syntheses" / "listed-hydropower-promised-vs-delivered.md"
START = "<!-- generated:promised-vs-delivered:start -->"
END = "<!-- generated:promised-vs-delivered:end -->"

# Strongest first. The weakest input of a row is the one latest in this list.
TIER_ORDER = ["audited", "regulator", "unaudited-quarterly", "rating-rationale", "secondary"]
MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], start=1)}
COD_RE = re.compile(r"^(mid-)?(" + "|".join(MONTHS) + r")\s+(\d{4})", re.I)
NUM = r"([\d][\d,]*(?:\.\d+)?)"
PROMISED_COST_RE = re.compile(r"(?:total )?project cost\s+(?:of\s+)?NPR\s+" + NUM + r"\s*m", re.I)
INITIAL_COST_RE = re.compile(r"(?:initial|earlier)\s+NPR\s+" + NUM + r"\s*m", re.I)
ACTUAL_COST_RE = re.compile(r"completed at ~?NPR\s+" + NUM + r"\s+million", re.I)
EPS_PAIR_RE = re.compile(r"(?:FY)?\s*(\d{4}/\d{2,3})\s+(\d+(?:\.\d+)?)")


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def weakest(tiers: list[str]) -> str:
    known = [t for t in tiers if t in TIER_ORDER]
    return max(known, key=TIER_ORDER.index) if known else ""


def cap_tier(tier: str, cap: str) -> str:
    return weakest([tier, cap])


def num(text: str) -> float:
    return float(text.replace(",", ""))


def parse_promised_cod(text: str) -> tuple[str, date | None]:
    """Return (display text, mid-month date). 'Not stated' and other prose give ('', None)."""
    match = COD_RE.match((text or "").strip())
    if not match:
        return "", None
    month, year = MONTHS[match.group(2).lower()], int(match.group(3))
    shown = f"{'mid-' if match.group(1) else ''}{match.group(2).capitalize()} {year}"
    return shown, date(year, month, 15)


def parse_projected_cost(note: str) -> tuple[float | None, float | None]:
    """(initial estimate, projected cost) in NPR m as stated in an offering note."""
    projected = PROMISED_COST_RE.search(note or "")
    initial = INITIAL_COST_RE.search(note or "")
    return (num(initial.group(1)) if initial else None, num(projected.group(1)) if projected else None)


def parse_projected_eps(note: str) -> dict[str, float]:
    match = re.search(r"projected EPS", note or "", re.I)
    if not match:
        return {}
    tail = re.split(r";|\(actual", note[match.end():], maxsplit=1)[0]
    return {fy: float(v) for fy, v in EPS_PAIR_RE.findall(tail)}


def parse_actual_cost(text: str) -> float | None:
    match = ACTUAL_COST_RE.search(text or "")
    return num(match.group(1)) if match else None


def money(value: float) -> str:
    return f"{value:,.0f}" if value >= 100 or value == int(value) else f"{value:,.1f}"


def fy_label(fy: str) -> str:
    return f"FY {fy}"


def rating_text(row: dict[str, str]) -> str:
    rating = re.sub(r"^\[[^\]]+\]\s*", "", row["rating"])
    agency = "ICRA" if row["agency"].startswith("ICRA") else "CARE"
    kind = "issuer" if row["instrument"].lower().startswith("issuer") else "loan"
    return f"{rating} ({agency} {kind}, {row['rating_date']})"


def build_rows() -> list[dict]:
    companies = {r["company_slug"]: r for r in read("listed_hydro_companies.csv")}
    promises: dict[str, list[dict]] = {}
    for r in read("ipo_promises.csv"):
        promises.setdefault(r["company_slug"], []).append(r)
    cods = {r["project_slug"]: r for r in read("plant_cod_history.csv")}
    performance: dict[str, list[dict]] = {}
    for r in read("nepse_hydro_performance.csv"):
        performance.setdefault(r["company_slug"], []).append(r)
    ratings: dict[str, list[dict]] = {}
    for r in read("hydro_credit_ratings.csv"):
        ratings.setdefault(r["company_slug"], []).append(r)

    out = []
    for slug in sorted(promises, key=lambda s: companies[s]["company_name"].lower()):
        company = companies[slug]
        offers = sorted(promises[slug], key=lambda r: (r["sebon_record_date"] or r["issue_open_date"] or "9999", r["offering_type"]))
        tiers = [r["confidence_tier"] for r in offers]
        mapped = [p for p in company["plants_owned"].split(";") if p.strip()]
        plant = mapped[0].strip() if len(mapped) == 1 else ""
        row: dict = {"slug": slug, "name": company["company_name"], "plant": plant}

        # Promised COD: the first IPO-era row that states a month and year (ICRA grading or prospectus).
        promised_txt, promised_date, cod_row = "", None, None
        for r in offers:
            shown, when = parse_promised_cod(r["projected_cod"])
            if when:
                promised_txt, promised_date, cod_row = shown, when, r
                break
        row["promised_cod"] = promised_txt
        if cod_row is not None:
            tiers.append(cap_tier(cod_row["confidence_tier"], "rating-rationale") if cod_row["projection_source_url"] else cod_row["confidence_tier"])

        # Actual COD and NEA required-COD slip, only when the company maps to exactly one plant.
        actual_date, nea_slip = None, ""
        cod = cods.get(plant)
        if cod and cod["actual_cod"].endswith("BS"):
            actual_date = bs_date.bs_str_to_ad(cod["actual_cod"].split()[0])
            nea_slip = cod["slip_years"]
            tiers.append("regulator")
        row["actual_cod"] = actual_date.isoformat() if actual_date else ""
        row["slip"] = f"{(actual_date - promised_date).days / 365.25:.1f}" if actual_date and promised_date else ""
        row["nea_slip"] = nea_slip

        # Cost: only where a completed cost is sourced as well as an IPO-era figure.
        cost_cell = ""
        actual_cost, cost_rating = None, None
        for r in ratings.get(slug, []):
            if r["observation_topic"] == "cost" and parse_actual_cost(r["key_observation"]):
                actual_cost, cost_rating = parse_actual_cost(r["key_observation"]), r
                break
        if actual_cost:
            for r in offers:
                initial, projected = parse_projected_cost(r["projected_revenue_or_return_note"])
                if projected:
                    steps = [v for v in (initial, projected, actual_cost) if v]
                    cost_cell = " → ".join(money(v) for v in steps) + f" (+{(actual_cost / steps[0] - 1) * 100:.0f}%)"
                    tiers += [cap_tier(r["confidence_tier"], "rating-rationale") if r["projection_source_url"] else r["confidence_tier"], "rating-rationale"]
                    break
        row["cost"] = cost_cell

        # EPS: projected (latest offering that projects a fiscal year) against a reported EPS for the same year.
        actuals = {p["fiscal_year_bs"]: p for p in performance.get(slug, []) if p["eps_npr"]}
        projected: dict[str, tuple[float, dict]] = {}
        for r in offers:
            for fy, value in parse_projected_eps(r["projected_revenue_or_return_note"]).items():
                projected[fy] = (value, r)
        eps_bits = []
        for fy in sorted(set(projected) & set(actuals)):
            eps_bits.append(f"{projected[fy][0]:g} vs {actuals[fy]['eps_npr']} ({fy_label(fy)}{', unaudited Q4' if actuals[fy]['confidence_tier'] == 'unaudited-quarterly' else ''})")
            tiers += [projected[fy][1]["confidence_tier"], actuals[fy]["confidence_tier"]]
        row["eps"] = "; ".join(eps_bits)

        # Delivered energy: latest year with a stated percentage of contract or design energy.
        delivered = [p for p in performance.get(slug, []) if p["delivery_vs_contract_pct"]]
        delivered.sort(key=lambda p: p["fiscal_year_bs"])
        if delivered:
            p = delivered[-1]
            part = ", partial year" if "partial year" in p["notes"].lower() else ""
            base = ", vs deemed-energy target" if "deemed" in p["notes"].lower() else ""
            row["delivered"] = f"{p['delivery_vs_contract_pct']}% ({fy_label(p['fiscal_year_bs'])}{part}{base})"
            tiers.append(p["confidence_tier"])
        else:
            row["delivered"] = ""

        # Rights issues in the offering file.
        rights = [r for r in offers if r["offering_type"] == "right"]
        if rights:
            amounts = [r["amount_npr_m"] for r in rights]
            total = f"; NPR {money(sum(num(a) for a in amounts))} m" if all(amounts) else ""
            row["rights"] = f"{len(rights)}{total}"
        else:
            row["rights"] = ""

        latest = sorted(ratings.get(slug, []), key=lambda r: (r["rating_date"], r["instrument"].lower().startswith("issuer")))
        if latest:
            row["rating"] = rating_text(latest[-1])
            tiers.append("rating-rationale")
        else:
            row["rating"] = ""

        row["tier"] = weakest(tiers)
        out.append(row)
    return out


def tier_counts(rows: list[dict]) -> str:
    return ", ".join(f"{t} {sum(1 for r in rows if r['tier'] == t)}" for t in TIER_ORDER if any(r["tier"] == t for r in rows))


def coverage(rows: list[dict]) -> str:
    def n(key: str) -> int:
        return sum(1 for r in rows if r[key])
    return (
        f"{len(rows)} companies with an offering record. Cells filled: promised COD {n('promised_cod')}, "
        f"actual COD {n('actual_cod')}, slip against the offering-era promise {n('slip')}, slip against NEA's required COD {n('nea_slip')}, "
        f"promised and completed cost {n('cost')}, projected and reported EPS {n('eps')}, "
        f"delivered energy {n('delivered')}, at least one rights issue {n('rights')}, a rating {n('rating')}. "
        f"Weakest-tier counts: {tier_counts(rows)}."
    )


def render(rows: list[dict]) -> str:
    lines = [
        START,
        "",
        "One row per company with an offering record in `data/ipo_promises.csv`. A blank cell means no sourced value, not zero. "
        "Promised COD is the month stated in an IPO-era document (ICRA IPO grading or prospectus), taken as the 15th; slips are in years "
        "(actual minus promised, to one decimal) and are measured only where the company maps to one plant. "
        "\"NEA RCOD slip\" is NEA's required commercial operation date from its project annexes, a regulator-side target kept separate from the offering-era promise. "
        "Cost reads initial estimate → IPO-grading estimate → completed cost, with the percentage being completed over the first figure. "
        "EPS pairs a prospectus projection with the reported figure for the same fiscal year. "
        "Rights issues are the count and total amount in the offering file. "
        "Tier is the weakest input behind the row (audited > regulator > unaudited-quarterly > rating-rationale > secondary); a projection quoted from an ICRA IPO grading counts as `rating-rationale` even when the offering record is a SEBON prospectus.",
        "",
        "| Company | Promised COD | Actual COD | Slip (yr) | NEA RCOD slip (yr) | Cost, NPR m | EPS, projected vs reported | Delivered vs contract or design | Rights issues | Latest rating | Weakest tier |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        name = r["name"]
        lines.append(
            "| " + " | ".join([
                name, r["promised_cod"], r["actual_cod"], r["slip"], r["nea_slip"], r["cost"], r["eps"],
                r["delivered"], r["rights"], r["rating"], f"`{r['tier']}`" if r["tier"] else "",
            ]) + " |"
        )
    lines += ["", coverage(rows), "", END]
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
    text = PAGE.read_text(encoding="utf-8")
    new = splice(text, render(build_rows()))
    if args.check:
        if new != text:
            print("promised-vs-delivered block is stale; run scripts/build_promised_vs_delivered.py", file=sys.stderr)
            return 1
        return 0
    if new != text:
        PAGE.write_text(new, encoding="utf-8")
        print(f"updated {PAGE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
