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

## Storage and pipeline decision datasets

- `storage_comparison.csv` has one row per storage plant in `project_specs.csv` (17). Columns ending `_computed` are derived in this repo from the sourced inputs in the same row; `cost_basis` states the price basis, which differs across rows. `downstream_plants_regulated` is blank unless a source names a tracked Nepali downstream plant. It is rendered by `scripts/build_storage_comparison.py` into the storage-shortlist synthesis page.
- `project_milestones.csv` is a milestone ladder for pipeline hydro and storage plants. `milestone` is one of survey_licence, generation_licence_application, generation_licence, licence_expiry, pda, financial_close_deadline, financial_close, loan_closing, construction_start, cod_target, cod_actual. `date_bs` is the BS date as published. `date_ad` is filled only where the source gives an AD date, year or fiscal year (forms YYYY, YYYY-MM, YYYY-MM-DD, or YYYY/YY for a fiscal year); BS-only DoED dates are not converted because the repo has no reviewed calendar table (logged in `electricity_system_data_gaps.csv`). `slip_years_derived` is computed against the earliest sourced original target at year resolution and appears only where both targets are sourced.
- `project_cost_revisions.csv` holds dated cost estimates (`amount` in `amount_unit`, usually millions, of `currency`). `date_basis` says whether `estimate_date` is stated by the source, is the document date, or is not stated (blank). Scope differences such as interest during construction or transmission are in `scope_note`; rows are not comparable across scopes without checking it.
