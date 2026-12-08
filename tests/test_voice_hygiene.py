import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_repo  # noqa: E402


class VoiceHygieneTests(unittest.TestCase):
    def test_clean_subject_first_page_has_no_issues(self):
        text = """---
title: Upper Bhotekoshi
type: entity
---

# Upper Bhotekoshi

## Summary

**Upper Bhotekoshi is a 45 MW run-of-river hydropower plant on the Bhote Koshi in Sindhupalchok.** It entered commercial operation in January 2001.

## Significance

One of Nepal's earliest private IPPs.

<!-- generated:status:start -->
<details class="wiki-provenance">
<summary>Verification &amp; Registry Record — Operating · Hydro · operating</summary>

- **Project record:** DoED operating-plants register (record 5); Sprint 2 ignored inside generated markers.

</details>
<!-- generated:status:end -->
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("upper-bhotekoshi.md", text, "entities"), [])

    def test_flags_duplicate_lead_and_fourth_wall_and_leaks(self):
        text = """---
title: Demo Plant
type: entity
---

# Demo Plant

## Summary

Demo Plant is a 45 MW operating plant used in the wiki as a marker.

Demo Plant is a 45 MW operating plant on the river.

## Map Interpretation

Sources on disk omit this; see data/project_specs.csv.
"""
        issues = validate_repo.voice_hygiene_issues("demo.md", text, "entities")
        rules = {r for r, _ in issues}
        self.assertIn("duplicate-lead", rules)
        self.assertIn("fourth-wall-lead", rules)
        self.assertIn("internal-leak", rules)
        self.assertIn("legacy-meta-heading", rules)

    def test_meta_page_skips_fourth_wall_lead(self):
        text = """---
title: Wiki Page Maturity
type: concept
page_role: meta
---

# Wiki Page Maturity

## Summary

The wiki uses three public maturity labels.
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("wiki-page-maturity.md", text, "concepts"), [])

    def test_data_page_allows_csv_path(self):
        text = """---
title: Specs Data
type: data
---

# Specs Data

## Summary

Structured specifications across 137 projects.

## Linked Data

Backed by data/project_specs.csv.
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("data-specs.md", text, "data"), [])


    def test_reports_every_match_with_line_numbers(self):
        text = """---
title: Demo
type: entity
---

# Demo

## Summary

Demo is a 10 MW plant on the river.

## Limitations & Controversies

Cost per MW is NPR 150 million (our arithmetic). Tariff per unit is NPR 6 (our arithmetic).
"""
        leaks = [d for r, d in validate_repo.voice_hygiene_issues("demo.md", text, "entities") if r == "internal-leak"]
        self.assertEqual(len(leaks), 2)
        self.assertTrue(all(d.startswith("L14:") for d in leaks))

    def test_flags_body_level_fourth_wall(self):
        text = """---
title: Demo
type: entity
---

# Demo

## Summary

Demo is a 10 MW plant on the river.

## Limitations & Controversies

The wiki holds no generation figure for the plant.
"""
        rules = [r for r, _ in validate_repo.voice_hygiene_issues("demo.md", text, "entities")]
        self.assertEqual(rules, ["fourth-wall-body"])

    def test_body_rule_ignores_generated_blocks(self):
        text = """---
title: Demo
type: entity
---

# Demo

## Summary

Demo is a 10 MW plant on the river.

<!-- generated:status:start -->
The wiki has a registry record. See data/project_specs.csv.
<!-- generated:status:end -->
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("demo.md", text, "entities"), [])

    def test_voice_lint_skip_suppresses_rule(self):
        text = """---
title: Demo
type: entity
voice_lint_skip: [fourth-wall-body]
---

# Demo

## Summary

Demo is a 10 MW plant on the river.

## Limitations & Controversies

The wiki holds no generation figure for the plant.
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("demo.md", text, "entities"), [])

    def test_source_page_allows_csv_path(self):
        text = """---
title: DoED Registry
type: source
---

# DoED Registry

## Summary

Extracted to data/processed/tables/doed_hydropower_registry.csv.
"""
        self.assertEqual(validate_repo.voice_hygiene_issues("doed-hydropower-registry.md", text, "sources"), [])


    def test_flags_dependency_zone_and_retained_slug_leads(self):
        dep = "---\ntitle: X\ntype: concept\n---\n\n# X\n\n## Summary\n\nThis dependency zone marks the plain.\n"
        self.assertEqual([r for r, _ in validate_repo.voice_hygiene_issues("x.md", dep, "concepts")], ["fourth-wall-lead"])
        ret = "---\ntitle: Y\ntype: entity\n---\n\n# Y\n\n## Summary\n\nThis slug is retained for legacy reasons.\n"
        self.assertEqual([r for r, _ in validate_repo.voice_hygiene_issues("y.md", ret, "entities")], ["fourth-wall-lead"])

    def test_validate_voice_hygiene_fails_on_findings(self):
        import tempfile, io, contextlib
        with tempfile.TemporaryDirectory() as tmp:
            pages = Path(tmp)
            (pages / "entities").mkdir()
            (pages / "entities" / "demo.md").write_text(
                "---\ntitle: Demo\ntype: entity\n---\n\n# Demo\n\n## Summary\n\nDemo is a plant.\n\n"
                "## Limitations & Controversies\n\nThe wiki holds no generation figure.\n",
                encoding="utf-8",
            )
            original = validate_repo.WIKI_PAGES
            validate_repo.WIKI_PAGES = pages
            try:
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit):
                        validate_repo.validate_voice_hygiene()
                (pages / "entities" / "demo.md").write_text(
                    "---\ntitle: Demo\ntype: entity\n---\n\n# Demo\n\n## Summary\n\nDemo is a plant.\n",
                    encoding="utf-8",
                )
                self.assertEqual(validate_repo.validate_voice_hygiene(), {})
            finally:
                validate_repo.WIKI_PAGES = original


if __name__ == "__main__":
    unittest.main()
