# Structured monitoring data

The stable technical specification registry remains `project_specs.csv`. Stage 1 adds three complementary datasets rather than overloading that table:

- `project_events.csv` records dated, source-backed changes and disclosures.
- `project_blockers.csv` records the active constraint, responsible institution, and milestone it prevents.
- `corridor_specs.csv` records transmission status by physical segment and country.

The column and controlled-vocabulary contract is `wiki/monitoring-schema.json`. Every monitoring row must identify a canonical wiki slug, a direct evidence URL, a confidence level, and the date on which the evidence was checked. Announcements, financing proposals, approvals, effectiveness, disbursement, construction and operation are separate events; one must not be used as a proxy for another.

`curtailment-dispatch-schema.json` is a separate acquisition contract for
the operational records requested from NEA. It is a schema for records
that may be received; it does not imply that the requested records are
publicly available or complete.

## Reference data: Bikram Sambat calendar

`reference/bs_month_lengths.csv` holds days per BS month (`m1`..`m12` = Baisakh..Chait) and the AD date of 1 Baisakh for BS 2040-2100. Provenance, licence and caveats are in `reference/bs_month_lengths.source.md`. `scripts/bs_date.py` (stdlib only) uses it:

```python
from bs_date import bs_to_ad, ad_to_bs, parse_bs, bs_str_to_ad, bs_fiscal_year
bs_str_to_ad("2071/10/14")   # BS 'YYYY-MM-DD' or 'YYYY/MM/DD' -> datetime.date
bs_fiscal_year(2082)         # FY 2082/83 -> (2025-07-17, 2026-07-16), 1 Shrawan to end of Asar
```

Dates outside BS 2040-2100 raise `ValueError`. Reference data is not part of the dataset catalog (which covers `data/*.csv` plus declared derived outputs). Tests: `tests/test_bs_date.py`.
