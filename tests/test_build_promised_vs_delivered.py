import csv
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_promised_vs_delivered as bpd  # noqa: E402


def rows_by_slug() -> dict[str, dict]:
    return {r["slug"]: r for r in bpd.build_rows()}


class ParseHelpers(unittest.TestCase):
    def test_promised_cod(self):
        self.assertEqual(bpd.parse_promised_cod("2019-01-15"), ("mid-January 2019", date(2019, 1, 15)))
        self.assertEqual(bpd.parse_promised_cod("2020-02-15")[0], "mid-February 2020")
        self.assertEqual(bpd.parse_promised_cod("2015-11"), ("November 2015", date(2015, 11, 15)))

    def test_unstated_cod_is_empty(self):
        self.assertEqual(bpd.parse_promised_cod(""), ("", None))

    def test_malformed_cod_is_rejected(self):
        for bad in ("mid-January 2019", "2019-13", "2019-01-07"):
            with self.assertRaises(ValueError, msg=bad):
                bpd.parse_promised_cod(bad)

    def test_projected_cost(self):
        self.assertEqual(bpd.parse_cost("35294"), 35294.0)
        self.assertEqual(bpd.parse_cost("16404.348"), 16404.348)
        self.assertIsNone(bpd.parse_cost(""))

    def test_projected_eps(self):
        self.assertEqual(bpd.parse_projected_eps("2079/80:0.94;2080/81:15.83;2081/82:16.62"), {"2079/80": 0.94, "2080/81": 15.83, "2081/82": 16.62})
        self.assertEqual(bpd.parse_projected_eps(""), {})
        with self.assertRaises(ValueError):
            bpd.parse_projected_eps("FY2081/82 16.62")

    def test_actual_cost(self):
        self.assertEqual(bpd.parse_actual_cost("was originally budgeted at ~NPR 35,294 million but was completed at ~NPR 90,139 million (~NPR 198 million/MW)"), 90139.0)
        self.assertIsNone(bpd.parse_actual_cost("limited cooperation"))

    def test_weakest_tier(self):
        self.assertEqual(bpd.weakest(["audited", "regulator"]), "regulator")
        self.assertEqual(bpd.weakest(["regulator", "secondary", "audited"]), "secondary")
        self.assertEqual(bpd.weakest([]), "")


