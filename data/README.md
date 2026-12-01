# Structured monitoring data

The stable technical specification registry remains `project_specs.csv`. Stage 1 adds three complementary datasets rather than overloading that table:

- `project_events.csv` records dated, source-backed changes and disclosures.
- `project_blockers.csv` records the active constraint, responsible institution, and milestone it prevents.
- `corridor_specs.csv` records transmission status by physical segment and country.

Listed-company layer (Phase 3, companion page `data-listed-hydro-companies`):

- `listed_hydro_companies.csv` lists every company in NEPSE's Hydro Power sector, with ticker, paid-up capital, mapped plant slugs and a source tier.
- `ipo_promises.csv` records offering size, price and prospectus- or rating-stated projections for the pilot companies.
- `nepse_hydro_performance.csv` carries delivered energy and financial results, with a `confidence_tier` on each row.
- `hydro_credit_ratings.csv` records ICRA Nepal and CARE Ratings Nepal actions with short verbatim observations.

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

## Storage and pipeline decision datasets

- `storage_comparison.csv` has one row per storage plant in `project_specs.csv` (17). Columns ending `_computed` are derived in this repo from the sourced inputs in the same row; `cost_basis` states the price basis, which differs across rows. `downstream_plants_regulated` is blank unless a source names a tracked Nepali downstream plant. It is rendered by `scripts/build_storage_comparison.py` into the storage-shortlist synthesis page.
- `project_milestones.csv` is a milestone ladder for pipeline hydro and storage plants. `milestone` is one of survey_licence, generation_licence_application, generation_licence, licence_expiry, pda, financial_close_deadline, financial_close, loan_closing, construction_start, cod_target, cod_actual. `date_bs` is the BS date as published. `date_ad` is filled only where the source gives an AD date, year or fiscal year (forms YYYY, YYYY-MM, YYYY-MM-DD, or YYYY/YY for a fiscal year); BS-only DoED dates are not converted because the repo has no reviewed calendar table (logged in `electricity_system_data_gaps.csv`). `slip_years_derived` is computed against the earliest sourced original target at year resolution and appears only where both targets are sourced.
- `project_cost_revisions.csv` holds dated cost estimates (`amount` in `amount_unit`, usually millions, of `currency`). `date_basis` says whether `estimate_date` is stated by the source, is the document date, or is not stated (blank). Scope differences such as interest during construction or transmission are in `scope_note`; rows are not comparable across scopes without checking it.
