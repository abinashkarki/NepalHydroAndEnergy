# Handoff: Two-Plane Wiki Voice & Architecture Cleanup (Dec 2026)

> **Execution plan and live status now live in [`two-plane-voice-plan-2026-12.md`](two-plane-voice-plan-2026-12.md).** This doc is kept for the diagnosis and warning appendix.

**Created:** 2026-12-08 · **Status:** Foundation built & green (`make release-check` exits 0, uncommitted on `main`); Pass 1–3 cleanup ready for execution.  
**Key style & rules:** [`docs/plant-page-writing-guide.md`](../plant-page-writing-guide.md) · [`wiki/TEMPLATES.md`](../../wiki/TEMPLATES.md) · [`AGENTS.md`](../../AGENTS.md)  
**Exemplar page:** [`wiki/pages/entities/upper-bhotekoshi.md`](../../wiki/pages/entities/upper-bhotekoshi.md)

---

## 1. Quick Context for Incoming Agent (Claude)

A reader opening `https://transparentgov.ai/wiki/explorer/?preset=power_system&page=upper-bhotekoshi` previously hit prose that read like internal map-builder notes (*"used in the wiki as a high-confidence operating marker in the priority-watchlist layer"*, `## Map Interpretation`, `## Status And Timing`, `Sprint 2 (2026-11-25)` dumps, `### Data (generated)` headings, and a repeated opening paragraph).

A full-corpus scan across all **508 wiki pages** showed this was a **structural two-audience problem**, not an isolated copy issue: **Subject-Plane prose** (what a plant, river, corridor, or policy problem *is* in Nepal) had been braided with **Machinery-Plane metadata** (why a map layer pins a dot, what CSV/sprint scraped a field, what wording a previous PR removed).

We designed and implemented the **Two-Plane Architecture** foundation and fixed the exemplar (`upper-bhotekoshi.md`) plus all **21 duplicate-lead pages**. What remains is calibrating the new warning-mode linter and executing **Pass 1–3** across the remaining **142 voice-hygiene warnings (107 unique pages)**, then locking the linter to fail the build on regressions.

---

## 2. Diagnosis (What the Corpus Scan Found)

1. **Map-layer annotations masquerading as encyclopedia articles:**
   - 6 watchlist hydro plants (including `upper-bhotekoshi`) had `## Status And Timing`, `## Map Interpretation`, `## Registry note`, and opening paragraphs justifying their pin in `[[data-layer-priority-watchlist]]` or `[[data-layer-top-10-capacity-projects]]`.
   - 7 downstream river-confluence pages in `wiki/pages/concepts/` (`bay-of-bengal-terminal`, `kosi-ganges-merge`, `gandak-ganges-merge`, `ghaghara-ganges-merge`, `ganges-padma-transition`, `mahakali-sharda-handoff`, `padma-meghna-delta`) opened with *"This marker explains where the route..."* instead of describing the real rivers/deltas.
   - ~15 transmission corridor and substation pages (`entities/grid`) carried `## Map Interpretation` and *"The page tracks..."* / *"cover-photo evidence"* leads.
2. **Generators leaking internal workflow logs into reader prose:**
   - `scripts/render_plant_blocks.py` emitted `### Data (generated)` / `### Registry specifications (generated)` headings and dumped the raw `source_note` column (containing `Sprint 2 (2026-11-25): ...`, `accessed 2026-11-25`, `PLF derived`, `data/flood_2026_08_impact_register.csv`) under `## Status & Provenance` right below `## Summary`.
   - `scripts/gen_wiki_stubs.py` emitted `## Registry note`.
3. **Fourth-wall epistemic phrasing & front-door "table of contents" leads:**
   - Core `syntheses/` and `concepts/` opened with *"This page ranks / argues / lays out / is the factual landing point..."*.
   - Strong v1.4 `analysis` pages framed public-data gaps around the repo (*"The wiki holds no generation figure"*, *"sources on disk"*, *"our arithmetic"*, inline `data/*.csv` citations, and inline changelogs like *"Earlier text that treated it as under construction has been removed"*).
