---
title: "NWR Map (Nepal Water Resources Portal) Project Pages"
type: source
created: 2026-12-08
updated: 2026-12-08
reviewed: 2026-12-08
review_due: 2027-06-08
source_type: secondary-compilation
source_author: Policy Entrepreneurs Inc. (PEI)
source_date: 2026-12-08
source_url: https://nwrmap.info
source_status: public-online
accessed: 2026-12-08
verification_status: secondary
sources: []
tags: [nwr-map, hydropower, secondary-compilation, salient-features]
excerpt: A web portal run by Policy Entrepreneurs Inc. whose hydropower project pages supply salient-feature fields for six operating plants in the repo.
caveat: The portal names no data-source agency, shows no per-page update date, and carries a footer of 2022; its values are used only where no DoED or NEA figure exists, and conflicts resolve to DoED/NEA.
maturity: working-page
page_quality: record
---

# NWR Map (Nepal Water Resources Portal) Project Pages

## Summary

NWR Map (nwrmap.info) is a Nepal water-resources web portal published by Policy Entrepreneurs Incorporated (PEI), a Nepal-based development company working on natural-resource management, governance and economic growth; the site was built by Ekbana and runs on Pointnemo's platform. It states an aim of building one of the most comprehensive web portals on Nepal's water resources and offers a map view, river pages and per-project hydropower pages with a "salient features" panel (installed capacity, design discharge, gross head, location, river, developer, status milestones) plus a free-text "About" section. The portal publishes no terms of use, no methodology and no list of data providers; its footer reads 2022 and project pages show no last-updated date (the Upper Kalangad page, for example, lists an "Issue Date" of 2016-03-27 although the plant was commissioned in 2023).

## Data Extracted

Six operating plants in `data/project_specs.csv` cite it.

- **Super Dordi Kha** ([[super-dordi-kha-hydropower-project]]): gross head, design discharge (9.9 m3/s), 18.5 m concrete gravity weir, 4.7 km headrace tunnel, 1,048 m penstock, 2 Pelton units, 328.47 GWh design energy, construction start 2016.
- **Upper Marsyangdi-A** ([[upper-marsyangdi-a]]): 2 x 25 MW Francis units and about 317 GWh design generation.
- **Upper Bhotekoshi** ([[upper-bhotekoshi]]): 36.8 m3/s rated discharge, 2,132 km2 catchment, 3,301 m headrace tunnel, 430 m x 3 m pressure shaft, 2 x 22.5 MW Francis units, 293.2 GWh.
- **Mristi Khola** ([[mristi-khola]]): gross head, 17.01 m3/s, 2.27 km headrace tunnel, 1,655 m penstock, 3 Pelton units, surface powerhouse, concrete gravity diversion dam, 232 GWh. The page's 2016 commercial-operation date conflicts with DoED and NEA (2021) and is not used.
- **Upper Kalangad** ([[upper-kalangad]]): project type run-of-river (38.46 MW, Bajhang).
- **Lower Hewa** ([[lower-hewa]]): project type run-of-river (22.1 MW, Panchthar).

## Caveats

- **Secondary compilation.** Figures are not attributed to DoED, NEA, the developer or any study, so they cannot be traced to a primary document from the portal alone.
- **Internal inconsistencies.** Observed on Upper Kalangad: an energy-generation field with a GWh/yr label but no value, a powerhouse-dimensions row labelled "Design Head", and a creation-style issue date far earlier than commissioning. Mristi Khola's 2016 operation date conflicts with the regulator's record.
- **Cross-check.** Compare capacity, COD and developer against [[doed-hydropower-registry]] and [[nea-annual-report-fy2025-26]]; check design discharge, head and energy against developer filings, rating rationales (CARE/ICRA) or equipment-supplier notes. Where a portal value disagrees with those, keep the primary figure and record the conflict in the project's curation note.
- Fields taken from this portal alone should carry a lower confidence than those matched by a second source.

## Related

- [[doed-hydropower-registry]]
- [[nea-annual-report-fy2025-26]]
