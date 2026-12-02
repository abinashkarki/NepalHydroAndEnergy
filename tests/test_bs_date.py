import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bs_date  # noqa: E402


class BsDateTests(unittest.TestCase):
    def test_anchors(self):
        for ymd, ad in [
            ((2083, 1, 1), date(2026, 4, 14)),
            ((2082, 1, 1), date(2025, 4, 14)),
            ((2081, 1, 1), date(2024, 4, 13)),
            ((2080, 1, 1), date(2023, 4, 14)),
            ((2082, 4, 1), date(2025, 7, 17)),
            ((2077, 1, 1), date(2020, 4, 13)),
        ]:
            self.assertEqual(bs_date.bs_to_ad(*ymd), ad)
            self.assertEqual(bs_date.ad_to_bs(ad), ymd)

    def test_round_trip_every_day(self):
        cur = bs_date.bs_to_ad(2040, 1, 1)
        end = bs_date.bs_to_ad(2100, 12, bs_date._table()[2100][0][11])
        while cur <= end:
            y, m, d = bs_date.ad_to_bs(cur)
            self.assertEqual(bs_date.bs_to_ad(y, m, d), cur)
            cur += timedelta(days=1)

    def test_year_starts_continuous(self):
        t = bs_date._table()
        for y in range(2040, 2100):
            self.assertEqual(t[y][1] + timedelta(days=sum(t[y][0])), t[y + 1][1])

    def test_parse(self):
        self.assertEqual(bs_date.parse_bs("2071-10-14"), (2071, 10, 14))
        self.assertEqual(bs_date.parse_bs("2071/10/14"), (2071, 10, 14))
        self.assertEqual(bs_date.bs_str_to_ad("2082/04/01"), date(2025, 7, 17))
        for bad in ["", "2071-13-01", "2071-01-32", "20711014", "2071-02-32", None]:
            with self.assertRaises(ValueError):
                bs_date.parse_bs(bad)

    def test_fiscal_year(self):
        self.assertEqual(bs_date.bs_fiscal_year(2082), (date(2025, 7, 17), date(2026, 7, 16)))
        self.assertEqual(bs_date.bs_fiscal_year_of(2083, 3, 31), 2082)
        self.assertEqual(bs_date.bs_fiscal_year_of(2082, 4, 1), 2082)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            bs_date.bs_to_ad(2101, 1, 1)
        with self.assertRaises(ValueError):
            bs_date.ad_to_bs(date(1900, 1, 1))


if __name__ == "__main__":
    unittest.main()
