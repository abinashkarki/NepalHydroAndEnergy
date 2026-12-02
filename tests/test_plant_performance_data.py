from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SOURCE_PAGES = {p.stem for p in (ROOT / "wiki" / "pages" / "sources").glob("*.md")}
PROJECT_PAGES = {p.stem for p in (ROOT / "wiki" / "pages").glob("*/*.md")}
SPEC_SLUGS = {r["slug"] for r in csv.DictReader((DATA / "project_specs.csv").open(encoding="utf-8"))}

GEN_COLUMNS = [
    "plant_name", "project_slug", "ownership_class", "installed_capacity_mw", "fiscal_year_ad",
    "actual_generation_gwh", "contracted_or_design_gwh", "implied_plf_pct", "source_slug",
    "source_locator", "verified_on", "confidence", "notes",
]
PPA_COLUMNS = [
    "project_slug", "ppa_date", "ppa_contract_energy_gwh", "wet_rate_npr_kwh", "dry_rate_npr_kwh", "rate_basis",
    "escalation_note", "source_slug", "source_locator", "verified_on", "confidence", "notes",
]
COD_COLUMNS = [
    "project_slug", "original_cod_target", "actual_cod", "actual_cod_ad_year", "slip_years", "source_slug",
    "source_locator", "verified_on", "confidence", "notes",
]
CURTAIL_COLUMNS = [
    "project_slug", "fiscal_year", "metric", "value", "unit", "source_slug", "source_locator", "verified_on",
    "confidence", "notes",
]
CONFIDENCE = {"high", "medium", "low"}


def read(name: str, columns: list[str]) -> list[dict]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == columns, (name, reader.fieldnames)
        return list(reader)


class CommonChecks(unittest.TestCase):
    def check_row(self, row: dict, label: str, slug_key: str = "project_slug", allow_system: bool = False) -> None:
        slug = row[slug_key]
        if slug and not (allow_system and slug == "system"):
            self.assertIn(slug, PROJECT_PAGES, label)
        self.assertIn(row["source_slug"], SOURCE_PAGES, label)
        self.assertTrue(row["source_locator"].strip(), label)
        self.assertEqual(row["verified_on"], "2026-12-01", label)
        self.assertIn(row["confidence"], CONFIDENCE, label)

    @staticmethod
    def number(value: str) -> float:
        return float(value)


class PlantAnnualGenerationTests(CommonChecks):
    def test_schema_keys_and_ranges(self) -> None:
        rows = read("plant_annual_generation.csv", GEN_COLUMNS)
        keys = [(r["plant_name"], r["fiscal_year_ad"]) for r in rows]
        self.assertEqual(len(keys), len(set(keys)))
        for row in rows:
            label = f"{row['plant_name']} {row['fiscal_year_ad']}"
            self.check_row(row, label)
            self.assertRegex(row["fiscal_year_ad"], r"^20\d\d/\d\d$", label)
            gwh = self.number(row["actual_generation_gwh"])
            mw = self.number(row["installed_capacity_mw"])
            self.assertGreaterEqual(gwh, 0, label)
            self.assertLess(gwh, mw * 8.76 * 1.2 + 0.001, label)
            if row["implied_plf_pct"]:
                self.assertLessEqual(self.number(row["implied_plf_pct"]), 120, label)
            if row["source_slug"].startswith("nea-annual-report"):
                self.assertRegex(row["source_locator"], r"PDF p\.\d+", label)

    def test_upper_tamakoshi_covers_four_years_with_later_report_kept(self) -> None:
        rows = {r["fiscal_year_ad"]: r for r in read("plant_annual_generation.csv", GEN_COLUMNS)
                if r["project_slug"] == "upper-tamakoshi"}
        self.assertEqual({"2022/23", "2023/24", "2024/25", "2025/26"}, set(rows) & {"2022/23", "2023/24", "2024/25", "2025/26"})
        self.assertEqual(rows["2024/25"]["actual_generation_gwh"], "1527.77")
        self.assertIn("1,529.07", rows["2024/25"]["notes"])


    def test_history_covers_twenty_plants_with_four_or_more_years(self) -> None:
        rows = read("plant_annual_generation.csv", GEN_COLUMNS)
        years: dict[str, set] = {}
        for r in rows:
            years.setdefault(r["plant_name"], set()).add(r["fiscal_year_ad"])
        self.assertGreaterEqual(sum(1 for y in years.values() if len(y) >= 4), 20)

    def test_nea_owned_plants_have_no_gap_years(self) -> None:
        rows = [r for r in read("plant_annual_generation.csv", GEN_COLUMNS) if r["plant_name"] == "Kaligandaki A"]
        self.assertEqual(len(rows), 9)


