from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TIERS = {"audited", "regulator", "unaudited-quarterly", "rating-rationale", "secondary"}
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")

COMPANY_COLUMNS = [
    "company_slug", "company_name", "nepse_ticker", "listing_date", "sector", "paid_up_capital_npr_m", "paid_up_as_of",
    "promoter_pct", "public_pct", "plants_owned", "plants_owned_unmapped", "parent_group", "website", "source_slug",
    "source_url", "source_locator", "confidence_tier", "verified_on", "notes",
]
IPO_COLUMNS = [
    "company_slug", "offering_type", "issue_open_date", "units", "price_npr", "amount_npr_m", "allotment_note",
    "projected_cod", "projected_annual_energy_gwh", "projected_revenue_or_return_note", "prospectus_url",
    "source_locator", "confidence_tier", "verified_on", "sebon_record_date", "projection_source_url",
    "projected_cost_npr_m", "initial_cost_npr_m", "projected_eps_by_fy", "promised_cod_date",
]
RATING_COLUMNS = [
    "company_slug", "agency", "instrument", "rating", "outlook", "rating_date", "observation_topic",
    "key_observation", "source_url", "source_locator", "verified_on",
]


def read(name: str) -> tuple[list[str], list[dict[str, str]]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def pages(kind: str) -> set[str]:
    return {p.stem for p in (ROOT / "wiki" / "pages" / kind).glob("*.md")}


class ListedHydroLayerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cols_c, cls.companies = read("listed_hydro_companies.csv")
        cls.cols_i, cls.ipos = read("ipo_promises.csv")
        cls.cols_r, cls.ratings = read("hydro_credit_ratings.csv")
        cls.slugs = {r["company_slug"] for r in cls.companies}
        cls.sources = pages("sources")
        cls.all_pages = {p.stem for p in (ROOT / "wiki" / "pages").glob("*/*.md")}

    def test_company_census_schema_and_keys(self) -> None:
        self.assertEqual(self.cols_c, COMPANY_COLUMNS)
        self.assertGreaterEqual(len(self.companies), 90)
        self.assertEqual(len(self.slugs), len(self.companies))
        tickers = [r["nepse_ticker"] for r in self.companies]
        self.assertTrue(all(tickers))
        self.assertEqual(len(tickers), len(set(tickers)))

    def test_company_rows_are_sourced_and_mapped(self) -> None:
        for r in self.companies:
            label = r["company_slug"]
            self.assertIn(r["confidence_tier"], TIERS, label)
            self.assertIn(r["source_slug"], self.sources, label)
            self.assertTrue(r["source_url"].startswith("https://"), label)
            self.assertTrue(r["source_locator"], label)
            self.assertRegex(r["verified_on"], ISO, label)
            self.assertRegex(r["paid_up_as_of"], ISO, label)
            if r["paid_up_capital_npr_m"]:
                self.assertGreater(float(r["paid_up_capital_npr_m"]), 0, label)
            for slug in filter(None, r["plants_owned"].split(";")):
                self.assertIn(slug, self.all_pages, f"{label}: {slug}")

    def test_pilot_companies_are_listed(self) -> None:
        tickers = {r["nepse_ticker"] for r in self.companies}
        for t in ["UPPER", "CHCL", "SJCL", "RHPL", "MBJC", "BPCL", "AHPC", "SHPC", "SAHAS", "API", "RIDI", "BARUN",
                  "NHPC", "KKHC", "HPPL"]:
            self.assertIn(t, tickers)

    def test_major_developer_tickers_match_census(self) -> None:
        _, devs = read("major_developers_nepse.csv")
        listed = {r["nepse_ticker"] for r in self.companies}
        filled = [d["nepse_ticker"] for d in devs if d["nepse_ticker"]]
        self.assertGreaterEqual(len(filled), 6)
        for t in filled:
            self.assertIn(t, listed)

    def test_ipo_promises_schema_and_sources(self) -> None:
        self.assertEqual(self.cols_i, IPO_COLUMNS)
        keys = [(r["company_slug"], r["offering_type"], r["units"], r["sebon_record_date"], r["source_locator"]) for r in self.ipos]
        self.assertEqual(len(keys), len(set(keys)))
        for r in self.ipos:
            label = f"{r['company_slug']} {r['offering_type']} {r['units']}"
            self.assertIn(r["company_slug"], self.slugs, label)
            self.assertIn(r["offering_type"], {"IPO", "FPO", "right", "local"}, label)
            self.assertIn(r["confidence_tier"], TIERS, label)
            self.assertTrue(r["source_locator"], label)
            self.assertRegex(r["verified_on"], ISO, label)
            for col in ("units", "price_npr", "amount_npr_m"):
                if r[col]:
                    float(r[col])
            if r["units"] and r["price_npr"] and r["amount_npr_m"] and r["confidence_tier"] != "secondary":
                self.assertAlmostEqual(float(r["units"]) * float(r["price_npr"]) / 1e6, float(r["amount_npr_m"]), delta=0.6, msg=label)
            if r["prospectus_url"]:
                self.assertTrue(r["prospectus_url"].startswith("https://www.sebon.gov.np/"), label)
            if r["confidence_tier"] == "regulator":
                self.assertTrue(r["prospectus_url"], label)
            if r["sebon_record_date"]:
                self.assertRegex(r["sebon_record_date"], ISO, label)
            for col in ("projected_cost_npr_m", "initial_cost_npr_m"):
                if r[col]:
                    self.assertGreater(float(r[col]), 0, label)
            if r["projected_eps_by_fy"]:
                self.assertRegex(r["projected_eps_by_fy"], r"^\d{4}/\d{2,3}:-?\d+(\.\d+)?(;\d{4}/\d{2,3}:-?\d+(\.\d+)?)*$", label)
            if r["promised_cod_date"]:
                self.assertRegex(r["promised_cod_date"], r"^\d{4}-\d{2}(-15)?$", label)

    def test_ratings_schema_quotes_and_keys(self) -> None:
        self.assertEqual(self.cols_r, RATING_COLUMNS)
        keys = [(r["company_slug"], r["agency"], r["instrument"], r["rating_date"], r["observation_topic"]) for r in self.ratings]
        self.assertEqual(len(keys), len(set(keys)))
        for r in self.ratings:
            label = f"{r['company_slug']} {r['rating_date']}"
            self.assertIn(r["company_slug"], self.slugs, label)
            self.assertIn(r["agency"], {"ICRA Nepal", "CARE Ratings Nepal"}, label)
            self.assertRegex(r["rating_date"], ISO, label)
            self.assertLessEqual(len(r["key_observation"].split()), 30, label)
            self.assertTrue(r["key_observation"], label)
            self.assertTrue(r["source_url"].startswith("https://"), label)
            self.assertTrue(r["source_locator"], label)
            self.assertRegex(r["verified_on"], ISO, label)

    def test_new_datasets_have_companion_page(self) -> None:
        self.assertIn("data-listed-hydro-companies", pages("data"))


if __name__ == "__main__":
    unittest.main()