4. **Multi-phase edit sediment (duplicate leads):**
   - 12 `entities/` pages and 9 `data/` pages repeated their opening summary paragraph twice (either back-to-back or echoed after `## Caveats`). *(Fixed in this foundation.)*
5. **UI/body metadata duplication:**
   - `wiki/explorer/shared/wiki-loader.js` already renders status, plant class, and freshness chips at the top of the reader, so placing `## Status & Provenance` before `## Specifications` forced readers through raw registry provenance before basic facts.

---

## 3. What Is Already Built & Verified (Do Not Redo)

The working tree currently has **365 modified/untracked files** on `main` (uncommitted; `PYTHON=.venv/bin/python make release-check` passes with exit code 0). **Recommended first git hygiene step:** review and commit this foundation checkpoint before starting Pass 1.

### A. CSV & Schema Split
- `wiki/specs-schema.json`: Updated `source_note` description (concise reader-facing citations) and added `curation_note`.
- `data/project_specs.csv`: Added `curation_note` as column 50 (LF line endings preserved). Split **102 of 137 rows** so internal sprint logs, derivation notes, discrepancy audits, and `data/*.csv` references sit in `curation_note` while `source_note` contains clean public citations. Synced `wiki/explorer/tables/project_specs.csv` via `scripts/build_explorer_tables.py` and updated `data/processed/tables/dataset_catalog.json` + `wiki/pages/data/data-open-data-catalog.md` via `scripts/build_dataset_catalog.py`.

### B. Generator & Quality-Gate Refactor
- `scripts/render_plant_blocks.py`:
  - Moved `status` to the end of `BLOCK_ORDER` (`["owner", "grid", "performance", "timeline", "blockers", "hazards", "status"]`) and ensured `move_sources_to_end()` / `move_status_to_end()` stay strictly idempotent (`sources` immediately before trailing `status`).
  - Refactored `render_status()` to emit a collapsible `<details class="wiki-provenance"><summary>Verification &amp; Registry Record — ...</summary>...</details>` block (with blank lines inside `<details>` so `marked` parses `<ul><li>` cleanly).
  - Replaced `### Data (generated)` / `### {Topic} data (generated)` with natural headings (`### Ownership`, `### Grid Connection`, `### Generation Record`, `### Key Dates`, `### Tracked Blockers`, `### Hazard Exposure`, `### Recorded Data`) and changed `### Registry specifications (generated)` to `### Registry Specifications`.
  - Re-rendered all managed plant pages (`150` files written; `--check` passes across `159` plant pages).
- `scripts/gen_wiki_stubs.py`: Stopped emitting `## Registry note`.
- `scripts/assess_page_quality.py`: Updated `headings()` and `RUBRIC["entities"]` so `<summary>Verification &amp; Registry Record...</summary>` satisfies the status/provenance rubric check (`over-declared: 0`).
- Updated golden fixtures (`tests/fixtures/plant_blocks/status.md`, `tests/fixtures/plant_blocks/status_solar.md`) and `tests/test_render_plant_blocks.py`.

### C. UI Styling & Meta Page Labels
- `wiki/explorer/shared/style.css` & `wiki/assets/site/wiki.css`: Styled `.wiki-provenance` disclosures.
- `wiki/pages/concepts/project-roadmap.md` & `wiki/pages/concepts/wiki-page-maturity.md`: Added `page_role: meta` in frontmatter.
- `wiki/explorer/shared/wiki-loader.js` (`readerCategoryLabel`) & `scripts/build_wiki_site.js`: Render `page_role: meta` as `"About & Methodology"` instead of `"Explainer"`. Updated `tests/test_wiki_reader_metadata.js`.

