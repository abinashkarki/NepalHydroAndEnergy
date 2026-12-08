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


if __name__ == "__main__":
    unittest.main()
