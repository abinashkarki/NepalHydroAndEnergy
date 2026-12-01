"""Tests for gen_wiki_stubs: status labels, capacity rows, generated spec blocks."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import gen_wiki_stubs as g  # noqa: E402


class StatusTests(unittest.TestCase):
    def test_out_of_service_label_and_normalisation(self) -> None:
        self.assertEqual(g.status_human("out-of-service"), "Out of service")
        self.assertEqual(g.status_normalized("Out of service"), "out-of-service")
        self.assertEqual(g.status_normalized("destroyed"), "out-of-service")


class CapacityRowTests(unittest.TestCase):
    def test_curated_value_first_legacy_second(self) -> None:
        rows = g.capacity_rows({"capacity_mw": 54, "current_official_capacity_mw": 73}, {"capacity_mw": "73"})
        self.assertEqual(rows[0], ("Capacity", "73 MW"))
        self.assertEqual(rows[1][0], g.CAPACITY_LEGACY_LABEL)
        self.assertIn("54 MW", rows[1][1])
        self.assertIn("current DoED record 73 MW", rows[1][1])

    def test_below_materiality_still_shows_curated_and_legacy(self) -> None:
        rows = g.capacity_rows({"capacity_mw": 49.6}, {"capacity_mw": "54"})
        self.assertEqual(rows[0], ("Capacity", "54 MW"))
        self.assertIn("49.6 MW", rows[1][1])
        self.assertNotIn("DoED record", rows[1][1])

    def test_no_second_row_when_equal_or_no_curated_value(self) -> None:
        self.assertEqual(g.capacity_rows({"capacity_mw": 22}, {"capacity_mw": "22"}), [("Capacity", "22 MW")])
        self.assertEqual(g.capacity_rows({"capacity_mw": 22}, {}), [("Capacity", "22 MW")])

    def test_spec_block_uses_capacity_rows(self) -> None:
        entry = {"name": "Demo Hydro", "props": {"capacity_mw": 54}, "layers": set()}
        block = g.render_spec_block(entry, {"demo-hydro": {"capacity_mw": "73", "status": "out-of-service"}})
        self.assertIn("| Capacity | 73 MW |", block)
        self.assertIn("| Legacy map capacity |", block)
        self.assertIn("| Status | Out of service |", block)


if __name__ == "__main__":
    unittest.main()
