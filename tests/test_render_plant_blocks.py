"""Golden-file, idempotency and prose-preservation tests for render_plant_blocks.

Goldens live in tests/fixtures/plant_blocks/. Regenerate after an intentional
change with ``UPDATE_GOLDEN=1 python3 -m unittest tests.test_render_plant_blocks``
and review the diff.
"""
from __future__ import annotations

import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import plant_classify as pc  # noqa: E402
import render_plant_blocks as rpb  # noqa: E402

GOLDEN = Path(__file__).resolve().parent / "fixtures" / "plant_blocks"
SLUG = "demo-hydro"

PAGE = """---
title: Demo Hydro
type: entity
updated: 2026-01-01
tags: [project, operating]
generator: manual
---

# Demo Hydro

Lead paragraph that must never change.

## Summary

Hand-written summary prose.

<!-- generated:specs:start -->

## Specifications

| Parameter | Value |
|---|---|
| Capacity | 10 MW |

<!-- generated:specs:end -->

## Significance

Hand-written significance prose with a [[link]].

## Related

- [[other-plant]]

<!-- generated:sources:start -->

## Sources

- [[nea-annual-report-fy2025-26]]

<!-- generated:sources:end -->
"""


def make_data() -> rpb.PlantData:
    d = rpb.PlantData()
    d.specs = {
        SLUG: {
            "slug": SLUG, "capacity_mw": "10", "status": "operating", "project_type": "RoR",
            "source_note": "NEA annual report (fixture)", "last_updated": "2026-11-01",
            "annual_design_energy_gwh": "60", "developer": "Demo Power Ltd (listed)",
            "owner_company_slug": "demo-power", "plant_class": "",
        },
        "sister-plant": {"slug": "sister-plant", "capacity_mw": "20", "status": "operating",
                         "developer": "Demo Power Ltd", "owner_company_slug": "demo-power"},
    }
    d.solar = {
        "demo-solar": {
            "slug": "demo-solar", "status": "planned", "procurement_stage": "loi-awarded",
            "capacity_mwp": "5", "capacity_mw": "4.5", "tariff_npr_kwh": "5.49", "district": "Banke",
            "province": "Lumbini", "substation": "Kohalpur", "owner": "Sun Co", "developer_type": "IPP",
            "source_slug": "doed-solar-power-plants-table", "status_as_of": "2026-01-09",
            "source_note": "fixture note", "confidence": "low-medium", "verified_on": "2026-07-19",
        },
    }
    d.known_slugs = {"nea-annual-report-fy2025-26", "doed-solar-power-plants-table", "sister-plant", "other-plant", "demo-ss"}
    d.plant_slugs = {SLUG, "sister-plant", "demo-solar", "demo-power"}
    d.overlay_by_slug = {SLUG: {
        "doed_status_display": "Generation licence", "doed_source_updated_on": "2026-07-02",
        "match_status": "exact", "match_confidence": "high"}}
    d.events = {SLUG: [
        {"event_id": "e1", "event_date": "2025-03-01", "event_type": "operations", "title": "Unit 1 online",
         "status_after": "operating", "description": "First unit synchronised.", "source_url": "https://example.test/a",
         "source_title": "Example A", "confidence": "high", "verified_on": "2026-11-01"},
        {"event_id": "e2", "event_date": "2026-02-01", "event_type": "hazard", "title": "Flood | outage",
         "status_after": "stalled", "description": "", "source_url": "", "source_title": "Local note",
         "confidence": "medium", "verified_on": "2026-11-02"},
    ]}
    d.blockers = {SLUG: [
        {"blocker_id": "b2", "category": "finance", "status": "monitoring", "blocked_milestone": "Debt service",
         "description": "Watch filings.", "last_verified_date": "2026-05-01", "source_url": "https://example.test/b",
         "source_title": "Filings"},
        {"blocker_id": "b1", "category": "evacuation", "status": "active", "blocked_milestone": "Full output",
         "description": "Line trips.", "last_verified_date": "2026-06-01", "source_url": "https://example.test/c",
         "source_title": "NEA"},
    ]}
    d.perf = rpb.normalise_perf_rows(
        [  # plant_annual_generation rows
            {"project_slug": SLUG, "fiscal_year_ad": "2024/25", "actual_generation_gwh": "50.0",
             "contracted_or_design_gwh": "", "installed_capacity_mw": "10", "implied_plf_pct": "",
             "source_slug": "nea-annual-report-fy2025-26", "source_locator": "PDF p.1", "verified_on": "2026-11-24"},
            {"project_slug": SLUG, "fiscal_year_ad": "2023/24", "actual_generation_gwh": "48.0",
             "contracted_or_design_gwh": "60", "installed_capacity_mw": "10", "implied_plf_pct": "54.8",
             "source_slug": "nea-annual-report-fy2025-26", "source_locator": "PDF p.1", "verified_on": "2026-11-24"},
        ],
        [  # nepse_hydro_performance rows (duplicate FY 2024/25, different value, higher confidence)
            {"project_slug": SLUG, "fiscal_year_ad": "2024/25", "fiscal_year_bs": "2081/82",
             "actual_generation_gwh": "51.5", "contracted_or_design_gwh": "60", "installed_mw": "10",
             "source_slug": "nea-annual-report-fy2025-26", "source_locator": "PDF p.2", "confidence": "high",
             "verified_on": "2026-11-25"},
        ],
    )
    d.flood = {SLUG: [{"match_name": "Demo", "status_tier": "severe", "impact_summary": "Headworks buried.",
                       "confidence": "confirmed_official", "sources": "nea-annual-report-fy2025-26;unknown-src",
                       "as_of": "2026-08-30"}]}
    d.hazard_events = {SLUG: [{"event_id": "h1", "event_date": "2024-09-27", "hazard_type": "flood",
                               "impact_summary": "Desander damaged.", "outage_days": "30",
                               "estimated_damage_npr_m": "100", "confidence": "medium",
                               "source_url": "https://example.test/h", "source_title": "Press",
                               "affected_asset_name": "Demo Hydro"}]}
    d.substations = {"demo-ss": {"slug": "demo-ss", "substation_name": "Demo SS", "highest_voltage_kv": "132",
                                 "installed_mva": "60", "status": "operating", "status_as_of": "2026-07-16",
                                 "district": "Demo", "province": "Bagmati", "corridor_slugs": "demo-line",
                                 "source_slug": "nea-annual-report-fy2025-26", "notes": ""}}
    d.corridors = {"demo-line": [{"slug": "demo-line", "corridor_name": "Demo line", "segment_name": "Demo-Hub",
                                  "voltage_kv": "132", "status": "operating", "length_km": "12"}]}
    d.companies = {"demo-power": {"company_slug": "demo-power", "company_name": "Demo Power Limited",
                                  "nepse_ticker": "DPL", "listing_date": "2020-01-01", "parent_group": "Demo Group",
                                  "plants": "sister-plant"}}
    return d


