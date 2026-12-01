import csv
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_storage_comparison as bsc  # noqa: E402


class BuildStorageComparison(unittest.TestCase):
    def test_page_block_is_current(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_storage_comparison.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_one_table_row_per_csv_row(self):
        with bsc.CSV_PATH.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        table_rows = [line for line in bsc.render(rows).splitlines() if line.startswith("| [[")]
        self.assertEqual(len(table_rows), len(rows))

    def test_frontmatter(self):
        text = bsc.PAGE.read_text(encoding="utf-8")
        self.assertIn("page_quality: brief", text)
        self.assertIn("maturity: working-page", text)


if __name__ == "__main__":
    unittest.main()
