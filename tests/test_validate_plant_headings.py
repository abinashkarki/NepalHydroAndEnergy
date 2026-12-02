import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_repo  # noqa: E402


class PlantHeadingTests(unittest.TestCase):
    def test_canonical_page_has_no_issues(self):
        text = "## Summary\n\nx\n\n## Specifications\n\n## Significance\n\n## Related\n\n## Sources\n"
        self.assertEqual(validate_repo.plant_heading_issues(text), [])

    def test_synonyms_are_flagged(self):
        text = "## Summary\n\n## Why It Matters\n\n## See also\n\n## Active Blockers\n"
        issues = validate_repo.plant_heading_issues(text)
        self.assertEqual(len([i for i in issues if "should be" in i]), 3)

    def test_out_of_order_is_flagged(self):
        issues = validate_repo.plant_heading_issues("## Related\n\n## Summary\n")
        self.assertEqual(len(issues), 1)
        self.assertIn("appears after", issues[0])

    def test_generated_blocks_are_ignored(self):
        text = "## Summary\n\n<!-- generated:x:start -->\n## See also\n<!-- generated:x:end -->\n"
        self.assertEqual(validate_repo.plant_heading_issues(text), [])

    def test_topical_headings_are_ignored(self):
        self.assertEqual(validate_repo.plant_heading_issues("## Summary\n\n## Sedimentation\n\n## Sources\n"), [])


if __name__ == "__main__":
    unittest.main()
