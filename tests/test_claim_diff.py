import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import claim_diff as cd  # noqa: E402


class ClaimDiffTests(unittest.TestCase):
    def test_strip_frontmatter_and_generated(self):
        text = "---\ntitle: X 2001\n---\nBody 45 MW\n<!-- generated:owner:start -->\n99 MW\n<!-- generated:owner:end -->\nTail"
        out = cd.strip_text(text)
        self.assertIn("45 MW", out)
        self.assertNotIn("99 MW", out)
        self.assertNotIn("2001", out)

    def test_normalise(self):
        self.assertEqual(cd.normalise("1,200  GWh"), "1200 gwh")

    def test_extract_numbers_dates_links(self):
        nums, links = cd.extract_tokens(
            "A 45 MW plant, 293.2 GWh, 74.4%, NPR 15.03 billion, 1,200 units, 2.5 km. "
            "COD 2001-01-24, 24 January 2001, 2057-10-11 BS, in 1996. See [[bhotekoshi-trishuli-flood-2026]].")
        for t in ["45 mw", "293.2 gwh", "74.4%", "npr 15.03 billion", "1200", "2.5 km",
                  "2001-01-24", "24 january 2001", "2057-10-11 bs", "1996"]:
            self.assertIn(t, nums)
        self.assertEqual(links, {"bhotekoshi-trishuli-flood-2026"})
        self.assertNotIn("2026", nums)

    def test_diff_added_and_found_flag(self):
        res = cd.diff_texts("Plant of 45 MW.", "Plant of 45 MW and 60 km, 12 GWh. [[x]]", "12.0\n")
        toks = {a["token"]: a["found_in_data"] for a in res["added"]}
        self.assertEqual(toks, {"60 km": False, "12 gwh": True})
        self.assertEqual(res["added_links"], ["x"])
        self.assertTrue(res["flags"])

    def test_clean_diff(self):
        res = cd.diff_texts("It has 45 MW.", "It runs at 45 MW.")
        self.assertFalse(res["flags"])
        self.assertEqual(res["added"], [])

    def test_hedge_removal(self):
        res = cd.diff_texts("NEA does not publish it. Estimated 5.", "NEA reports it. Estimated 5.")
        self.assertEqual([h["phrase"] for h in res["hedges_removed"]], ["does not publish"])
        self.assertTrue(res["flags"])

    def test_hedge_kept_or_added_is_fine(self):
        res = cd.diff_texts("Plain.", "Plain, reportedly.")
        self.assertEqual(res["hedges_removed"], [])


if __name__ == "__main__":
    unittest.main()
