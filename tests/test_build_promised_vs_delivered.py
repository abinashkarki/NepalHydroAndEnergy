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
        self.assertEqual(bpd.parse_promised_cod('mid-January 2019')[0], "mid-January 2019")
        self.assertEqual(bpd.parse_promised_cod("mid-February 2020 (construction completion target; PPA RCOD mid-January 2019)")[1], date(2020, 2, 15))
        self.assertEqual(bpd.parse_promised_cod("November 2015 (expected COD, ICRA)")[0], "November 2015")

    def test_unstated_cod_is_empty(self):
        self.assertEqual(bpd.parse_promised_cod("Not stated (tunnel < 25% excavated by March 2017)"), ("", None))
        self.assertEqual(bpd.parse_promised_cod(""), ("", None))

    def test_projected_cost(self):
        note = "ICRA Grade 4: expected COD; project cost NPR 65,860 m incl. IDC vs initial NPR 35,294 m; tariff NPR 3.63"
        self.assertEqual(bpd.parse_projected_cost(note), (35294.0, 65860.0))
        self.assertEqual(bpd.parse_projected_cost("no figures here"), (None, None))

    def test_projected_eps(self):
        note = "Projected EPS (NPR): FY2079/80 0.94, 2080/81 15.83, 2081/82 16.62; projected net worth/share 101.07 / 116.59 / 133.21"
        self.assertEqual(bpd.parse_projected_eps(note), {"2079/80": 0.94, "2080/81": 15.83, "2081/82": 16.62})
        self.assertEqual(bpd.parse_projected_eps("project cost only"), {})

    def test_actual_cost(self):
        self.assertEqual(bpd.parse_actual_cost("was originally budgeted at ~NPR 35,294 million but was completed at ~NPR 90,139 million (~NPR 198 million/MW)"), 90139.0)
        self.assertIsNone(bpd.parse_actual_cost("limited cooperation"))

    def test_weakest_tier(self):
        self.assertEqual(bpd.weakest(["audited", "regulator"]), "regulator")
        self.assertEqual(bpd.weakest(["regulator", "secondary", "audited"]), "secondary")
        self.assertEqual(bpd.weakest([]), "")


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
