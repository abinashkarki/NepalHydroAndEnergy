import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import report_spec_completeness as rsc  # noqa: E402

EXPECTED = {
    "hydro-operating": {
        "generation": "table:gen.csv|col:nepse.csv:actual",
        "grid": "table:grid.csv:basis=stated",
        "head": "spec:gross_head_m",
    },
    "hydro-pipeline": {
        "licence": "spec:licence_expiry_bs|table:ms.csv:milestone=licence_expiry",
    },
}

TABLES = {
    "gen.csv": {"a": [{"project_slug": "a"}]},
    "nepse.csv": {"b": [{"project_slug": "b", "actual": "12.5"}], "c": [{"project_slug": "c", "actual": " "}]},
    "grid.csv": {"a": [{"project_slug": "a", "basis": "stated"}], "b": [{"project_slug": "b", "basis": "inferred-excluded"}]},
    "ms.csv": {"p": [{"project_slug": "p", "milestone": "licence_expiry"}], "q": [{"project_slug": "q", "milestone": "cod_target"}]},
}


def proj(slug, plant_class, **kw):
    return {"slug": slug, "plant_class": plant_class, "capacity_mw": "1", **kw}


class ClassCompletenessTests(unittest.TestCase):
    def test_scores_tables_alternatives_and_conditions(self):
        a = rsc.class_completeness(proj("a", "hydro-operating", gross_head_m="100"), TABLES, EXPECTED)
        self.assertEqual(a["filled"], 3)
        self.assertEqual(a["pct"], 100.0)
        b = rsc.class_completeness(proj("b", "hydro-operating"), TABLES, EXPECTED)
        self.assertEqual(b["present"], ["generation"])  # inferred grid basis does not count
        self.assertEqual(b["missing"], ["grid", "head"])
        c = rsc.class_completeness(proj("c", "hydro-operating"), TABLES, EXPECTED)
        self.assertEqual(c["filled"], 0)  # blank nepse value does not count

    def test_spec_or_milestone_alternative(self):
        self.assertEqual(rsc.class_completeness(proj("p", "hydro-pipeline"), TABLES, EXPECTED)["pct"], 100.0)
        self.assertEqual(rsc.class_completeness(proj("q", "hydro-pipeline"), TABLES, EXPECTED)["pct"], 0.0)
        r = rsc.class_completeness(proj("z", "hydro-pipeline", licence_expiry_bs="2090-01-01"), TABLES, EXPECTED)
        self.assertEqual(r["pct"], 100.0)

    def test_unscored_class_returns_none(self):
        self.assertIsNone(rsc.class_completeness(proj("u", "umbrella"), TABLES, EXPECTED))

    def test_summary_averages_weakest_and_field_rates(self):
        projects = [
            proj("a", "hydro-operating", gross_head_m="100"),
            proj("b", "hydro-operating"),
            proj("u", "umbrella"),
        ]
        s = rsc.summarize_by_class(projects, TABLES, EXPECTED, weakest_n=1)
        op = s["hydro-operating"]
        self.assertEqual(op["pages"], 2)
        self.assertEqual(op["average_pct"], round((100 + 33.3) / 2, 1))
        self.assertEqual([r["slug"] for r in op["weakest"]], ["b"])
        rates = {f["field"]: f["pct"] for f in op["field_rates"]}
        self.assertEqual(rates, {"generation": 100.0, "grid": 50.0, "head": 50.0})
        self.assertEqual(op["field_rates"][0]["pct"], 50.0)  # weakest first
        self.assertEqual(s["hydro-pipeline"]["pages"], 0)
        self.assertEqual(s["hydro-pipeline"]["average_pct"], 0.0)

    def test_default_expected_fields_exclude_umbrella(self):
        self.assertNotIn("umbrella", rsc.EXPECTED_FIELDS)
        self.assertEqual(
            set(rsc.EXPECTED_FIELDS),
            {"hydro-operating", "hydro-pipeline", "storage-candidate", "storage-operating"},
        )


if __name__ == "__main__":
    unittest.main()
