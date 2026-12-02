# Plant Pages Upgrade Plan (v1.4)

Created 2026-12-01. Status: approved for execution, phase by phase.

## Goal

Every power-plant page answers, from sourced data, five questions in the same order:

1. **What is it?** (type, capacity, river or site, owner)
2. **Where does it stand?** (status, with provenance and date)
3. **Did it deliver?** (generation vs. design, or for the pipeline: schedule and cost slip)
4. **What is blocking or threatening it?** (blockers, hazards, grid evacuation)
5. **Who owns it, and who carries the money risk?** (company, listing, PPA, debt)

Plus a listed-company layer that compares what IPO prospectuses promised with what was delivered.

## Baseline (2026-12-01 survey)

| Type | Pages | Median prose (words) | Median spec fields (of 41) | Main gaps |
|---|---:|---:|---:|---|
| Operating hydro | 52 | 120 | 13 | generation 7/52, PPA 13/52, cost 4/52, images 2/52 |
| Pipeline hydro | 17 | 325 | 16 | cost 2/17, PPA 5/17 |
| Storage candidates | 17 (+1 operating) | 494 | 19 | developer 7/17, 10 rated "brief" |
| Solar | 27 | 90 | separate CSV | tariff, generation, events, images: 0/27 |
| Project pages with no specs row | 44 | 106 | 0 | no structured data |
| Listed companies | — | — | — | 2 companies / 5 company-years; tickers blank in all 30 rows of `major_developers_nepse.csv` |

### Completeness by plant class (2026-12-02)

Produced by `python scripts/report_spec_completeness.py --all` (expected-field sets in `EXPECTED_FIELDS` at the top of the script; full tables in `data/processed/tables/spec_completeness_by_class.csv`). Re-run later to compare.

| Class | Pages | Expected fields | Average | Weakest fields (fill rate) |
|---|---:|---:|---:|---|
| hydro-operating | 68 | 11 | 58.6% | grid connection (stated) 26%, generation history 32%, gross head 40% |
| hydro-pipeline | 46 | 11 | 28.1% | total cost 4%, COD target 7%, gross head / turbine type 13% |
| storage-candidate | 18 | 14 | 73.8% | developer 39%, inundation area 50%, households displaced 56% |
| storage-operating | 1 | 13 | 76.9% | COD history, gross head, PPA row all missing |

Known defects: `mai` and `sanima-mai` look like duplicates; Kulekhani I/II/III have no specs rows, but `kulekhani-cascade` does; 32/87 specs rows have blank `project_type`; solar pages use a different spec template outside the `generated:specs` markers; section names vary ("See also" / "See Also" / "Related"); AGENTS.md says 25 projects, but the CSV has 87.

## Ground rules (apply to every phase)

- **No unsourced numbers.** Every new value has `source_slug` + `source_locator` (page or table) + `verified_on`. When a value can't be found, leave it blank and log it in `data/electricity_system_data_gaps.csv`. Never guess.
- **Confidence tiers** for company data: `audited` > `regulator` (NEA/DoED/SEBON/ERC) > `unaudited-quarterly` > `rating-rationale` > `secondary`. Unaudited data is allowed only when labelled as such.
- **Generated content stays inside markers.** Each new data block gets its own `<!-- generated:X:start/end -->` pair, and hand-written prose outside the markers is never rewritten by scripts.
- **Don't bump `updated:` / `reviewed:` without real changes.** Note: 8 storage pages currently have uncommitted `updated:` bumps with no content change. Revert them or fold them into Phase 4 when those pages are actually edited.
- **One PR per phase**, branched off `main`, with `make release-check` green before opening it.
- **Accountability framing for market data**, not investment framing: promised vs. delivered, no price targets or "buy" language.

---

## Priority queue

Ordered by value ÷ effort, and by dependency. Phases 0–2 are mostly pipeline work with big coverage gains. Phases 3–5 are research-heavy. Phase 6 is polish.

### Phase 0: Hygiene and the schema foundation (small; do first, everything depends on it)

| # | Task | Done when |
|---|---|---|
| 0.1 | Resolve `mai` vs. `sanima-mai`: confirm against the DoED registry, merge into one canonical slug, and add an alias in `project_identity_aliases.csv` plus a redirect stub | One page, no orphan links |
| 0.2 | Kulekhani I/II/III: add specs rows, and keep `kulekhani-cascade` as the umbrella that links its members | 3 new rows, cascade page lists them |
| 0.3 | Fill `project_type` for all 87 rows (RoR / PROR / Peaking RoR / Storage / Pumped storage / Multipurpose), each with its source | 0 blanks; schema enum enforced |
| 0.4 | Add schema fields: `plant_class` (hydro-operating, hydro-pipeline, storage-candidate, solar, umbrella), `owner_company_slug`, `nepse_ticker`, `grid_substation_slug`, `ppa_date`, `ppa_contract_energy_gwh`, `licence_expiry_bs`, `original_cod_year` | `specs-schema.json` and the vocabulary updated; validator passes |
| 0.5 | Standardise section names and order (Summary → Status & Provenance → Specifications → Performance / Timeline → Blockers & Risks → Significance → Limitations & Controversies → Related → Sources); add a `validate_repo.py` check that warns now and fails after Phase 6 | Script reports 0 non-canonical headings on plant pages |
| 0.6 | Fix AGENTS.md counts (87 projects) and document the new fields | — |

