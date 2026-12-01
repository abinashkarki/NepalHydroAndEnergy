"""Schema, slug, date-format and key checks for the Phase 4 storage and pipeline CSVs."""
from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SOURCES = ROOT / "wiki" / "pages" / "sources"

SC_COLS = ["project_slug", "installed_mw", "annual_energy_gwh", "dry_energy_gwh", "dry_share_pct_computed", "effective_storage_mcm",
           "effective_storage_mcm_per_mw_computed", "total_cost_usd_m", "cost_basis", "cost_per_dry_gwh_usd_m_computed",
           "inundation_area_km2", "households_displaced", "ipsdp_rank_or_category", "downstream_plants_regulated", "downstream_system",
           "study_stage", "study_stage_asof", "source_slugs", "source_locator", "verified_on", "notes"]
MS_COLS = ["project_slug", "milestone", "date_bs", "date_ad", "is_original_target", "source_slug", "source_locator", "confidence",
           "verified_on", "slip_years_derived", "notes"]
CR_COLS = ["project_slug", "estimate_date", "date_basis", "amount", "amount_unit", "currency", "scope_note", "source_slug",
           "source_locator", "confidence", "verified_on"]
MILESTONES = {"survey_licence", "survey_application", "ded_expression_of_interest", "generation_licence_application", "generation_licence", "licence_expiry", "pda", "financial_close_deadline",
              "financial_close", "loan_closing", "construction_start", "cod_target", "cod_actual"}
CONF = {"high", "medium", "low"}
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
AD_FORMS = re.compile(r"^(\d{4}|\d{4}-\d{2}|\d{4}-\d{2}-\d{2}|\d{4}/\d{2})$")
BS_FORM = re.compile(r"^2[01]\d{2}-\d{2}-\d{2}$")


def load(name: str) -> tuple[list[str], list[dict[str, str]]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def source_exists(slug: str) -> bool:
    return (SOURCES / f"{slug}.md").exists()


class StoragePipelineDatasets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, specs = load("project_specs.csv")
        cls.spec_slugs = {r["slug"] for r in specs}
        cls.storage_slugs = {r["slug"] for r in specs if r.get("plant_class", "").startswith("storage-") and r["status"] != "cancelled"}

    def test_storage_comparison_schema_and_coverage(self):
        cols, rows = load("storage_comparison.csv")
        self.assertEqual(cols, SC_COLS)
        slugs = [r["project_slug"] for r in rows]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(set(slugs), self.storage_slugs)
        for r in rows:
            self.assertTrue(ISO.match(r["verified_on"]))
            self.assertTrue(r["source_slugs"] or r["source_locator"], r["project_slug"])
            for s in filter(None, r["source_slugs"].split(";")):
                self.assertTrue(source_exists(s), s)
            for s in filter(None, r["downstream_plants_regulated"].split(";")):
                self.assertIn(s, self.spec_slugs)

    def test_storage_comparison_computed_columns_use_sourced_inputs(self):
        _, rows = load("storage_comparison.csv")
        for r in rows:
            mw, ann, dry = r["installed_mw"], r["annual_energy_gwh"], r["dry_energy_gwh"]
            eff, cost = r["effective_storage_mcm"], r["total_cost_usd_m"]
            if dry and ann:
                self.assertAlmostEqual(float(r["dry_share_pct_computed"]), float(dry) / float(ann) * 100, delta=0.06)
            else:
                self.assertEqual(r["dry_share_pct_computed"], "")
            if eff:
                self.assertAlmostEqual(float(r["effective_storage_mcm_per_mw_computed"]), float(eff) / float(mw), delta=0.006)
            else:
                self.assertEqual(r["effective_storage_mcm_per_mw_computed"], "")
            if cost and dry:
                self.assertAlmostEqual(float(r["cost_per_dry_gwh_usd_m_computed"]), float(cost) / float(dry), delta=0.006)
            else:
                self.assertEqual(r["cost_per_dry_gwh_usd_m_computed"], "")
            if cost:
                self.assertTrue(r["cost_basis"], r["project_slug"])

    def test_milestones(self):
        cols, rows = load("project_milestones.csv")
        self.assertEqual(cols, MS_COLS)
        keys = set()
        for r in rows:
            self.assertIn(r["project_slug"], self.spec_slugs)
            self.assertIn(r["milestone"], MILESTONES)
            self.assertIn(r["confidence"], CONF)
            self.assertIn(r["is_original_target"], {"true", "false"})
            self.assertTrue(ISO.match(r["verified_on"]))
            self.assertTrue(r["date_bs"] or r["date_ad"])
            if r["date_bs"]:
                self.assertRegex(r["date_bs"], BS_FORM)
            if r["date_ad"]:
                self.assertRegex(r["date_ad"], AD_FORMS)
            self.assertTrue(r["source_slug"] or "http" in r["source_locator"], r)
            if r["source_slug"]:
                self.assertTrue(source_exists(r["source_slug"]), r["source_slug"])
            key = (r["project_slug"], r["milestone"], r["date_bs"], r["date_ad"], r["source_locator"])
            self.assertNotIn(key, keys)
            keys.add(key)
            if r["slip_years_derived"]:
                self.assertEqual(r["is_original_target"], "false")
                self.assertTrue(any(o["project_slug"] == r["project_slug"] and o["milestone"] == r["milestone"]
                                    and o["is_original_target"] == "true" for o in rows))
        self.assertTrue([r for r in rows if r["milestone"] == "licence_expiry"])

    def test_cost_revisions(self):
        cols, rows = load("project_cost_revisions.csv")
        self.assertEqual(cols, CR_COLS)
        keys = set()
        for r in rows:
            self.assertIn(r["project_slug"], self.spec_slugs)
            self.assertIn(r["confidence"], CONF)
            self.assertIn(r["date_basis"], {"stated", "document-date", "not-stated"})
            self.assertTrue(ISO.match(r["verified_on"]))
            if r["date_basis"] == "not-stated":
                self.assertEqual(r["estimate_date"], "")
            else:
                self.assertRegex(r["estimate_date"], r"^\d{4}-\d{2}(-\d{2})?$")
            self.assertGreater(float(r["amount"]), 0)
            self.assertTrue(r["currency"] and r["scope_note"])
            self.assertTrue(r["source_slug"] or "http" in r["source_locator"], r)
            if r["source_slug"]:
                self.assertTrue(source_exists(r["source_slug"]), r["source_slug"])
            key = (r["project_slug"], r["estimate_date"], r["amount"], r["currency"], r["source_locator"])
            self.assertNotIn(key, keys)
            keys.add(key)
        by: dict[str, list] = {}
        for r in rows:
            by.setdefault(r["project_slug"], []).append(r)
        for slug in ("dudhkoshi-storage", "tanahu-hydropower", "nalsyau-gad", "budhigandaki", "tamakoshi-v"):
            self.assertGreaterEqual(len(by[slug]), 2, slug)


if __name__ == "__main__":
    unittest.main()
