# Plant Pages Upgrade Report — v1.4 (Dec 2026)

**Branch:** `plants/integration` (not pushed, not merged) · **Plan:** [`docs/plant-pages-upgrade-plan.md`](../plant-pages-upgrade-plan.md) · **Writing rules:** [`docs/plant-page-writing-guide.md`](../plant-page-writing-guide.md) · **Dates:** 2026-12-01 to 2026-12-02

All seven phases of the plan were carried out. Phases 0, 1, 2, 4 and 6 met their targets, and Phases 3 and 5 met them partly (see [Known gaps](#known-gaps)). `make release-check` passes on the final integration commit. A production release record (`release/production.json`) is written only after deployment, so this branch doesn't change it.

## How the work was run

Each phase ran on its own branch in a separate git worktree, owning a disjoint set of files. Only one branch at a time could write `data/project_specs.csv`. Branches were merged into `plants/integration` in dependency order. Generated outputs (`wiki/explorer/shared/*`, `wiki/site/*`, the dataset catalog) were regenerated after each merge instead of being merged by hand. Any number reported by an agent was checked against its source row before it reached a page, and several briefing errors were caught that way (listed in the merge commits).

| Merge | Branch | Scope |
|---|---|---|
| (base) | `plants/phase-0-hygiene` | Mai/Sanima Mai merge, Kulekhani rows, `project_type`, `plant_class` and 8 new spec columns, canonical headings |
| (ff) | `plants/phase-1-blocks` | `render_plant_blocks.py`, solar migration, explorer plant-class chips and filter |
| `9d818ff` | `plants/bs-calendar` | `scripts/bs_date.py`, BS 2040–2100 month table |
| `4e42722` | `plants/phase-4-storage-pipeline` | Storage comparison, milestones, cost revisions, storage synthesis |
| `d6841fe` | `plants/phase-2-performance` | NEA per-plant generation FY 2017/18–2025/26, PPA terms, COD history |
| `b9e1d62` | `plants/phase-5-fleet-fill` | Triage of spec-less pages, 37 specs rows, `project_type` fill |
| `0ff15b0` | `plants/phase-3-listed` | Listed-company census, IPO promises, ratings, financials |
| `ef32909` | `plants/phase-1b-joins` | Grid connections, flood/GLOF joins, duplicate-section policy |
| `fd09ac5` | `plants/phase-3-synthesis` | *Promised vs. Delivered* synthesis |
| `9ef139c` | `plants/phase-3b-financials` | Financials for all 15 pilot companies |
| `1387fad` | `plants/phase-6b-pipeline-solar` | Pipeline and solar prose, solar table reconciliation, heading order |
| `ab0bc5f` | `plants/phase-5b-legacy-nea` | 10 legacy NEA plant pages, engineering fields |
| `d1a4dec` | `plants/pvd-refresh` | Structured IPO-promise columns, synthesis refresh |
| (merge) | `plants/completeness-by-class` | Completeness scored per `plant_class` |
| `e2f9d31` | `plants/phase-6a-operating` | 10 operating plants rewritten to `analysis` |
| `52ff21a` | `plants/phase-6c-storage` | 10 storage plants rewritten to `analysis` |
| `6a31475` | `plants/data-fixes` | `out-of-service` status, KGA design energy, capacity authority, Likhu and storage fixes |

## Scorecard

| Metric | Before (`main`) | After |
|---|---:|---:|
| Wiki pages | 474 | **502** |
| Projects in `project_specs.csv` | 87 | **137** (49 columns) |
| Entity pages at `analysis` or `flagship` | 13 | **39** |
| Plant pages carrying generated data blocks | 0 | **149 of 159** |
| `plant_annual_generation.csv` rows | 44 | **181** (21 NEA plants with 4–9 years) |
| PPA-term rows | 0 | **47** |
| COD-history rows | 0 | **52** (25 with an original target) |
| Stated grid connections | 0 | **26** (32 rows; 6 excluded as inferred) |
| Project milestones / cost revisions | 0 / 0 | **90 / 33** |
| Project events / blockers | 57 / 40 | **61 / 44** |
| NEPSE-listed hydropower companies | 2 | **112** (all with tickers) |
| Company-years of financials | 5 | **33** (15 pilot companies) |
| IPO offering records / rating rows | 0 / 0 | **29 / 14** |
| Plant-page heading check | none | **enforced** (fails the build) |
| Python unit tests | 187 | **289** |
| `assess_page_quality.py --check` | — | **0 over-declared** |

## Completeness by plant class (2026-12-02)

| Class | Pages | Average | Weakest fields |
|---|---:|---:|---|
| hydro-operating | 68 | 58.6% | stated grid connection 26.5%, generation history 32.4%, gross head 39.7% |
| hydro-pipeline | 46 | 28.1% | total cost 4.3%, COD target 6.5%, cost revisions 21.7% |
| storage-candidate | 18 | 73.8% | developer 38.9%, inundation area 50%, households displaced 55.6% |
| storage-operating | 1 | 76.9% | COD history, gross head, PPA row |

Source: `data/processed/tables/spec_completeness_by_class.csv`.

## Findings surfaced

- **Upper Tamakoshi:** cost rose from NPR 35,294 m to ~90,139 m (+155%, computed). It delivered 104.7% of design energy in FY 2082/83, yet ICRA Nepal rates it D for debt-service delays.
- **IPO promises:** 6 of 7 checkable EPS projections fell short (Api, Barun, Ridi, Arun Valley); 3 of the 4 companies rest on `secondary` filing mirrors. Sanjen and Rasuwagadhi reached COD about 4.9 years after their IPO-grading targets.
- **Rasuwagadhi** (destroyed 26 Aug 2026) and **Chilime** (severe damage, inferred offline) now carry the new `out-of-service` status.
- **Kulekhani I:** the fall from 279.8 to 92.4 GWh is partly explained (reservoir failed to fill in 2025, a 55-day automation shutdown, and rationed release inferred from NEA's monthly table). NEA states no cause.
- **Licences:** Sun Koshi 3's survey licence expires 2026-12-10; West Seti's lapsed 2026-10-19; Upper Karnali's survey licence expired in 2012 but is still listed.
- **Corrections to earlier wiki content:** Upper Arun's energy (4,855 GWh per NEA) and financing (domestic); Kali Gandaki A's design energy (842 GWh) and the misread ADB "592 GWh" figure; the 960 MW solar tender's province split; Karnali Chisapani's detailed-design status; the New Khimti transformer timeline; the Mai/Sanima Mai duplicate; 4 project statuses.

## Known gaps

- **Pipeline data** is thin: costs and COD targets are largely missing (28% class completeness).
- **Listed-company financials:** 18 of 33 company-years are `secondary` (NEPSE Q4 filing mirrors), because NEPSE and most company sites block automated access. Listing dates and promoter splits are blank.
- **IPP generation** isn't itemised by plant in NEA reports; it comes only from company filings and ratings.
- **FY 2022/23 NEA tables** are scanned images and were not OCR'd.
- **Locator convention (resolved):** `tests/test_nepse_hydro_performance.py` now accepts "web copy"/"web page" locators for single-page web sources, so the 18 web-copy rows no longer carry an invented "PDF p.1".
- **Open data conflicts** recorded on pages but not resolved: Upper Chameliya unit count, Solu head, Tamor Storage capacity (200 vs 762 MW), Naumure/Lower Badigad/Sun Koshi 3 capacity variants, Khimti-I ownership terms.
- `build_promised_vs_delivered.py` still regex-parses the completed cost from rating observations; a structured column would remove that.

## Release gate

`PYTHON=.venv/bin/python make release-check` passes on the final integration commit: plant-blocks check, wiki index (including the vector index, which needs `requirements-search.txt`), static site, validate, 289 Python tests plus the node suites, release-record check, dashboard and generated-asset ownership.