class PlantPpaTermsTests(CommonChecks):
    def test_rows(self) -> None:
        rows = read("plant_ppa_terms.csv", PPA_COLUMNS)
        self.assertGreaterEqual(len(rows), 40)
        slugs = [r["project_slug"] for r in rows]
        self.assertEqual(len(slugs), len(set(slugs)))
        standard = {r["rate_id"]: r for r in csv.DictReader((DATA / "ppa_standard_rates.csv").open(encoding="utf-8"))}
        for row in rows:
            label = row["project_slug"]
            self.assertIn(label, SPEC_SLUGS, label)
            self.check_row(row, label)
            self.assertIn(row["rate_basis"], {"plant-specific", "standard-rate-assumed", "not-sourced"}, label)
            for col in ("ppa_contract_energy_gwh", "wet_rate_npr_kwh", "dry_rate_npr_kwh"):
                if row[col]:
                    value = self.number(row[col])
                    self.assertGreater(value, 0, label)
            for col in ("wet_rate_npr_kwh", "dry_rate_npr_kwh"):
                if row[col]:
                    self.assertLess(self.number(row[col]), 20, label)
            if row["ppa_date"]:
                self.assertRegex(row["ppa_date"], r"^(19|20)\d\d(-\d\d(-\d\d)?)?( BS)?$", label)
            self.assertTrue(row["ppa_date"], label)
            if row["rate_basis"] == "not-sourced":
                self.assertEqual((row["wet_rate_npr_kwh"], row["dry_rate_npr_kwh"]), ("", ""), label)
            if row["rate_basis"] == "standard-rate-assumed":
                self.assertTrue(row["ppa_date"].endswith(" BS"), label)
                self.assertGreaterEqual(row["ppa_date"][:10], "2074-01-14", label)
            if row["rate_basis"] == "standard-rate-assumed":
                self.assertEqual(float(row["wet_rate_npr_kwh"]), float(standard["ror-opt1-wet"]["rate_npr_kwh"]), label)
                self.assertEqual(float(row["dry_rate_npr_kwh"]), float(standard["ror-opt1-dry"]["rate_npr_kwh"]), label)


class PlantCodHistoryTests(CommonChecks):
    def test_rows(self) -> None:
        rows = read("plant_cod_history.csv", COD_COLUMNS)
        slugs = [r["project_slug"] for r in rows]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertGreaterEqual(len(rows), 50)
        self.assertGreaterEqual(sum(1 for r in rows if r["original_cod_target"]), 20)
        for row in rows:
            label = row["project_slug"]
            self.assertIn(label, SPEC_SLUGS, label)
            self.check_row(row, label)
            for extra in re.findall(r"target source ([a-z0-9-]+)", row["source_locator"]):
                self.assertIn(extra, SOURCE_PAGES, label)
            self.assertRegex(row["actual_cod"], r"^\d{4}-\d\d-\d\d( BS)?$", label)
            if row["actual_cod_ad_year"]:
                year = int(row["actual_cod_ad_year"])
                self.assertTrue(1960 <= year <= 2027, label)
            if row["slip_years"]:
                self.assertTrue(row["original_cod_target"], label)
                self.assertGreater(self.number(row["slip_years"]), 0, label)
            if row["source_slug"] in ("doed-hydropower-registry", "nea-annual-report-fy2025-26"):
                self.assertRegex(row["actual_cod"], r" BS$", label)


class PlantCurtailmentTests(CommonChecks):
    def test_rows(self) -> None:
        rows = read("plant_curtailment_notes.csv", CURTAIL_COLUMNS)
        keys = [(r["project_slug"], r["fiscal_year"], r["metric"]) for r in rows]
        self.assertEqual(len(keys), len(set(keys)))
        for row in rows:
            label = "|".join(keys[rows.index(row)])
            self.check_row(row, label, allow_system=True)
            self.assertTrue(row["project_slug"] == "system" or row["project_slug"] in PROJECT_PAGES, label)
            self.assertRegex(row["fiscal_year"], r"^20\d\d/\d\d$", label)
            self.assertGreaterEqual(self.number(row["value"]), 0, label)
            self.assertTrue(row["unit"], label)
            self.assertTrue(re.search(r"\S", row["metric"]), label)


if __name__ == "__main__":
    unittest.main()