### D. Editorial Contract & Warning-Mode Voice Linter
- `docs/plant-page-writing-guide.md`, `wiki/TEMPLATES.md`, `AGENTS.md`: Added the **Subject-First / No Fourth Wall** rule, updated canonical plant-page section order (`Summary → Specifications → Performance / Timeline → Blockers & Risks → Significance → Limitations & Controversies → Related → Sources`, followed by the generated verification disclosure at EOF), and documented `curation_note`.
- `scripts/validate_repo.py`: Added `voice_hygiene_issues()` and `validate_voice_hygiene()` (currently warning-only in `main()`) checking:
  1. `duplicate-lead` (entities & data)
  2. `fourth-wall-lead` (`this page`, `the page`, `the wiki`, `this wiki`, `this marker`, `pinned in the`, `priority-watchlist`, `watchlist role` in the first 2 prose paragraphs of non-`meta` pages)
  3. `internal-leak` (`Sprint \d`, `sources on disk`, `our arithmetic`, `earlier text that`, `wording on this page`, `(generated)` headings, and raw `data/*.csv` paths outside `data/` pages)
  4. `legacy-meta-heading` (`## Map Interpretation`, `## Status And Timing`, `## Registry note` on entity pages)
- `tests/test_voice_hygiene.py` added and wired into `Makefile` (`PY_TESTS`).

### E. Exemplar & Tranche 1 Content Fixes
- Rewrote `wiki/pages/entities/upper-bhotekoshi.md` as the clean subject-first exemplar (verified rendered output in `wiki/site/upper-bhotekoshi/index.html`).
- Fixed all **21 duplicate-lead pages** (12 `entities/`, 9 `data/`); `duplicate-lead` count is now **0** across all 508 pages.
- Regenerated all indexes (`make wiki-index`, `make wiki-site`) and verified `PYTHON=.venv/bin/python make release-check` exits **0** (`307` Python unit tests + 5 Node suites).

---

## 4. Recommended Execution Plan (Option 3: Two-Stage Hybrid)

Current baseline from `validate_repo.py`: **142 warnings across 107 unique pages** (`concepts:fourth-wall-lead=11`, `entities:fourth-wall-lead=44`, `entities:internal-leak=40`, `entities:legacy-meta-heading=26`, `sources:internal-leak=8`, `syntheses:fourth-wall-lead=10`, `syntheses:internal-leak=3`).

### Step 0 — Calibrate the Linter (drops 10 non-issues)
1. Add `page_role: meta` to frontmatter of the two genuinely meta syntheses:
   - `wiki/pages/syntheses/provider-comparison.md`
   - `wiki/pages/syntheses/ipsdp-2025-vs-wiki-claims.md`
2. In `scripts/validate_repo.py` (`voice_hygiene_issues`), exempt `sources/` from the raw CSV-path rule (`if category not in ("data", "sources"):` instead of `if category != "data":`) because Source pages legitimately link to the extracted dataset CSVs. Add a test case to `tests/test_voice_hygiene.py`.

