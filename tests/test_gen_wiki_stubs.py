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


STRAY_PAGE = f"""---
title: Demo
generator: specs-refresh
updated: 2026-01-01
---

# Demo

{g.SPEC_START}

## Summary

Hand-written summary that must survive.

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 10 MW |

{g.SPEC_END}
"""


class StraySectionTests(unittest.TestCase):
    def test_hoist_moves_prose_out_of_the_block(self) -> None:
        out = g.hoist_stray_sections(STRAY_PAGE)
        start = out.index(g.SPEC_START)
        self.assertLess(out.index("Hand-written summary"), start)
        block = out[start:out.index(g.SPEC_END)]
        self.assertNotIn("## Summary", block)
        self.assertIn("## Specifications", block)

    def test_refresh_keeps_prose_and_does_not_emit_summary(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "demo.md"
            path.write_text(STRAY_PAGE, encoding="utf-8")
            entry = {"name": "Demo", "props": {"capacity_mw": 12}, "layers": set()}
            self.assertTrue(g.refresh_spec_block(path, entry, {}))
            out = path.read_text(encoding="utf-8")
            self.assertIn("Hand-written summary that must survive.", out)
            block = out[out.index(g.SPEC_START):out.index(g.SPEC_END)]
            self.assertEqual([l for l in block.splitlines() if l.startswith("## ")], ["## Specifications"])
            self.assertIn("| Capacity | 12 MW |", block)

    def test_rendered_block_never_contains_summary(self) -> None:
        block = g.render_spec_block({"name": "Demo", "props": {"capacity_mw": 5}, "layers": set()}, {})
        self.assertNotIn("## Summary", block)

    def test_validator_flags_stray_headings(self) -> None:
        import validate_repo as v
        self.assertEqual(v.stray_specs_block_headings(STRAY_PAGE), ["Summary"])
        self.assertEqual(v.stray_specs_block_headings(g.hoist_stray_sections(STRAY_PAGE)), [])


if __name__ == "__main__":
    unittest.main()
