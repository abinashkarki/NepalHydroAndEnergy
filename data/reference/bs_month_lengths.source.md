# bs_month_lengths.csv: provenance

Days per Bikram Sambat (BS) month, BS 2040-2100, plus the AD date of 1 Baisakh.

- Month lengths: `nepali_datetime/data/calendar_bs.csv` in https://github.com/amitgaru/nepali-datetime
  (the `nepali-datetime` package), master as of 2026-12-01 (repo HEAD 83bb3b2ea62359dd0a63cce68553bcebf94e1ebc;
  file read as data only, nothing installed or executed). Licence: Apache-2.0. The library's table covers
  BS 1975-2100; only 2040-2100 is copied here.
- `ad_date_of_1_baisakh` is derived, not copied: anchored at 1 Baisakh 2083 = 2026-04-14 and
  extended backwards/forwards by summing month lengths.
- Independent checks: news reports for 1 Baisakh 2083 (2026-04-14) and 2081 (2024-04-13), a Radio Nepal item
  for 2080 (2023-04-14), and year-sum consistency (366/365-day years) of 2080-2083 against the 2080, 2081, 2082
  anchors. 1 Shrawan 2082 = 2025-07-17 follows from the 2082 start plus month lengths (not separately sourced).
  Only one machine-readable table was used; no second table was diffed, so no year-level disagreements were identified.
- Caveat: official BS calendars for distant future years are projections (Nepal Panchanga Nirnayak Samiti);
  treat years past roughly 2085 as lower-confidence.