class StructuredColumns(unittest.TestCase):
    def test_columns_are_well_formed(self):
        with (bpd.DATA / "ipo_promises.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        for r in rows:
            bpd.parse_promised_cod(r["promised_cod_date"])
            bpd.parse_projected_eps(r["projected_eps_by_fy"])
            for col in ("projected_cost_npr_m", "initial_cost_npr_m"):
                bpd.parse_cost(r[col])
            if r["initial_cost_npr_m"]:
                self.assertTrue(r["projected_cost_npr_m"], r["company_slug"])
        self.assertTrue(any(r["promised_cod_date"] for r in rows))
        self.assertTrue(any(r["projected_eps_by_fy"] for r in rows))

    def test_structured_values_match_notes(self):
        # Each structured figure was filled from sourced note text; the figure must still appear in the notes.
        with (bpd.DATA / "ipo_promises.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        for r in rows:
            note = r["projected_revenue_or_return_note"].replace(",", "")
            for col in ("projected_cost_npr_m", "initial_cost_npr_m"):
                if r[col] and r["company_slug"] != "sahas-urja-limited":
                    self.assertIn(f"{float(r[col]):g}".rstrip("0").rstrip(".") if "." in r[col] else r[col], note, (r["company_slug"], col))
            for fy, eps in bpd.parse_projected_eps(r["projected_eps_by_fy"]).items():
                self.assertIn(f"{eps:g}" if eps != int(eps) else f"{eps:.2f}", note.replace("0.00", "0.00"), (r["company_slug"], fy))


class CohortRows(unittest.TestCase):
    def test_one_row_per_company_with_an_offering_record(self):
        with (bpd.DATA / "ipo_promises.csv").open(newline="", encoding="utf-8") as handle:
            companies = {r["company_slug"] for r in csv.DictReader(handle)}
        rows = bpd.build_rows()
        self.assertEqual({r["slug"] for r in rows}, companies)
        self.assertEqual(len(rows), len(companies))
        table_rows = [line for line in bpd.render(rows).splitlines() if line.startswith("| ") and not line.startswith("| Company") and "---" not in line]
        self.assertEqual(len(table_rows), len(rows))

    def test_upper_tamakoshi_pair(self):
        row = rows_by_slug()["upper-tamakoshi-hydropower-limited"]
        self.assertEqual(row["promised_cod"], "mid-January 2019")
        self.assertEqual(row["actual_cod"], "2021-08-20")
        self.assertEqual(row["slip"], "2.6")
        self.assertEqual(row["cost"], "35,294 → 65,860 → 90,139 (+155%)")
        self.assertTrue(row["delivered"].startswith("104.69%"))
        self.assertIn("D (ICRA issuer, 2026-05-27)", row["rating"])

    def test_api_power_eps_pair_only_where_both_exist(self):
        row = rows_by_slug()["api-power-company-limited"]
        self.assertEqual(row["eps"], "16.62 vs 5.25 (FY 2081/82)")
        self.assertTrue(row["rights"].startswith("4;"))

    def test_empty_cells_stay_empty(self):
        rows = rows_by_slug()
        # Arun Valley states a PPA COD but its plant is not mapped, so no actual COD and no slip.
        arun = rows["arun-valley-hydropower-development-co-limited"]
        self.assertEqual((arun["actual_cod"], arun["slip"], arun["cost"]), ("", "", ""))
        # Its EPS cell is filled only from projected and reported EPS for the same fiscal year.
        self.assertIn("(FY 2081/82)", arun["eps"])
        # Himalayan Power Partner's promise says "Not stated": no promised COD, so no offering-era slip.
        hppl = rows["himalayan-power-partner-limited"]
        self.assertEqual((hppl["promised_cod"], hppl["slip"]), ("", ""))
        # Middle Bhotekoshi has projected EPS but no reported EPS: the EPS cell stays empty.
        self.assertEqual(rows["madhya-bhotekoshi-jalavidhyut-company"]["eps"], "")
        # Sanjen has completed COD but no sourced completed cost.
        self.assertEqual(rows["sanjen-jalavidhyut-company-limited"]["cost"], "")

    def test_slip_requires_both_dates(self):
        for row in bpd.build_rows():
            if row["slip"]:
                self.assertTrue(row["promised_cod"] and row["actual_cod"], row["slug"])

    def test_icra_projections_cap_the_tier(self):
        rows = rows_by_slug()
        self.assertEqual(rows["sanjen-jalavidhyut-company-limited"]["tier"], "rating-rationale")
        self.assertEqual(rows["madhya-bhotekoshi-jalavidhyut-company"]["tier"], "regulator")
        self.assertEqual(rows["chilime-hydropower-company-limited"]["tier"], "secondary")


class PageIntegrity(unittest.TestCase):
    def test_page_block_is_current(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_promised_vs_delivered.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_frontmatter(self):
        text = bpd.PAGE.read_text(encoding="utf-8")
        self.assertIn("page_quality: analysis", text)
        self.assertIn("maturity: working-page", text)
        self.assertIn("review_due:", text)

    def test_prose_figures_match_data(self):
        # Headline numbers typed into the prose must still be present in their source CSV (page form, CSV form).
        text = bpd.PAGE.read_text(encoding="utf-8")
        ipo = (bpd.DATA / "ipo_promises.csv").read_text(encoding="utf-8")
        ratings = (bpd.DATA / "hydro_credit_ratings.csv").read_text(encoding="utf-8")
        perf = (bpd.DATA / "nepse_hydro_performance.csv").read_text(encoding="utf-8")
        checks = [
            ("65,860", "65,860", ipo), ("35,294", "35,294", ipo), ("90,139", "90,139", ratings), ("16.62", "16.62", ipo),
            ("5.25", "5.25", perf), ("14.09", "14.09", ipo), ("17.57", "17.57", ipo), ("5.00", "5.00", ipo),
            ("427.65", "427.65", perf), ("286.01", "286.01", perf), ("2,388.02", "2388.02", perf), ("75.97", "75.97", perf),
            ("8,912", "8,912", ipo), ("8,034", "8,034", ipo), ("16,785", "16,785", ipo), ("16,331", "16,331", ipo),
            ("1,868.0", "1867.9626", ipo), ("16,404.348", "16,404.348", ipo), ("413.75", "413.75", perf),
            ("1,266.67", "1266.67", perf), ("1,445.89", "1445.89", perf), ("17,820.07", "17820.07", perf), ("1,326.46", "1,326.46", perf),
            ("984.23", "984.23", perf), ("956.17", "956.17", perf), ("720.06", "720.06", perf), ("358.30", "358.30", perf),
            ("676.52", "676.52", perf), ("81.98", "81.98", perf), ("278.94", "278.94", perf), ("4,108.66", "4108.66", perf),
            ("2,523.32", "2523.32", perf), ("72,396.81", "72396.81", perf), ("15,869.60", "15869.60", perf), ("51.67", "51.67", perf),
            ("3.71", "3.71", perf), ("11.65", "11.65", perf), ("4.54", "4.54", ipo), ("6.20", "6.20", ipo),
        ]
        for shown, in_csv, source in checks:
            self.assertIn(shown, text, shown)
            self.assertIn(in_csv, source, in_csv)

    def test_no_investment_language(self):
        text = bpd.PAGE.read_text(encoding="utf-8").lower()
        for banned in ("buy ", "undervalued", "price target", "target price", "recommend"):
            self.assertFalse(banned in text, banned)


if __name__ == "__main__":
    unittest.main()
