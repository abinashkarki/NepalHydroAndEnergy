# Nepal Energy Wiki — a TransparentGov project

[![On GitHub's Eye View](https://img.shields.io/badge/on-GitHub's_Eye_View-39d0ff)](https://johnnythetank.github.io/githubs-eye-view/#layers=nepal-hydropower)

Part of [TransparentGov](https://transparentgov.ai/), a citizen-led project to turn scattered public records into navigable, source-linked civic knowledge. The Nepal Energy Wiki is TransparentGov's first content vertical, covering Nepal's electricity system: hydropower seasonality, storage scarcity, transmission bottlenecks, India-facing trade, solar complementarity, and project-level technical records.

Live site: [transparentgov.ai/wiki/explorer](https://transparentgov.ai/wiki/explorer/)

Canonical local checkout: `/Users/hi/projects/nepalEnergy-wiki`. See
[INFRASTRUCTURE.md](INFRASTRUCTURE.md) before releasing or working across the
wiki and TransparentGov repositories.

## What this repo contains

This repository combines four things:

- a linked public wiki
- a static Leaflet-based map explorer
- a structured hydropower project-specifications database
- Python build scripts that generate the explorer assets and wiki metadata

The repo is meant to be both a public-facing knowledge product and a working research system. Pages, map layers, and structured records are intentionally connected.

## Core architecture

| Component | Path | Purpose |
|---|---|---|
| Wiki pages | `wiki/pages/` | Interlinked markdown pages across entities, concepts, claims, data, syntheses, interventions, and sources |
| Explorer app | `wiki/explorer/` | Static HTML/JS app that combines the map and wiki reader |
| Project specs database | `data/project_specs.csv` | Hand-curated structured project data used across the wiki and map |
| Built map layers | `data/processed/maps/` | GeoJSON outputs for hydropower, transmission, basins, storage, solar, and scenarios |
| Build scripts | `scripts/` | Python tooling for explorer data, wiki caches, search, backlinks, and stubs |

The deployable surfaces are primarily:

- `wiki/`
- `data/processed/maps/`

The rest of the repository is development tooling, source material, documentation, and working research support.

## Project specs pipeline

`data/project_specs.csv` is the single structured source of truth for technical project records.

```text
data/project_specs.csv
       │
       ├─→ scripts/build_tributary_maps.py
       │     → GeoJSON display points and map popups/cards
       ├─→ scripts/gen_wiki_stubs.py
       │     → wiki stub/spec table generation
       ├─→ scripts/build_wiki_fact_index.py
       │     → searchable structured facts
       └─→ scripts/report_spec_completeness.py
             → data-quality reporting
```

Related files:

- Schema: `wiki/specs-schema.json`
- Explorer vocabulary: `wiki/explorer/shared/vocabulary.json`
- Validation: `scripts/validate_repo.py`

Solar projects have a parallel pipeline using `data/solar_project_specs.csv` and `scripts/report_solar_spec_completeness.py`. Coverage is currently lighter than hydropower; see [docs/case-studies/transparentgov-nepal-energy-wiki.md](docs/case-studies/transparentgov-nepal-energy-wiki.md) for context.

## Repo layout

```text
data/
  project_specs.csv
  license_type_overrides.csv
  processed/
    maps/
    tables/
    corridor_tracing/
    text/
  raw/

docs/
  maps/
  research_briefs/

scripts/
  build_tributary_maps.py
  gen_wiki_stubs.py
  report_spec_completeness.py
  validate_repo.py
  build_wiki_*.py

wiki/
  explorer/
    index.html
    shared/
  pages/
  specs-schema.json
```

## Start here

- Live site: [transparentgov.ai/wiki/explorer](https://transparentgov.ai/wiki/explorer/)
- Project overview / case study: [docs/case-studies/transparentgov-nepal-energy-wiki.md](docs/case-studies/transparentgov-nepal-energy-wiki.md)
- Wiki index: [wiki/index.md](wiki/index.md)
- Explorer guide: [wiki/explorer/README.md](wiki/explorer/README.md)

## Architecture deep-dives

- [INFRASTRUCTURE.md](INFRASTRUCTURE.md) — canonical checkouts, production path, and release authority
- [docs/architecture/transparentgov-knowledge-pipeline.md](docs/architecture/transparentgov-knowledge-pipeline.md) — inputs, build pipelines, and outputs
- [docs/architecture/transparentgov-agent-workflow.md](docs/architecture/transparentgov-agent-workflow.md) — how AI editing agents are constrained
- [docs/architecture/transparentgov-production-architecture.md](docs/architecture/transparentgov-production-architecture.md) — static deployment model

## For contributors

- [AGENTS.md](AGENTS.md)
- [docs/maps/README.md](docs/maps/README.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [docs/repo-boundaries.md](docs/repo-boundaries.md)

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Common workflows

Rebuild wiki metadata:

```bash
make wiki-index
```

Preview wiki stub/spec updates:

```bash
python scripts/gen_wiki_stubs.py
```

Apply wiki stub/spec updates:

```bash
python scripts/gen_wiki_stubs.py --write --refresh-specs
```

Rebuild map GeoJSON and explorer-facing layer data:

```bash
python scripts/build_tributary_maps.py
```

Generate the spec completeness report:

```bash
python scripts/report_spec_completeness.py --all
```

Validate the repository:

```bash
make validate
```

Run the full public release gate:

```bash
make release-check
```

Run the explorer locally:

```bash
make serve
```

Then open:

```text
http://localhost:8765/wiki/explorer/
```

## Working on the explorer

The explorer is configured declaratively through:

- `wiki/explorer/shared/layer-manifest.json`
- `wiki/explorer/shared/presets.json`
- `wiki/explorer/shared/bindings.json`

In practice, explorer changes usually touch one or more of:

- `wiki/explorer/index.html`
- `wiki/explorer/shared/*.js`
- `wiki/explorer/shared/*.json`
- `data/processed/maps/*.geojson`
- `scripts/build_tributary_maps.py`

If you change layer data or popup fields, rebuild the map outputs and run `make validate`.

Source-page `Used By` lists are computed from `wiki/explorer/shared/wiki-backlinks.json` and rendered by the explorer. Do not manually maintain `## Used By` sections in source markdown.

## Wiki page types

Wiki pages are not all maintained the same way. Frontmatter determines how some pages participate in generation pipelines.

- `generator: auto-stub`
  - registry-style page
  - spec table can be refreshed automatically
  - intentionally minimal narrative
- `generator: specs-refresh`
  - hand-curated page with structured sections that can be refreshed
  - prose survives pipeline refreshes
- `generator: manual`
  - fully hand-maintained
  - skipped by the specs refresh pipeline

## Data and quality notes

- This is a public research system, not an engineering-grade plant database.
- Some layers are approximate by design and should be interpreted as analytical map references, not surveyed coordinates.
- Official power-sector documents often disagree internally; the project keeps those tensions visible instead of flattening them away.
- Coverage in `data/project_specs.csv` is intentionally incomplete where sources are weak; `report_spec_completeness.py` exists to make that visible.
- Some raw PDFs, GIS bundles, and extracted artifacts are too large or unstable to track or re-fetch reliably in a simple way.
- Generated asset ownership and repo path boundaries are documented in [docs/repo-boundaries.md](docs/repo-boundaries.md) and [docs/generated-assets.json](docs/generated-assets.json).

## Deployment note

The live site is assembled by the separate TransparentGov Docker build. A
reviewed wiki change must be merged to `main`, tagged, pinned in Coolify by its
full commit SHA, rebuilt, and verified; merging alone does not prove that the
parent image was rebuilt. See
[Wiki Release and Rollback Runbook](docs/releasing-and-rollback.md) for the
versioning, cache-safe deployment, verification, and rollback procedure.

Do not release from `/Users/hi/projects/nepalEnergy`, the archived migration
precursor, or a feature worktree. Their roles are documented in
[INFRASTRUCTURE.md](INFRASTRUCTURE.md).

## Related docs

- [wiki/explorer/README.md](wiki/explorer/README.md)
- [docs/maps/README.md](docs/maps/README.md)
- [AGENTS.md](AGENTS.md)
