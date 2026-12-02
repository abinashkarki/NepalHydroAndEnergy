"""Bikram Sambat (BS) <-> AD date conversion, stdlib only.

Month data: data/reference/bs_month_lengths.csv (BS 2040-2100); see the sidecar
bs_month_lengths.source.md for provenance.
"""
from __future__ import annotations

import csv
import re
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parents[1] / "data" / "reference" / "bs_month_lengths.csv"
_BS_RE = re.compile(r"^\s*(\d{4})\s*[-/]\s*(\d{1,2})\s*[-/]\s*(\d{1,2})\s*$")


@lru_cache(maxsize=1)
def _table() -> dict:
    out = {}
    with open(CSV_PATH, newline="") as fh:
        for r in csv.DictReader(fh):
            out[int(r["bs_year"])] = (
                [int(r[f"m{i}"]) for i in range(1, 13)],
                date.fromisoformat(r["ad_date_of_1_baisakh"]),
            )
    return out


def year_range() -> tuple:
    t = _table()
    return min(t), max(t)


def _check_year(y: int) -> None:
    if y not in _table():
        lo, hi = year_range()
        raise ValueError(f"BS year {y} outside supported range {lo}-{hi}")


def bs_to_ad(y: int, m: int, d: int) -> date:
    _check_year(y)
    lengths, start = _table()[y]
    if not 1 <= m <= 12:
        raise ValueError(f"invalid BS month {m}")
    if not 1 <= d <= lengths[m - 1]:
        raise ValueError(f"invalid BS day {y}-{m:02d}-{d:02d} (month has {lengths[m - 1]} days)")
    return start + timedelta(days=sum(lengths[: m - 1]) + d - 1)


def ad_to_bs(dt: date) -> tuple:
    lo, hi = year_range()
    t = _table()
    if not (t[lo][1] <= dt < t[hi][1] + timedelta(days=sum(t[hi][0]))):
        raise ValueError(f"{dt} outside supported range")
    y = lo
    while y < hi and t[y + 1][1] <= dt:
        y += 1
    off = (dt - t[y][1]).days
    for m, n in enumerate(t[y][0], start=1):
        if off < n:
            return (y, m, off + 1)
        off -= n
    raise AssertionError("unreachable")


def parse_bs(s: str) -> tuple:
    """Parse 'YYYY-MM-DD' or 'YYYY/MM/DD' (BS) into (y, m, d); validates."""
    mt = _BS_RE.match(s or "")
    if not mt:
        raise ValueError(f"not a BS date string: {s!r}")
    y, m, d = map(int, mt.groups())
    bs_to_ad(y, m, d)
    return (y, m, d)


def bs_str_to_ad(s: str) -> date:
    return bs_to_ad(*parse_bs(s))


def bs_fiscal_year(fy_start: int) -> tuple:
    """Nepal FY starting in BS year fy_start (2082 for FY 2082/83), as inclusive AD
    dates: 1 Shrawan fy_start .. last day of Asar fy_start+1."""
    first = bs_to_ad(fy_start, 4, 1)
    last = bs_to_ad(fy_start + 1, 4, 1) - timedelta(days=1)
    return (first, last)


def bs_fiscal_year_of(y: int, m: int, d: int) -> int:
    """Starting BS year of the fiscal year containing the BS date."""
    return y if m >= 4 else y - 1
