# Plan: Two-Plane Voice Cleanup + Data Intake (Dec 2026)

**Created:** 2026-12-08 · **Supersedes the execution section of:** [`two-plane-voice-handoff-2026-12.md`](two-plane-voice-handoff-2026-12.md) (keep it for diagnosis + the warning appendix)
**Branch:** `feat/two-plane-voice` (PR A); later phases branch from `main` after PR A merges

> **Any session picking this up:** read §1 (status), §2 (rules), §3 (session protocol), then go to the first phase in §5 whose status is not `done`.

---

## 1. Status board

Update this table at the end of every session. Most recent first in the §7 log.

| Phase | What | Status | Owner/session | Exit criterion |
|---|---|---|---|---|
| P0 | Branch, fix exemplar, release-check, commit foundation | done | Opus 2026-12-08 | foundation commit on `feat/two-plane-voice`, `release-check` green |
| P1 | Tooling: linter v2, claim-diff script, tracker, Step 0 calibration | done | Opus + Sonnet 2026-12-08 | tracker CSV generated; claim-diff runs on a sample; tests pass |
| — | **PR A** (P0+P1) opened and merged | opened, awaiting review | Opus 2026-12-08 | merged to `main` |
| P2 | Data intake: river facts, plant outage/damage events, NWR Map source, corridor route sources, data-gap register | done | Opus + 4 Sonnet research agents 2026-12-08 | new rows carry source slug + locator + verified_on; validators green |
| P3 | Pass 1 rewrites (front-door leads, 5 watchlist plants, 7 river explainers) | done | Sonnet agents, Opus review 2026-12-08 | tracker rows `done`, claim-diff clean or every flag resolved |
| P4 | Pass 2 cleanup (grid pages, leaks, body-level fourth-wall) | done | Sonnet agents, Opus review 2026-12-08 | linter warnings = 0 |
| P5 | Lock gate (`fail()`), regenerate, release-check, **PR B** | PR B opened (stacked on PR A) | Opus 2026-12-08 | PR B merged |

---

## 2. Rules (apply to every phase)