GRID_CONN = {SLUG: [
        {"project_slug": SLUG, "substation_slug": "demo-ss", "substation_name": "Demo SS", "connection_voltage_kv": "132",
         "line_name": "Demo-Hub, double circuit, 12 km", "corridor_slug": "other-plant", "basis": "stated",
         "source_slug": "nea-annual-report-fy2025-26", "source_locator": "printed p.197", "verified_on": "2026-12-02"},
        {"project_slug": SLUG, "substation_slug": "", "substation_name": "Unlisted SS", "connection_voltage_kv": "",
         "line_name": "", "corridor_slug": "", "basis": "ppa-connection-point",
         "source_slug": "", "source_locator": "", "verified_on": "2026-12-01"},
]}


RENDER = {"owner": rpb.render_owner, "timeline": rpb.render_timeline, "blockers": rpb.render_blockers,
          "performance": rpb.render_performance, "hazards": rpb.render_hazards}


def ctx_for(data: rpb.PlantData, slug: str = SLUG, text: str = PAGE, **specs_extra: str) -> rpb.Context:
    if specs_extra:
        data.specs[slug] = {**data.specs[slug], **specs_extra}
    return rpb.make_context(slug, text, data)


def check_golden(tc: unittest.TestCase, name: str, actual: str) -> None:
    path = GOLDEN / f"{name}.md"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual + "\n", encoding="utf-8")
    tc.assertTrue(path.exists(), f"missing golden {path}; run with UPDATE_GOLDEN=1")
    tc.assertEqual(path.read_text(encoding="utf-8").rstrip("\n"), actual.rstrip("\n"), name)


class BlockGoldenTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = make_data()
        self.data_grid = make_data()

    def test_status(self) -> None:
        check_golden(self, "status", rpb.render_status(ctx_for(self.data)))

    def test_status_solar_and_unclassified(self) -> None:
        ctx = rpb.make_context("demo-solar", PAGE.replace("tags: [project, operating]", "tags: [solar]"), self.data)
        check_golden(self, "status_solar", rpb.render_status(ctx))
        empty = rpb.make_context("nobody", PAGE.replace("tags: [project, operating]", "tags: [misc]"), self.data)
        self.assertIsNone(rpb.render_status(empty))

    def test_status_out_of_service(self) -> None:
        d = self.data
        d.hazard_events["other"] = [{"event_id": "h2", "event_date": "2026-08-26",
                                     "affected_asset_name": "Corridor (see data/flood_2026_08_impact_register.csv)"}]
        out = rpb.render_status(ctx_for(d, status="out-of-service"))
        self.assertIn("Verification &amp; Registry Record — Out of service", out)
        self.assertIn("Out of service since 2026-08-26", out)
        self.assertIn("Headworks buried.", out)
        self.assertIn("Latest source dated 2026-08-30", out)

    def test_status_out_of_service_without_register_row(self) -> None:
        d = self.data
        d.flood = {}
        out = rpb.render_status(ctx_for(d, status="out-of-service"))
        self.assertIn("Verification &amp; Registry Record — Out of service", out)
        self.assertIn("reason and date not recorded", out)

    def test_out_of_service_classification(self) -> None:
        from plant_classify import derive_plant_class, derive_status, status_label
        self.assertEqual(status_label("out-of-service"), "Out of service")
        row = {"status": "out-of-service", "project_type": "RoR"}
        self.assertEqual(derive_status([], row, None), "out-of-service")
        self.assertEqual(derive_plant_class("x", ["project"], row, None), "hydro-operating")
        row["status"] = "destroyed"
        self.assertEqual(derive_status([], row, None), "out-of-service")

    def test_timeline(self) -> None:
        check_golden(self, "timeline", rpb.render_timeline(ctx_for(self.data)))

    def test_blockers(self) -> None:
        check_golden(self, "blockers", rpb.render_blockers(ctx_for(self.data)))

    def test_performance_dedup_prefers_higher_confidence(self) -> None:
        out = rpb.render_performance(ctx_for(self.data))
        check_golden(self, "performance", out)
        self.assertIn("FY 2024/25: showing", out)  # footnote names the disagreeing duplicate
        self.assertIn("51.5", out)  # high-confidence NEPSE-table row wins over the blank-confidence row

    def test_hazards(self) -> None:
        check_golden(self, "hazards", rpb.render_hazards(ctx_for(self.data)))

    def test_glof_rows_are_labelled_by_exposure_basis(self) -> None:
        self.data.glof_by_slug = {SLUG: [{"lake_id": "L1", "lake_name": "Demo Tso", "river_basin": "Koshi",
                                          "sub_basin": "Demo", "rank": "3", "confidence": "medium",
                                          "verified_on": "2026-12-01", "source_slug": "nea-annual-report-fy2025-26",
                                          "exposure_basis": "river-network-derived"}]}
        out = rpb.render_hazards(ctx_for(self.data))
        self.assertIn("downstream on the river network; derived, HydroRIVERS", out)
        self.assertNotIn("explicit join", out)
        self.assertNotIn("`", out)  # no internal file names or slugs in public wording

    def test_flood_register_prefers_project_slug(self) -> None:
        import csv
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "wiki" / "pages" / "entities").mkdir(parents=True)
            (root / "wiki" / "pages" / "entities" / "real-plant.md").write_text("x")
            with (root / "data" / "flood_2026_08_impact_register.csv").open("w", newline="") as fh:
                w = csv.DictWriter(fh, ["match_name", "project", "project_slug", "status_tier"])
                w.writeheader()
                w.writerow({"match_name": "Totally Different", "project": "x", "project_slug": "real-plant", "status_tier": "severe"})
            self.assertIn("real-plant", rpb.load_data(root).flood)

    def test_hazards_without_blockers_opens_the_section(self) -> None:
        self.data.blockers = {}
        self.assertIn("## Blockers & Risks", rpb.render_hazards(ctx_for(self.data)))

    def test_grid_explicit_join_only(self) -> None:
        self.assertIsNone(rpb.render_grid(ctx_for(self.data)))  # no grid_substation_slug -> no guess
        out = rpb.render_grid(ctx_for(self.data_grid, grid_substation_slug="demo-ss"))
        check_golden(self, "grid", out)

    def test_grid_connections_csv_rows_render_with_links(self) -> None:
        self.data.grid_conn = GRID_CONN
        out = rpb.render_grid(ctx_for(self.data))
        check_golden(self, "grid_connections", out)
        self.assertIn("[[demo-ss]]", out)
        self.assertIn("Unlisted SS", out)
        self.assertNotIn("`", out)

    def test_inferred_excluded_rows_are_not_loaded_or_rendered(self) -> None:
        import csv
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "data").mkdir()
            with (Path(tmp) / "data" / "plant_grid_connections.csv").open("w", newline="") as fh:
                w = csv.DictWriter(fh, ["project_slug", "substation_name", "basis"])
                w.writeheader()
                w.writerow({"project_slug": "a", "substation_name": "X", "basis": "stated"})
                w.writerow({"project_slug": "b", "substation_name": "Y", "basis": "inferred-excluded"})
            gc = rpb.load_data(Path(tmp)).grid_conn
        self.assertEqual(set(gc), {"a"})

    def test_plant_grid_connections_csv_is_consistent(self) -> None:
        rows = rpb.read_csv(ROOT / "data" / "plant_grid_connections.csv")
        subs = {r["slug"] for r in rpb.read_csv(ROOT / "data" / "substation_specs.csv")}
        cors = {r["slug"] for r in rpb.read_csv(ROOT / "data" / "corridor_specs.csv")}
        self.assertTrue(rows)
        for r in rows:
            self.assertIn(r["basis"], {"stated", "ppa-connection-point", "inferred-excluded"}, r)
            if r["substation_slug"]:
                self.assertIn(r["substation_slug"], subs, r)
            if r["corridor_slug"]:
                self.assertIn(r["corridor_slug"], cors, r)
            if r["basis"] != "inferred-excluded":
                self.assertTrue(r["source_slug"] and r["source_locator"], r)

    def test_owner(self) -> None:
        check_golden(self, "owner", rpb.render_owner(ctx_for(self.data)))

    def test_public_wording_has_no_internal_jargon(self) -> None:
        self.data.glof_by_slug = {}
        for name in ("owner", "timeline", "blockers", "performance", "hazards"):
            out = RENDER[name](ctx_for(self.data))
            self.assertNotIn("`", out, name)
            self.assertNotIn(".csv", out, name)
            self.assertNotIn("Grouped by", out, name)

    def test_dates_show_bs_when_known(self) -> None:
        self.assertEqual(rpb.fmt_date("2026-07-16"), "2026-07-16 (BS 2083-03-32)")
        self.assertEqual(rpb.fmt_date("2025"), "2025")
        self.assertEqual(rpb.fmt_date(""), "")
        self.assertIn("2025-03-01 (BS 2081-11-17)", rpb.render_timeline(ctx_for(self.data)))

    def test_owner_falls_back_to_developer_slug(self) -> None:
        self.data.specs[SLUG]["owner_company_slug"] = ""
        self.data.specs["sister-plant"]["owner_company_slug"] = ""
        self.data.companies = {}
        out = rpb.render_owner(ctx_for(self.data))
        self.assertIn("[[sister-plant]]", out)  # "Demo Power Ltd (listed)" and "Demo Power Ltd" normalise equal

    def test_owner_skips_umbrella_pages(self) -> None:
        self.data.specs["sister-plant"]["plant_class"] = "umbrella"
        out = rpb.render_owner(ctx_for(self.data)) or ""
        self.assertNotIn("[[sister-plant]]", out)

    def test_company_page_alias(self) -> None:
        self.data.plant_slugs = set(self.data.plant_slugs) | {"nea"}
        self.assertEqual(rpb.company_page_slug("nepal-electricity-authority", self.data), "nea")
        self.assertEqual(rpb.company_page_slug("no-such-company", self.data), "")

    def test_solar_specs(self) -> None:
        ctx = rpb.make_context("demo-solar", PAGE.replace("tags: [project, operating]", "tags: [solar]"), self.data)
        check_golden(self, "solar_specs", rpb.render_solar_specs(ctx))

    def test_plant_class_fallback_and_declared(self) -> None:
        self.assertEqual(pc.derive_plant_class("x", ["project", "operating"], {"status": "operating"}, None), "hydro-operating")
        self.assertEqual(pc.derive_plant_class("x", ["project", "storage"], {"status": "survey"}, None), "storage-candidate")
        self.assertEqual(pc.derive_plant_class("x", ["project", "storage", "operating"], {"status": "operating"}, None), "storage-operating")
        self.assertEqual(pc.derive_plant_class("x-cascade", ["project"], {}, None), "umbrella")
        self.assertEqual(pc.derive_plant_class("x", ["solar"], None, {"status": "planned"}), "solar")
        self.assertEqual(pc.derive_plant_class("x", ["project"], {"status": "survey", "plant_class": "umbrella"}, None), "umbrella")
        self.assertEqual(pc.derive_plant_class("x", ["project"], {}, None), "")


