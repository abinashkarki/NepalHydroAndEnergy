# Plant Page Writing Guide (Phase 6)

How to upgrade a plant page from `record`/`brief` to `analysis`. Read with `docs/plant-pages-upgrade-plan.md`.

## Hard rules

1. **Never edit inside `<!-- generated:NAME:start/end -->` markers.** Those blocks are rewritten by `scripts/render_plant_blocks.py` and `scripts/gen_wiki_stubs.py`. If generated data is wrong, fix the CSV, not the page.
2. **No new numbers without a source.** Every figure in prose must already appear in a generated block, in a repo CSV with a source, or in a source page you cite as `[[source-slug]]`. If you find a new fact, cite the primary document (and create a source page in `wiki/pages/sources/` if one doesn't exist, following the existing format).
3. **Don't contradict the data blocks.** Prose interprets the tables; it doesn't restate them line by line.
4. **Accountability framing, not advocacy.** Say what the evidence shows and how strong it is. Name the uncertainty.
5. **Keep existing sourced prose.** Rewrite it for clarity, but don't delete sourced facts. Move sections into canonical order when needed.

## Canonical section order (H2)

Summary → Status & Provenance → Specifications → Performance / Timeline → Blockers & Risks → Significance → Limitations & Controversies → Related → Sources

Hand sections may sit inside these (e.g. "### Why output fell in FY 2081/82" under Performance / Timeline). `scripts/validate_repo.py` warns on out-of-order headings; the target is zero warnings on the pages you touch.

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

## Style

Plain English for a general reader. Short paragraphs. Present tense for current state, past tense for events. Prefer AD dates, with BS in parentheses on first use. No marketing adjectives. No headings named "Overview" or "Introduction".

## Before committing

`make plant-blocks-check`, `make wiki-index`, `make validate`, `make test` (venv on PATH). Commit per page or per small batch.
