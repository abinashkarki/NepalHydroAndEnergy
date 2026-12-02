from __future__ import annotations

import json
import unittest

from scripts import gen_wiki_stubs as stubs
from scripts import hydropower_status as hs


def point(project: str, **props: object) -> dict:
    return {"type": "Feature", "properties": {"project": project, **props}}


def binding(project: str, layers_on: list[str] | None) -> dict:
    page = {
        "type": "entity",
        "category": "project",
        "features": [{"layer": "hydropower_points", "match": {"field": "project", "value": project}}],
    }
    if layers_on is not None:
        page["layers_on"] = layers_on
    return page


class StatusClassTests(unittest.TestCase):
    def test_curated_status_beats_generation_licence(self) -> None:
        props = {"status": "operating", "license_type": "Generation"}
        self.assertEqual(hs.status_class(props), "operating")
        self.assertEqual(hs.layer_for_props(props), "hydropower_operating")

    def test_doed_operating_record_beats_generation_licence(self) -> None:
        props = {"doed_delivery_status": "operating", "license_type": "Generation"}
        self.assertEqual(hs.status_class(props), "operating")

    def test_licence_only_falls_back_to_licensed(self) -> None:
        self.assertEqual(hs.status_class({"license_type": "Generation"}), "licensed")

    def test_pre_construction_curated_status_is_survey(self) -> None:
        self.assertEqual(hs.status_class({"status": "pre-construction"}), "survey")


class ReconcileLayersTests(unittest.TestCase):
    points = [point("Solu Hydropower Project", status="operating", license_type="Generation")]

    def test_swaps_wrong_status_layer_in_place(self) -> None:
        page = binding("Solu Hydropower Project", ["country_outline", "tributaries", "hydropower_construction", "top_capacity"])
        self.assertEqual(
            hs.reconcile_layers_on(page, self.points),
            ["country_outline", "tributaries", "hydropower_operating", "top_capacity"],
        )

    def test_adds_layer_when_binding_has_none(self) -> None:
        page = binding("Solu Hydropower Project", None)
        self.assertEqual(
            hs.reconcile_layers_on(page, self.points),
            ["country_outline", "tributaries", "hydropower_operating"],
        )

    def test_correct_binding_is_unchanged(self) -> None:
        layers = ["country_outline", "tributaries", "hydropower_operating"]
        self.assertEqual(hs.reconcile_layers_on(binding("Solu Hydropower Project", layers), self.points), layers)

    def test_non_project_and_unmatched_bindings_are_left_alone(self) -> None:
        overview = binding("Solu Hydropower Project", ["hydropower_survey"])
        overview["category"] = "basin"
        self.assertIsNone(hs.reconcile_layers_on(overview, self.points))
        self.assertIsNone(hs.reconcile_layers_on(binding("Missing", ["hydropower_survey"]), self.points))

    def test_committed_bindings_match_display_points(self) -> None:
        pages = json.loads(stubs.BINDINGS.read_text(encoding="utf-8"))["pages"]
        points = hs.load_display_points()
        wrong = [
            slug for slug, page in pages.items()
            if (fixed := hs.reconcile_layers_on(page, points)) is not None and fixed != page.get("layers_on")
        ]
        self.assertEqual(wrong, [])


class MergeSpecBlockTests(unittest.TestCase):
    old = "\n".join([
        stubs.SPEC_START, "",
        "## Summary", "", "**Hand-written lead.** More prose.", "",
        "## Specifications", "",
        "| Parameter | Value |", "|-----------|-------|",
        "| Status | Generation licence; delivery status unverified |",
        "| DoED register | Operating record no. 117 |",
        "| River | Seti ([[karnali-basin]]) |", "",
        "### Schedule", "",
        "| Parameter | Value |", "|-----------|-------|",
        "| Completion | 90 % |", "",
        stubs.SPEC_END,
    ])
    new = "\n".join([
        stubs.SPEC_START, "",
        "## Specifications", "",
        "| Parameter | Value |", "|-----------|-------|",
        "| Status | Operating |",
        "| River | Seti Khola ([[gandaki-basin]]) |",
        "| Province | Koshi |", "",
        "### Financial", "",
        "| Parameter | Value |", "|-----------|-------|",
        "| PPA rate (wet) | 4.8 NPR/kWh |", "",
        "### Schedule", "",
        "| Parameter | Value |", "|-----------|-------|",
        "| Completion | 100 % |", "",
        stubs.SPEC_END,
    ])

    def test_existing_block_round_trips(self) -> None:
        self.assertEqual(stubs.merge_spec_blocks(self.old, ""), self.old)

    def test_curated_main_rows_and_prose_survive(self) -> None:
        merged = stubs.merge_spec_blocks(self.old, self.new)
        self.assertIn("**Hand-written lead.** More prose.", merged)
        self.assertIn("| DoED register | Operating record no. 117 |", merged)
        self.assertIn("| River | Seti ([[karnali-basin]]) |", merged)
        self.assertIn("| Status | Generation licence; delivery status unverified |", merged)
        self.assertIn("| Province | Koshi |", merged)

    def test_status_override_and_csv_sections_win(self) -> None:
        merged = stubs.merge_spec_blocks(self.old, self.new, {"Status"})
        self.assertIn("| Status | Operating |", merged)
        self.assertIn("| Completion | 100 % |", merged)
        self.assertLess(merged.index("### Financial"), merged.index("### Schedule"))

    def test_empty_heading_and_h4_tables_round_trip(self) -> None:
        block = "\n".join([
            stubs.SPEC_START, "",
            "## Specifications", "",
            "#### Capacity & output", "",
            "| Parameter | Value |", "|-----------|-------|",
            "| Capacity | 10 MW |", "",
            "#### Record", "",
            "| Parameter | Value |", "|-----------|-------|",
            "| Status | planned |", "",
            stubs.SPEC_END,
        ])
        self.assertEqual(stubs.merge_spec_blocks(block, ""), block)

    def test_every_page_block_round_trips(self) -> None:
        import re
        pattern = re.compile(re.escape(stubs.SPEC_START) + r".*?" + re.escape(stubs.SPEC_END), re.S)
        changed = []
        for path in stubs.PAGES.rglob("*.md"):
            m = pattern.search(path.read_text(encoding="utf-8"))
            if m and stubs.merge_spec_blocks(m.group(0), "") != m.group(0):
                changed.append(path.name)
        self.assertEqual(changed, [])


if __name__ == "__main__":
    unittest.main()