1. **When there is a choice, take the route that brings in and organises more data.** Missing facts get *sourced and stored in a dataset*, not removed and not paraphrased away. Example: river-confluence pages get real, sourced lengths/discharges/areas (P2a), not vague prose.
2. **Data before prose.** A number enters a page only after it is in a CSV/source page with `source_slug`, `locator`, `verified_on`. Rewrites (P3/P4) consume data that P2 already landed.
3. **Zero unsourced numbers, zero new unsourced claims.** Every rewrite passes the claim-diff check (§4). Smoothing must never turn "no record" into a positive claim (the "operating continuously since 2001" failure).
4. **Translate hedges, never delete them.** `our arithmetic` → `derived from NEA's reported MW and cost`; `the wiki holds no X` → `NEA annual reports do not publish X` **and** a row in the data-gap register (P2e).
5. Never edit inside `<!-- generated:... -->` markers; fix the CSV and re-render. Preserve every slug in `wiki/explorer/shared/bindings.json`. Keep `assess_page_quality.py --check` green (don't trim below word floors). Always `.venv/bin/python`; LF line endings on CSVs.
6. **Single-writer files:** `data/project_specs.csv`, `data/project_events.csv`, `scripts/validate_repo.py`, generated indexes under `wiki/explorer/shared/`. Only the integrating session (Opus) writes these; agents return rows/patches in the scratchpad.

---

## 3. Session protocol (how sessions catch up)

**Start:** `git switch feat/two-plane-voice && git pull` → read this file §1 + §7 → `WIKI_VERBOSE=1 .venv/bin/python scripts/validate_repo.py` → open the tracker (`docs/operations/voice-pass-tracker.csv`, created in P1) and pick rows with `status=todo` for your phase.

**During:** mark tracker rows `in-progress` with your session tag before editing; one commit per completed batch (message: `voice P3: <batch>`).

**End:** update tracker rows; update §1; add a 3-line entry to §7 (what was done, what's next, any open question); commit. Never leave work uncommitted on `main`.

---

## 4. Tooling to build in P1

| Tool | Purpose |
|---|---|
| **Linter v2** (`scripts/validate_repo.py`) | `finditer` (report every match, not the first per rule); separate **body-level** fourth-wall scan (`the wiki holds/has/records/treats…`); frontmatter suppression `voice_lint_skip: [rule, ...]` (same convention as `plant_blocks_skip`); `--voice-report <path>` writes JSON. Step 0: `page_role: meta` on `provider-comparison` + `ipsdp-2025-vs-wiki-claims`; exempt `sources/` from the CSV-path rule. Tests in `tests/test_voice_hygiene.py`. |
| **Tracker** `docs/operations/voice-pass-tracker.csv` | One row per page × finding, bootstrapped from the JSON report. Columns: `path, category, rule, detail, phase, batch, status (todo/in-progress/done/skip), session, model, claim_diff (clean/flags-resolved), data_rows_added, notes`. Bootstrap script: `scripts/voice_tracker.py --sync` (adds new findings, never overwrites status). |
| **Claim-diff** `scripts/claim_diff.py` | Compares a page against `git show HEAD:<path>` (or a base ref): lists numbers, dates, percentages and `[[wikilinks]]` that are **new**, plus hedge phrases that were **removed** (`no public`, `not published`, `unverified`, `does not`, `secondary`). Any new number must appear in a CSV/source page or be flagged. Output feeds the `claim_diff` column. Deterministic, so no model tokens are spent on the mechanical check; a model reviews only the flags. **Known weakness:** `found_in_data` is a substring match, so short numbers ("102") almost always match; treat it as a hint and still review every added number by eye. |

---

## 5. Phases

### P0 — Checkpoint (Opus, this session or next)
1. `git switch -c feat/two-plane-voice` (carry the 365 uncommitted files).
2. Fix `upper-bhotekoshi.md`: remove "operating continuously since 2001"; drop "second private IPP" (say COD 2001-01-24 under a 1996 PPA); remove "roughly 60 km" and re-cite the flood line to `[[bhotekoshi-trishuli-flood-2026]]`; label NWR Map as a secondary compilation (its source page lands in P2c). The real 2015/2016 outage history is **sourced in P2b**, not guessed now.
3. `PYTHON=.venv/bin/python make release-check` → commit `foundation: two-plane architecture + exemplar`.

### P1 — Tooling (Opus writes linter code; Sonnet medium can do tests + tracker script)
Build §4. Bootstrap the tracker. Assign batches (≤8 pages each) in the tracker. Open **PR A** (foundation + tooling) so the big generated diff lands before the content passes.

### P2 — Data intake (parallel Sonnet research agents, high effort, WebSearch/web-fetch; Opus integrates)
Each agent writes rows to the scratchpad in the target CSV schema; Opus merges, creates source pages, runs validators.

| Stream | Output | Feeds |
|---|---|---|
| **P2a River geography** | Also source the "about 60 km" between the two Bhote Koshi rivers, repeated unsourced in `madhya-bhotekoshi` and `bhotekoshi-trishuli-flood-2026`. New `data/river_geography_facts.csv` (`feature_slug, metric, value, unit, source_slug, locator, verified_on, confidence, note`) for the 7 confluence/delta nodes and their parent rivers: lengths, catchment areas, mean/peak discharge, sediment load, delta area, confluence locations, treaty/barrage facts. Primary/authoritative sources preferred (CWC India, BWDB Bangladesh, peer-reviewed hydrology, FAO AQUASTAT, ICIMOD). New `sources/*.md` pages for each. Register in dataset catalog. | P3 river explainers |
| **P2b Plant outage & damage history** | Rows in `data/project_events.csv` (`event_type` damage/outage/restart) for the 6 watchlist plants first (Upper Bhotekoshi 2015 earthquake / 2016 flood), then any operating plant whose page asserts or implies uninterrupted operation. | timeline block auto-renders; P3 plant rewrites |
| **P2c Secondary-source registry** | `sources/nwr-map.md` (secondary compilation, what it covers, caveats); audit `source_note` values in `project_specs.csv` that cite sources with no source page and list them. | citations in P3/P4 |
| **P2d Grid route sources** | For the ~15 corridor/substation pages: RAP/IEE/ESIA documents, NEA project pages, financier (ADB/WB/MCA) records, with route-confidence level per corridor, into `data/corridor_specs.csv` (extend columns if needed: `route_confidence, route_source_slug, route_locator`). | P4 `## Route Confidence & Limitations` |
| **P2e Data-gap register** | New `data/data_gaps.csv` (`subject_slug, field, gap_statement, publishers_checked, checked_on, source_slug`) seeded from every "the wiki holds no / sources on disk / not in the sources" phrase. Turns hedges into a structured, reviewable list (and a future "known gaps" view). | P4 hedge translation; `unresolved-questions` |

### P3 — Pass 1 rewrites (Sonnet high per batch; Opus reviews front-door syntheses)
- 12 front-door leads (8 syntheses + 4 concepts): rewrite opening 1–2 paragraphs only.
- 5 watchlist plants to the exemplar pattern, using P2b events.
- 7 river explainers as sourced geographical explainers using P2a, slugs unchanged. Replace "How To Read The Marker" with subject headings.
- Each batch: run claim-diff, resolve flags, mark tracker, commit.

### P4 — Pass 2 cleanup (Sonnet medium, batches of ~8 pages, worktrees by file set)
- Grid pages: `## Map Interpretation` → `## Route Confidence & Limitations` using P2d; subject-first leads.
- Leaks: solar CSV boilerplate, inline changelogs, `our arithmetic`, `the wiki holds no`, raw `data/*.csv` paths, translating each per Rule 4 and linking P2e.
- Body-level fourth-wall findings from linter v2.

### P5 — Lock (Opus)
Promote `validate_voice_hygiene()` to `fail()`; add the legacy headings to `validate_plant_page_headings()`; re-render blocks, `make wiki-index`, `make wiki-site`, `release-check`; update `AGENTS.md` (new datasets, `voice_lint_skip`, claim-diff); open **PR B**; write a short report in `docs/operations/`.

---

## 6. Model allocation

| Work | Model / effort | Why |
|---|---|---|
| Integration, CSV merges, linter code, exemplar, front-door synthesis review, final PR | Opus (main session) | judgment + single-writer files |
| Research/sourcing (P2a–P2d) | Sonnet, high | web research, careful citation |
| Pass 1 rewrites | Sonnet, high | prose quality with strict sourcing |
| Pass 2 cleanup, tests, tracker script, gap-register seeding | Sonnet, medium | mechanical, well-specified |
| Claim-diff | script (no model) + Opus reviews flags only | cheapest reliable check |

Parallelism: P2 streams run concurrently (independent outputs). P3/P4 batches run in worktrees split by file set; agents never touch single-writer files.

---

## 7. Session log

- **2026-12-08 (Opus, P2–P5):** Ran P2–P5 end to end with 18 Sonnet agents (4 research, 14 rewrite/cleanup) and integrated. P2 used existing datasets where they fit: outage history went into `infrastructure_hazard_events.csv` (+39 rows) and gaps link to `electricity_system_data_gaps.csv`, so no separate gap register. New: `river_geography_facts.csv` (104 rows), `grid_route_confidence.csv` (26 rows), 27 source pages, 2 data pages. The linter was widened twice (any "this/the page/wiki/marker", "the repo", changelog phrasing) and the corpus reached 0 findings (441 tracked, all done). `validate_voice_hygiene()` now fails the build. Report and follow-ups: `two-plane-voice-report-2026-12.md`. Next: merge PR A then PR B; work the follow-up list (Ganges treaty term ends 2026-12-12).
- **2026-12-08 (Opus, P0+P1):** Foundation committed on `feat/two-plane-voice` with the corrected exemplar. Linter v2: every match with line numbers, new `fourth-wall-body` rule, `voice_lint_skip`, `sources/` exempt from the CSV-path rule, two meta syntheses tagged. Baseline is now **242 findings / 115 pages** (the old 142 was a first-match undercount). Built `scripts/claim_diff.py` (Sonnet) and `scripts/voice_tracker.py`; tracker has P3 = 47 findings / 25 pages, P4 = 195 / 90 (23 grid pages). Next: merge PR A, then P2 research streams.
- **2026-12-08 (Opus):** Reviewed the foundation and the handoff. Found unsourced claims in the exemplar and the linter's first-match/lead-only undercount. Wrote this plan. Next: P0.