### Pass 1 — High-Craft Rewrites (~24 highest-visibility pages)
1. **12 front-door leads** (keep all existing claims/arguments/links, rewrite only the opening 1–2 paragraphs so they lead with Nepal's energy system instead of *"This page..."*):
   - **8 `syntheses/`:** `state-of-the-system.md`, `bottleneck-hierarchy.md`, `twenty-year-strategy.md`, `downstream-river-geopolitics.md`, `solar-role-in-winter-deficit.md`, `storage-shortlist-compared.md`, `bhotekoshi-trishuli-flood-2026.md`, `film-nepal-has-hydropower.md` *(also clean the 3 `internal-leak` CSV citations in `bhotekoshi-trishuli-flood-2026.md`, `storage-shortlist-compared.md`, `unresolved-questions.md` by naming the dataset/source in prose instead of `data/*.csv`)*.
   - **4 `concepts/`:** `consumption-trajectory-outlook.md`, `hybrid-siting-logic.md`, `ipo-hydropower-bailout.md`, `solar-hydro-complementarity.md`.
2. **5 remaining watchlist hydro plants** (bring into full alignment with `upper-bhotekoshi.md`, removing `## Status And Timing`, `## Map Interpretation`, `## Registry note`, and watchlist calibration prose while keeping every sourced fact):
   - `wiki/pages/entities/betan-karnali.md`
   - `wiki/pages/entities/nalsyau-gad.md`
   - `wiki/pages/entities/phukot-karnali.md`
   - `wiki/pages/entities/upper-trishuli-1.md`
   - `wiki/pages/entities/uttarganga-storage.md`
3. **7 downstream river-confluence explainers in `concepts/`** (preserve slugs intact because `wiki/explorer/shared/bindings.json` binds map markers to them; rewrite as concise geographical/hydrological explainers of the actual river junction or delta):
   - `bay-of-bengal-terminal.md`, `gandak-ganges-merge.md`, `ganges-padma-transition.md`, `ghaghara-ganges-merge.md`, `kosi-ganges-merge.md`, `mahakali-sharda-handoff.md`, `padma-meghna-delta.md`.

### Pass 2 — Surgical Cleanup (~65 pages)
1. **~15 transmission corridor & substation pages (`entities/grid`):**
   - Preserve the useful route-accuracy / corridor-reconstruction notes (readers need to know whether an alignment is conceptual vs RAP-traced), but move them under a subject-first heading like `## Route Confidence & Limitations` instead of `## Map Interpretation`.
   - Replace *"The page tracks..."* / *"This page currently records cover-photo / back-cover evidence"* leads with direct descriptions of the corridor or substation (stating clearly what public sources establish and what remains unverified).
2. **~45–50 v1.4 hydro, solar, and institution pages:**
   - Remove the leftover 6-page solar boilerplate line (*"The table below is generated from `data/solar_project_specs.csv`..."*).
   - Remove inline changelogs (*"Earlier text that..."*, *"Wording on this page..."*).
   - Replace `"the wiki holds no..."`, `"sources on disk"`, `"our arithmetic"`, and raw `data/*.csv` paths in prose with real-world source attributions (e.g., *"NEA annual reports do not publish plant-level generation..."*, *"computed from NEA and DoED figures"*).
   - Check `entities/doed.md`, `entities/wecs.md`, `entities/main-load-dispatch-centre.md`, `entities/barahi-hydropower.md`, `entities/kimathanka-arun.md`.

### Pass 3 — Lock the Gate
1. In `scripts/validate_repo.py` (`validate_voice_hygiene()`), promote warnings to `fail(...)` once the warning count hits **0**.
2. Also consider adding `"Map Interpretation"`, `"Status And Timing"`, `"Registry note"` to forbidden legacy headings on plant pages in `validate_plant_page_headings()` (or keep enforced via `validate_voice_hygiene()`).
3. Run the full verification sequence below and confirm `make release-check` exits **0**.

---

## 5. Complete Appendix of Remaining 142 Warnings

*(Generated directly by `validate_repo.py`'s `voice_hygiene_issues()` after Phase A+B+Tranche 1.)*

### `concepts | fourth-wall-lead` (11)
- `wiki/pages/concepts/bay-of-bengal-terminal.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/consumption-trajectory-outlook.md`: opening paragraphs contain `'This page'`
- `wiki/pages/concepts/gandak-ganges-merge.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/ganges-padma-transition.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/ghaghara-ganges-merge.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/hybrid-siting-logic.md`: opening paragraphs contain `'This page'`
- `wiki/pages/concepts/ipo-hydropower-bailout.md`: opening paragraphs contain `'This page'`
- `wiki/pages/concepts/kosi-ganges-merge.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/mahakali-sharda-handoff.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/padma-meghna-delta.md`: opening paragraphs contain `'This marker'`
- `wiki/pages/concepts/solar-hydro-complementarity.md`: opening paragraphs contain `'This page'`

### `entities | fourth-wall-lead` (44)
- `wiki/pages/entities/andhi-khola.md`: opening paragraphs contain `'This page'`
- `wiki/pages/entities/ankhu-khola.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/arun-3.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/barahi-hydropower.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/bheri-1.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/bishnu-priya-nawalparasi.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/chameliya-attariya-132.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/chameliya-hydropower.md`: opening paragraphs contain `'This page'`
- `wiki/pages/entities/chameliya-jauljibi-interconnection.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/chilime-trishuli-220kv-transmission-line.md`: opening paragraphs contain `'This page'`
- `wiki/pages/entities/damak-godak-phidim-132kv.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/dhungesangu-basantapur-220-132kv.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kabeli-132.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kali-gandaki-kowan.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/karnali-solar-energy-project.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kataiya-kushaha-interconnection.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kathmandu-valley-underground-cabling.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/khimti-cascade.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/khimti-i.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/khimti-ii.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/khudi-220-132kv-substation.md`: opening paragraphs contain `'This page'`
- `wiki/pages/entities/kohalpur-surkhet-dailekh-132.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kulekhani-ii.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/kulekhani-iii.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/likhu-2.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/likhu-4.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/likhu-cascade.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/likhu-khola-a.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/lower-solu.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/madhya-marsyangdi.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/main-load-dispatch-centre.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/markichowk-220-132kv-substation.md`: opening paragraphs contain `'This page'`
- `wiki/pages/entities/middle-tamor.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/modi-lekhnath-132kv.md`: opening paragraphs contain `'The page'`
- `wiki/pages/entities/nalsyau-gad.md`: opening paragraphs contain `'this wiki'`
- `wiki/pages/entities/nilgiri-khola-ii.md`: opening paragraphs contain `'The wiki'`
- `wiki/pages/entities/rasuwagadhi.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/sahas-urja.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/sanjen-khola.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/sun-koshi-no-3.md`: opening paragraphs contain `'the page'`
- `wiki/pages/entities/super-dordi-kha-hydropower-project.md`: opening paragraphs contain `'the wiki'`
- `wiki/pages/entities/tamakoshi-3.md`: opening paragraphs contain `'this page'`
- `wiki/pages/entities/tamor-storage.md`: opening paragraphs contain `'the page'`
- `wiki/pages/entities/wecs.md`: opening paragraphs contain `'this wiki'`

### `entities | internal-leak` (40)
- `wiki/pages/entities/andhi-khola.md`: prose cites repo CSV path `'data/project_milestones.csv'`
- `wiki/pages/entities/bheri-1.md`: prose cites repo CSV path `'data/project_milestones.csv'`
- `wiki/pages/entities/bishnu-priya-nawalparasi.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/butwal-solar-ridi-8-5mwp.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/chera-1.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/dharamnagar-solar.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/doed.md`: prose cites repo CSV path `'data/processed/tables/doed_hydropower_registry.csv'`
- `wiki/pages/entities/hetauda-dhalkebar-inaruwa-backbone.md`: prose cites repo CSV path `'data/corridor_specs.csv'`
- `wiki/pages/entities/kali-gandaki-kowan.md`: prose cites repo CSV path `'data/project_milestones.csv'`
- `wiki/pages/entities/karnali-chisapani.md`: prose cites repo CSV path `'data/project_milestones.csv'`
- `wiki/pages/entities/khimti-i.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/khungri-solar-hybrid-50mw.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/kimathanka-arun.md`: prose cites repo CSV path `'data/capacity_authority_decisions.csv'`
- `wiki/pages/entities/kokhajor-1.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/likhu-1.md`: prose cites repo CSV path `'data/project_specs.csv'`
- `wiki/pages/entities/likhu-2.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/likhu-4.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/lower-badigad.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/lower-jhimruk.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/lower-solu.md`: prose contains internal phrase `'Earlier text that'`
- `wiki/pages/entities/madhya-bhotekoshi.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/madhya-marsyangdi.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/madi.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/marsyangdi.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/middle-tamor.md`: prose cites repo CSV path `'data/project_specs.csv'`
- `wiki/pages/entities/mithila-solar-dhanusha-10mwp.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/naumure-w-rapti.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/nea-960mw-solar-tender.md`: prose cites repo CSV path `'data/solar_project_specs.csv'`
- `wiki/pages/entities/rasuwagadhi.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/rasuwagadhi.md`: prose cites repo CSV path `'data/ipo_promises.csv'`
- `wiki/pages/entities/sahas-urja.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/sanjen-khola.md`: prose contains internal phrase `'sources on disk'`
- `wiki/pages/entities/sanjen.md`: prose contains internal phrase `'Wording on this page'`
- `wiki/pages/entities/solu.md`: prose cites repo CSV path `'data/plant_cod_history.csv'`
- `wiki/pages/entities/sun-koshi-no-3.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/super-dordi-kha-hydropower-project.md`: prose contains internal phrase `'our arithmetic'`
- `wiki/pages/entities/super-dordi-kha-hydropower-project.md`: prose cites repo CSV path `'data/capacity_authority_decisions.csv'`
- `wiki/pages/entities/tamakoshi-3.md`: prose cites repo CSV path `'data/project_milestones.csv'`
- `wiki/pages/entities/upper-arun.md`: prose cites repo CSV path `'data/project_cost_revisions.csv'`
- `wiki/pages/entities/upper-trishuli-3a.md`: prose contains internal phrase `'our arithmetic'`

### `entities | legacy-meta-heading` (26)
- `betan-karnali.md`: `## Status And Timing`, `## Map Interpretation`, `## Registry note`
- `nalsyau-gad.md`: `## Status And Timing`, `## Map Interpretation`, `## Registry note`
- `phukot-karnali.md`: `## Status And Timing`, `## Map Interpretation`, `## Registry note`
- `upper-trishuli-1.md`: `## Status And Timing`, `## Map Interpretation`, `## Registry note`
- `uttarganga-storage.md`: `## Status And Timing`, `## Map Interpretation`, `## Registry note`
- Grid corridors (`## Map Interpretation`): `chameliya-attariya-132.md`, `dana-kushma-butwal-corridor.md`, `hetauda-bharatpur-bardaghat-corridor.md`, `hetauda-dhalkebar-inaruwa-backbone.md`, `kabeli-132.md`, `kohalpur-surkhet-dailekh-132.md`, `marsyangdi-upper-220.md`, `mca-central-400.md`, `solu-tingla-mirchaiya-132.md`, `udipur-damauli-bharatpur-220.md`, `western-132-backbone.md`

### `sources | internal-leak` (8 — exempt in Step 0)
- `doed-hydropower-registry.md`, `icimod-glacial-lake-inventory-2020.md`, `icra-nepal-hydropower-ratings-2026.md`, `jica-storage-master-plan-vol2.md`, `nepal-energy-institution-websites-2026.md`, `nepse-listed-hydropower-discovery-2026.md`, `saarc-energy-centre-karnali-chisapani-review-2018.md`, `sebon-hydropower-offering-records.md`

### `syntheses | fourth-wall-lead` (10)
- `bhotekoshi-trishuli-flood-2026.md`, `bottleneck-hierarchy.md`, `downstream-river-geopolitics.md`, `film-nepal-has-hydropower.md`, `ipsdp-2025-vs-wiki-claims.md` *(tag `page_role: meta`)*, `provider-comparison.md` *(tag `page_role: meta`)*, `solar-role-in-winter-deficit.md`, `state-of-the-system.md`, `storage-shortlist-compared.md`, `twenty-year-strategy.md`

### `syntheses | internal-leak` (3)
- `bhotekoshi-trishuli-flood-2026.md`, `storage-shortlist-compared.md`, `unresolved-questions.md`

---

## 6. Hard Guardrails & Verification Commands

- **Zero unsourced numbers:** Never invent a MW, GWh, date, tariff, or cost figure during rewrites. Keep every sourced figure and `[[wikilink]]` citation; update `updated: 2026-12-08` on pages you edit.
- **Preserve slugs:** Never rename or delete files referenced by `wiki/explorer/shared/bindings.json` (especially the 7 river-node `concepts/`).
- **Do not hand-edit `<!-- generated:... -->` markers** (run `render_plant_blocks.py` if specs/CSVs change).
- **Check `assess_page_quality.py --check`:** `analysis` / `flagship` pages must keep their required headings and minimum word counts (don't over-trim prose below word floors).
- **Always use `.venv/bin/python`** and keep LF line endings on CSVs (`git diff --check`).

```bash
# Quick check of remaining voice hygiene warnings (verbose list)
WIKI_VERBOSE=1 .venv/bin/python scripts/validate_repo.py

# Full regeneration & release gate after edits
.venv/bin/python scripts/render_plant_blocks.py --write --scope managed
.venv/bin/python scripts/build_explorer_tables.py
.venv/bin/python scripts/build_dataset_catalog.py
PYTHON=.venv/bin/python make wiki-index
make wiki-site
PYTHON=.venv/bin/python make release-check
```