### Phase 1: Unified plant template and generated data blocks (highest leverage)

Extend `gen_wiki_stubs.py` (or split it into `render_plant_blocks.py`) so every plant page gets these blocks from existing CSVs. An empty block isn't rendered; a "data gap" notice is shown only where the field is expected for that type.

| # | Block (marker) | Source data | Pages lit up (estimate) |
|---|---|---|---|
| 1.1 | `generated:status` — status badge, `plant_class`, provenance line (source + as-of date) | specs + DoED status overlay | all ~155 |
| 1.2 | `generated:timeline` — dated events table | `project_events.csv` | ~30 now; grows in Phase 3 |
| 1.3 | `generated:blockers` | `project_blockers.csv` | ~25 |
| 1.4 | `generated:performance` — fiscal-year table: design GWh, delivered GWh, %, plant load factor | `plant_annual_generation.csv` + `nepse_hydro_performance.csv` | ~10 now; grows in Phase 2 |
| 1.5 | `generated:hazards` — 2026 flood impact, GLOF lakes upstream, past hazard events | `flood_2026_08_impact_register.csv`, `infrastructure_hazard_events.csv`, `glof_dangerous_lakes.csv` (basin or river join) | Bhotekoshi/Trishuli/Koshi plants |
| 1.6 | `generated:grid` — evacuating substation and line, link to the corridor page | `substation_specs.csv`, `corridor_specs.csv`, map layers (nearest-substation join, flagged "inferred" unless sourced) | most operating plants |
| 1.7 | `generated:owner` — company, parent group, ticker, "other plants by this owner" | specs `developer` + `owner_company_slug` | all with a developer |
| 1.8 | Move solar onto the same pipeline: `solar_project_specs.csv` renders inside `generated:specs` with solar sections (capacity MWp/MW, tariff, auction round, substation, siting archetype) | 27 solar pages refreshable |
| 1.9 | Explorer: render the status badge and the plant-class chip on map cards and in the wiki reader; add a plant-class filter | visible in `make serve` |
| 1.10 | Tests: one golden-file test per block and an idempotency test (running twice gives no diff) | `make test` green |

**Done when:** `make release-check` is green and every plant page has at least the status, specs and owner blocks.

### Phase 2: Operating hydro performance and PPA data (research plus data entry)

Priority within this phase: by installed MW, then plants that were hit in 2026.

| # | Task | Target |
|---|---|---|
| 2.1 | Extract NEA annual reports FY 2079/80–2082/83 into `plant_annual_generation.csv`: all NEA-owned plants and NEA subsidiaries (Chilime, Sanjen, Rasuwagadhi, Middle Bhotekoshi, Upper Tamakoshi) | ≥ 20 plants × 4 years |
| 2.2 | IPP delivered energy, where NEA itemises purchases by plant (check the power-purchase annex tables) | as many IPPs as the annex covers |
| 2.3 | PPA fields: contract energy, wet/dry rates (standard-rate plants filled by rule from `ppa_standard_rates.csv` and labelled "standard rate assumed" unless a plant-specific source exists), PPA date | ≥ 40/52 operating plants |
| 2.4 | Original COD vs. actual COD for all operating plants (DoED licence vs. COD) | 52/52 |
| 2.5 | Curtailment and spill notes where NEA reports spill (wet-season curtailment years) | top 15 plants |
| 2.6 | Rebuild the plant load factor and dry-share fields from actual data, not design data, and show both | — |

**Done when:** at least 30 operating plants show a multi-year performance table.

### Phase 3: Listed-company layer (the civic story)

