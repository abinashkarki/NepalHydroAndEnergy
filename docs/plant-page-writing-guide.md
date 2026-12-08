# Plant Page Writing Guide (Phase 6)

How to upgrade a plant page from `record`/`brief` to `analysis`. Read with `docs/plant-pages-upgrade-plan.md`.

## Hard rules

1. **Never edit inside `<!-- generated:NAME:start/end -->` markers.** Those blocks are rewritten by `scripts/render_plant_blocks.py` and `scripts/gen_wiki_stubs.py`. If generated data is wrong, fix the CSV, not the page.
2. **No new numbers without a source.** Every figure in prose must already appear in a generated block, in a repo CSV with a source, or in a source page you cite as `[[source-slug]]`. If you find a new fact, cite the primary document (and create a source page in `wiki/pages/sources/` if one doesn't exist, following the existing format).
3. **Don't contradict the data blocks.** Prose interprets the tables; it doesn't restate them line by line.
4. **Accountability framing, not advocacy.** Say what the evidence shows and how strong it is. Name the uncertainty.
5. **Keep existing sourced prose.** Rewrite it for clarity, but don't delete sourced facts. Move sections into canonical order when needed.

## Canonical section order (H2)

Summary → Specifications → Performance / Timeline → Blockers & Risks → Significance → Limitations & Controversies → Related → Sources

A collapsible **Verification & Registry Record** block (`<!-- generated:status:... -->`) is rendered automatically at the bottom of the page after `Sources`. Do not add a separate `## Status & Provenance`, `## Status And Timing`, `## Map Interpretation`, or `## Registry note` section in prose.

Hand sections may sit inside these (e.g. "### Why output fell in FY 2081/82" under Performance / Timeline). `scripts/validate_repo.py` fails the build on non-canonical or out-of-order headings on plant pages.

## What an `analysis` page contains

- **Summary** (3–5 sentences, the first sentence bolded): what the plant is, its role, and the single most important thing the evidence shows (e.g. "delivered 76% of contract energy in its first full year").
- **Performance story** (operating plants): read the generated performance table. Is the plant above or below design? Is there a trend? Name the causes the sources give (floods, outages, curtailment, transmission constraints), with a date for each.
- **Schedule and cost story** (pipeline and storage plants): the original vs. current COD and cost from `project_milestones.csv`, `plant_cod_history.csv` and `project_cost_revisions.csv`, and why they moved.
- **Significance:** the plant's role in the system (dry-season energy, peaking, basin cascade, export, local grid), linked to the concept pages (`[[run-of-river-hydropower]]`, `[[seasonal-mismatch]]`-type pages; check the slugs exist).
- **Limitations & Controversies:** conflicting figures between sources, missing data, disputed claims, local impacts where sourced.
- **Related:** basin, river, owner company, grid corridor/substation, and sibling cascade plants.

## Frontmatter

- Set `page_quality: analysis` only when the page meets the bar above; otherwise leave it.
- Set `updated:` to today's date (2026-12-02) on pages whose content you changed.
- Keep `generator:` as is. A page that gains real prose but is `auto-stub` becomes `specs-refresh`.
- Add any source slugs you cite to `sources: [...]`.

## Style & Subject-First Rule

Write about the place, plant, river, or institution — never about "this page", "the wiki", or why a dot appears on a map layer. Keep internal curation notes, sprint logs, and CSV paths out of reader-facing prose (use `curation_note` in `data/project_specs.csv` instead).

| Don't write (Machinery Plane) | Do write (Subject Plane) |
|---|---|
| "Used in the wiki as a high-confidence operating marker in the priority-watchlist layer." | "One of Nepal's earliest private hydropower plants, operating on the Bhote Koshi since January 2001." |
| "This page tracks / summarizes / ranks…" | Lead directly with the subject, system dynamic, or evidence. |
| "The wiki holds no generation figure / not in the sources on disk." | "NEA annual reports do not publish plant-level generation for this IPP." |
| "Earlier text that treated it as under construction has been removed." | *(Delete — changelogs belong in git history, not articles.)* |

Plain English for a general reader. Short paragraphs. Present tense for current state, past tense for events. Prefer AD dates, with BS in parentheses on first use. No marketing adjectives. No headings named "Overview" or "Introduction". No duplicate opening paragraphs.

## Before committing

`make plant-blocks-check`, `make wiki-index`, `make validate`, `make test` (venv on PATH). Commit per page or per small batch.