def strip_blocks(text: str) -> str:
    for name in rpb.ALL_BLOCK_NAMES + ["sources"]:
        text = rpb.block_re(name).sub("", text)
    return re.sub(r"\s+", " ", text).strip()


class PageSurgeryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = make_data()

    def test_idempotent(self) -> None:
        once, _ = rpb.process_page(PAGE, SLUG, self.data)
        twice, actions = rpb.process_page(once, SLUG, self.data)
        self.assertEqual(once, twice)
        self.assertNotIn("added", actions.values())

    def test_prose_outside_markers_preserved(self) -> None:
        new, actions = rpb.process_page(PAGE, SLUG, self.data)
        self.assertEqual(strip_blocks(new), strip_blocks(PAGE))
        for line in ("Lead paragraph that must never change.", "Hand-written summary prose.",
                     "Hand-written significance prose with a [[link]].", "- [[other-plant]]"):
            self.assertIn(line, new)
        self.assertEqual(actions["status"], "added")

    def test_canonical_placement(self) -> None:
        new, _ = rpb.process_page(PAGE, SLUG, self.data)
        order = [m.group(1) for m in rpb.MARKER_ANY_RE.finditer(new)]
        self.assertEqual(order, ["specs", "owner", "performance", "timeline", "blockers", "hazards", "sources", "status"])
        heads = re.findall(r"^## (.+)$", new, re.MULTILINE)
        self.assertEqual(heads, ["Summary", "Specifications", "Performance / Timeline",
                                 "Blockers & Risks", "Significance", "Related", "Sources"])

    def test_sources_block_moves_to_end(self) -> None:
        moved = PAGE.replace("## Related\n\n- [[other-plant]]\n\n", "") + "\n## Related\n\n- [[other-plant]]\n"
        new, actions = rpb.process_page(moved, SLUG, self.data)
        self.assertEqual(actions.get("sources"), "moved")
        self.assertTrue(new.rstrip().endswith(rpb.marker_end("status")))
        self.assertLess(new.index(rpb.marker_end("sources")), new.index(rpb.marker_start("status")))
        self.assertGreater(new.index(rpb.marker_start("sources")), new.index("## Related"))

    def test_block_with_no_data_is_not_inserted_and_stale_block_removed(self) -> None:
        new, _ = rpb.process_page(PAGE, SLUG, self.data)
        self.assertNotIn(rpb.marker_start("grid"), new)
        self.data.blockers = {}
        again, actions = rpb.process_page(new, SLUG, self.data)
        self.assertEqual(actions["blockers"], "removed")
        self.assertNotIn(rpb.marker_start("blockers"), again)
        self.assertIn("## Blockers & Risks", again)  # hazards now opens the section itself
        self.assertEqual(strip_blocks(again), strip_blocks(PAGE))

    def test_hand_heading_demotes_generated_heading(self) -> None:
        page = PAGE.replace("## Significance", "## Blockers & Risks\n\nHand blockers.\n\n## Significance")
        new, _ = rpb.process_page(page, SLUG, self.data)
        self.assertEqual(len(re.findall(r"^## Blockers & Risks$", new, re.MULTILINE)), 1)
        # No table in the hand section: the generated block nests inside it as an H3.
        self.assertIn("### Tracked Blockers", new)
        self.assertLess(new.index("Hand blockers."), new.index(rpb.marker_start("blockers")))
        self.assertLess(new.index(rpb.marker_start("hazards")), new.index("## Significance"))
        self.assertGreater(new.index(rpb.marker_start("hazards")), new.index(rpb.marker_end("blockers")))
        again, _ = rpb.process_page(new, SLUG, self.data)
        self.assertEqual(new, again)

    def test_hand_section_with_table_skips_generated_block(self) -> None:
        page = PAGE.replace("## Significance", "## Blockers & Risks\n\n| A | B |\n|---|---|\n| x | y |\n\n"
                            "## Recent Updates\n\n| Date | Update |\n|---|---|\n| 2026 | z |\n\n## Significance")
        new, actions = rpb.process_page(page, SLUG, self.data)
        self.assertNotIn(rpb.marker_start("blockers"), new)
        self.assertNotIn(rpb.marker_start("timeline"), new)
        self.assertIn(rpb.marker_start("performance"), new)
        # Hazards still land at the end of the hand Blockers & Risks section.
        self.assertIn("### Hazard exposure", new)
        self.assertLess(new.index("| x | y |"), new.index(rpb.marker_start("hazards")))
        self.assertLess(new.index(rpb.marker_start("hazards")), new.index("## Recent Updates"))
        self.assertEqual(strip_blocks(new), strip_blocks(page))
        # A stale generated block is removed once the hand table exists.
        stale, _ = rpb.process_page(PAGE, SLUG, self.data)
        stale = stale.replace("## Significance", "## Recent Updates\n\n| Date | Update |\n|---|---|\n| 2026 | z |\n\n## Significance")
        gone, acts = rpb.process_page(stale, SLUG, self.data)
        self.assertEqual(acts["timeline"], "removed")
        self.assertNotIn("### Timeline", gone)

    def test_plant_blocks_skip_frontmatter(self) -> None:
        page = PAGE.replace("generator: manual", "generator: manual\nplant_blocks_skip: [status, hazards]")
        new, _ = rpb.process_page(page, SLUG, self.data)
        self.assertNotIn(rpb.marker_start("status"), new)
        self.assertNotIn(rpb.marker_start("hazards"), new)
        self.assertIn(rpb.marker_start("timeline"), new)

    def test_shared_hand_section_without_table_orders_blocks(self) -> None:
        page = PAGE.replace("## Significance", "## Performance / Timeline\n\nHand prose only.\n\n## Significance")
        new, _ = rpb.process_page(page, SLUG, self.data)
        self.assertEqual(len(re.findall(r"^## Performance / Timeline$", new, re.MULTILINE)), 1)
        self.assertIn("### Generation Record", new)
        self.assertIn("### Key Dates", new)
        self.assertLess(new.index(rpb.marker_start("performance")), new.index(rpb.marker_start("timeline")))
        self.assertGreater(new.index(rpb.marker_start("performance")), new.index("Hand prose only."))
        again, _ = rpb.process_page(new, SLUG, self.data)
        self.assertEqual(new, again)

    def test_solar_auto_stub_migration(self) -> None:
        stub = """---
title: Demo Solar
type: entity
updated: 2026-05-07
sources: [doed-solar-power-plants-table]
tags: [solar, planned]
generator: auto-stub
---

# Demo Solar

Registry-backed project.

## Specifications

| Item | Value |
|---|---|
| **Capacity** | 5 MWp |

## Related

- [[nea-solar]]
"""
        new, _ = rpb.process_page(stub, "demo-solar", self.data)
        self.assertIn(rpb.marker_start("specs"), new)
        self.assertNotIn("| **Capacity** |", new)
        self.assertIn("- [[nea-solar]]", new)
        self.assertTrue(new.rstrip().endswith(rpb.marker_end("status")))
        self.assertLess(new.index(rpb.marker_end("sources")), new.index(rpb.marker_start("status")))
        again, _ = rpb.process_page(new, "demo-solar", self.data)
        self.assertEqual(new, again)

    def test_solar_manual_keeps_hand_table(self) -> None:
        manual = """---
title: Demo Solar
type: entity
tags: [solar]
generator: manual
---

# Demo Solar

## Specifications

| Item | Value |
|---|---|
| **Inverters** | String inverters |

## Related
"""
        new, _ = rpb.process_page(manual, "demo-solar", self.data)
        self.assertIn("| **Inverters** | String inverters |", new)
        self.assertIn("### Registry Specifications", new)
        self.assertLess(new.index("Inverters"), new.index(rpb.marker_start("specs")))

    def test_updated_stamp_only_with_change(self) -> None:
        self.assertIn("updated: 2026-12-01", rpb.bump_updated(PAGE, "2026-12-01"))


if __name__ == "__main__":
    unittest.main()