| # | Task | Target |
|---|---|---|
| 3.1 | New `data/listed_hydro_companies.csv`: company slug, legal name, ticker, listing date, sector, paid-up capital (dated), promoter/public split, plants owned (`;`-list of project slugs), parent group. Source: NEPSE listed-company list and SEBON | every NEPSE-listed hydropower company (~90+) |
| 3.2 | Backfill tickers into `major_developers_nepse.csv` and add `owner_company_slug` to specs | 0 blank tickers for listed developers |
| 3.3 | New `data/ipo_promises.csv`: IPO date, issue size, price, local/general allotment, prospectus-projected COD, design energy, and projected revenue or return where stated. Source: SEBON prospectuses (extend `sebon-hydropower-offering-records`) | pilot 15 companies, then all |
| 3.4 | Extend `nepse_hydro_performance.csv` with a `confidence_tier` column; add revenue, net profit, EPS, book value per share, total debt, interest coverage, accumulated losses, and dividend/bonus/right shares | pilot 15 companies × 3 FYs |
| 3.5 | Credit ratings: `data/hydro_credit_ratings.csv` (ICRA Nepal / CARE Nepal: rating, date, outlook, key generation and debt observations quoted with a locator) | wherever published |
| 3.6 | Company entity pages (auto-stub plus generated blocks): identity, plants, promise vs. delivery, financials, capital actions, ratings, governance flags (qualified audit opinion, delayed AGM) | one page per listed company |
| 3.7 | Synthesis page **"Promised vs. Delivered: Nepal's Listed Hydropower"**: cohort chart of projected vs. actual COD and energy, and the share of companies with accumulated losses. Link `ipo-hydropower-bailout` | flagship quality |
| 3.8 | Optional, time-sensitive: dated market-cap snapshot per company (one date, clearly labelled) | — |

**Pilot order (first 15):** Upper Tamakoshi, Chilime, Sanjen, Rasuwagadhi, Middle Bhotekoshi, Butwal Power, Arun Valley, Sanima Mai, Sahas Urja, Api Power, Ridi, Barun, National Hydro, Khanikhola, Himalayan Power Partner. Confirm each is actually listed before including it.

### Phase 4: Storage candidates and pipeline hydro (decision framing)

| # | Task |
|---|---|
| 4.1 | Storage comparison block: dry-season GWh, dry share, cost per dry GWh, effective storage per MW, inundation and resettlement (where JICA/EIA states it), downstream regulation benefit (join the downstream-dependency layer), IPSDP rank |
| 4.2 | Synthesis "Storage Shortlist Compared": one sortable table across all 18, with its limitations stated |
| 4.3 | Pipeline milestone ladder: survey licence → generation licence → PPA → financial close → construction start → COD target, with the slip vs. the original target in years |
| 4.4 | Cost-revision series: `data/project_cost_revisions.csv` (date, estimate, currency, source) for pipeline plants and large storage plants |
| 4.5 | Licence expiry and extension count from DoED; flag licences that are lapsing |
| 4.6 | Upgrade the 10 "brief" storage pages to "analysis" (each one: why it ranks where it does, and what would change the decision) |

### Phase 5: The 44 spec-less pages and the rest of the operating fleet

| # | Task |
|---|---|
| 5.1 | Triage the 44 pages: umbrella/cascade (keep, add a member list) vs. real project (add a specs row from the DoED registry) vs. duplicate (merge) |
| 5.2 | Add specs rows for every real project; at least capacity, river, status, developer, `project_type` and COD/licence |
| 5.3 | Fill engineering fields (head, discharge, turbines, tunnel) for the top 30 operating plants from NEA/DoED/company sources |
| 5.4 | Images: run `fetch_commons_images.py` and the NEA annual-report image atlas for the top 30 plants; license-checked only |

### Phase 6: Hand-written upgrades and enforcement

| # | Task |
|---|---|
| 6.1 | Upgrade the top 15 operating plants by MW from auto-stub/record to "analysis": significance, the performance story, risks. Upper Tamakoshi is the model |
| 6.2 | Upgrade 5 solar pages (largest plants, NEA tender) to brief/analysis, with a hydro-complementarity paragraph |
| 6.3 | Turn the heading-order check into an error; add a per-class completeness score to `report_spec_completeness.py` and the dashboard |
| 6.4 | Re-run `assess_page_quality.py`; regenerate the index, site and dashboard; write the v1.4 release record |

---

## Execution model for the token sprint

- **Branches:** `plants/phase-0-hygiene` → `plants/phase-1-blocks` (stacked), then 2, 3 and 4 off phase 1 in parallel worktrees, because they touch different CSVs.
- **Parallel-safe pairs:** Phase 2 (NEA extraction) ∥ Phase 3 (SEBON/company research) ∥ Phase 4.1–4.2. Don't run two sessions that both write `project_specs.csv`; serialise those merges.
- **Session size:** one phase-table row group per session. End each session with `make release-check`, a commit, and a progress tick in this file.
- **If tokens run short,** stop cleanly after Phase 1 + the Phase 3 pilot. That pair delivers the most visible gain.

## Progress

- [x] Phase 0: Hygiene and schema
- [x] Phase 1: Unified template and generated blocks
- [x] Phase 2: Operating performance and PPA (generation 21 NEA plants; IPP generation not itemised by NEA)
- [x] Phase 3: Listed-company layer (census 112; financials pilot 15, partly secondary)
- [x] Phase 4: Storage and pipeline decision framing
- [x] Phase 5: Spec-less pages and fleet fill (engineering fields partial)
- [x] Phase 6: Hand-written upgrades and enforcement — see docs/operations/plant-pages-upgrade-v1.4-report.md
