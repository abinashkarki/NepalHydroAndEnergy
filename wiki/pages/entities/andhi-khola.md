---
title: Andhi Khola
type: entity
created: 2026-04-20
updated: 2026-12-08
generator: manual
page_quality: analysis
sources: [jica-ipsdp-main-report-vol2, wb-ganges-strategic-basin-assessment, jica-storage-master-plan-vol2, doed-hydropower-registry, moewri-ipsdp-exec-summary-2025, nea-annual-report-fy2022-23, nea-annual-report-fy2024-25, nea-transmission-annual-book-2077]
tags: [project, storage, survey, gandaki, syangja, promising-storage]
images:
  - src: andhi-khola/locator-map.png
    caption: Locator crop centered on the mapped project anchor for Andhi Khola.
    credit: Nepal Energy research workspace
    source_url: "../../../data/processed/maps/hydropower_project_display_points.geojson"
  - src: andhi-khola/nea2077-p025-img01.png
    caption: "Repairing of Stay vanes"
    credit: "Nepal Electricity Authority, A Year in Review FY 2019/20 (B.S. 2077)"
    license: gov-permissive
    source_url: "../../../data/raw/corridor_tracing/nea/nea_transmission_annual_book_2077.pdf"
  - src: andhi-khola/nea2077-p025-img02.png
    caption: "Control Room Furnished with SCADA"
    credit: "Nepal Electricity Authority, A Year in Review FY 2019/20 (B.S. 2077)"
    license: gov-permissive
    source_url: "../../../data/raw/corridor_tracing/nea/nea_transmission_annual_book_2077.pdf"
---

# Andhi Khola

This page tracks the **180 MW Andhi Khola storage candidate** from the JICA/MP2014 screening set, not the separate **9.4 MW operating plant** on the same river (Butwal Power Company, Syangja). The shared river name had been collapsing two different project objects into one page; this version keeps them distinct.

## Summary

**Andhi Khola is the only JICA storage site, besides Nalsyau Gad and Dudhkoshi, with a completed feasibility study and an NEA sponsor, but its application for a generation licence has been pending since July 2020 and its dry share (21.1%) is among the weakest.** The 180 MW design returns 137.1 GWh in the dry season at about USD 4.9 million per dry GWh, with about 542 households displaced. NEA's own planning list still carries it at 180 MW, and the MoEWRI priority list puts its COD at 2038, eight years after the 2029/30 date in the 2014 master plan.

### Where the project stands

NEA is the developer. The DoED registry (snapshot 2026-07-02) shows generation-licence application 9000 for "Adhikhola Storage HEP" (180 MW, NEA), dated 2077-03-17 BS (2020-07-01), still an application with no generation licence recorded ([[doed-hydropower-registry]]). NEA's FY 2022/23 report says its Project Development Department had applied to DoED for the generation licence and that studies of the storage project were continuing ([[nea-annual-report-fy2022-23]], PDF p.74); its FY 2024/25 and FY 2025/26 reports list "Aadhikhola Storage" at 180 MW among NEA's planned and proposed projects ([[nea-annual-report-fy2024-25]], PDF p.154).

| Date | Event | Source |
|---|---|---|
| 1998 | NEA feasibility study is the design basis for the site | [[jica-storage-master-plan-vol2]] Table 10.2.1.1-4 |
| 2008-2009 | Three private survey applications are in DoED's cancelled list: 96 MW (Consolidated Power, 2065-07-26 BS), 150 MW (Nepal Everest Power Company, 2066-01-22 BS) and 180 MW (L&T Power Development, 2066-02-07 BS) | [[doed-hydropower-registry]] |
| 2014-02 | JICA/NEA master plan lists Andhi Khola among ten promising projects; MP2014 base case commissioning 2029/30 | [[jica-ipsdp-main-report-vol2]] Table 4.1-2 |
| 2018 | JICA data-collection survey: progress A (feasibility completed, updates since 2014) and risk B; F/S update by NEA | [[jica-ipsdp-main-report-vol2]] Table 4.1-4 |
| 2020-07-01 | NEA generation-licence application 9000 lodged | [[doed-hydropower-registry]] |
| 2024 | MoEWRI priority list: Adhikhola Storage HEP, 180 MW, COD target 2038 | [[moewri-ipsdp-exec-summary-2025]] |

The slip from the 2029/30 base-case date to the 2038 priority-list target is 8 years (derived in `data/project_milestones.csv`; the match to the priority list is by name and capacity). The page cannot say what, if anything, NEA decided between 2020 and 2026: the application is the last recorded regulatory step.

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 180 MW |
| Status | Survey |
| Category | JICA promising storage |
| River | Andhi Khola ([[gandaki-basin]]) |
| District | Syangja |
| Province | Gandaki Pradesh |
| Annual design energy | 648.7 GWh |
| Dry-season energy | 137.1 GWh |
| Dry-season share | 21.1 % |
| Type | Storage |
| Total storage | 336.5 MCM |
| Effective storage | 238.7 MCM |

### Basis of the figures above

The figures are the JICA/NEA 2014 salient features (Table 10.2.1.1-3): dam height 157 m, gross head 307 m, design discharge 81.4 m3/s, reservoir area 5.5 km2, 542 households, 1.5 km2 of forest and 1.7 km2 of cultivated land submerged, 156 fishermen, and a dewatered river reach of 60 km, joint longest with Dudh Koshi ([[jica-storage-master-plan-vol2]]). The design basis is the 1998 NEA feasibility study.

## Performance / Timeline

### Cost estimates

One estimate exists: **USD 665.8 million** at 2014 prices for 180 MW (about USD 3.70 million per MW), with a unit generation cost of 10.3 US cents per kWh, an EIRR of 13.0% and an FIRR of 19.1% ([[jica-storage-master-plan-vol2]]; `data/project_cost_revisions.csv`). NEA's FY 2022/23 to FY 2025/26 reports give no cost update, even though a feasibility update by NEA was in progress in 2018. The cost series has one point.

## Blockers & Risks

- **Licence pending since 2020.** The generation-licence application is the last recorded step; the registry gives no outcome.
- **Weak dry share.** At 21.1% (7th of nine) the plant stores a lot of water for a low share of winter energy.
- **Dewatering.** 60 km of river would be dewatered below the dam, joint longest of the ten sites; environmental-flow and downstream-use studies are not in the source set ([[environmental-flow-policy]]).
- **Source conflict on storage.** The World Bank's Ganges assessment gives 0.9 BCM of storage for a 110 m Andhi Khola dam, against 336.5 MCM total (238.7 MCM effective) for a 157 m dam in the JICA table ([[wb-ganges-strategic-basin-assessment]]). The two describe different dam heights and are not reconciled.

## Significance

### Position in the shortlist

Among the nine JICA sites scored on the same basis ([[storage-shortlist-compared]]):

| Measure | Andhi Khola | Rank among nine sites |
|---|---|---|
| Dry-season energy | 137.1 GWh | 6th |
| Dry share of annual energy | 21.1% | 7th |
| Effective storage per MW | 1.33 MCM | 5th |
| Cost per dry GWh | USD 4.86 million | 6th |
| Households displaced | 542 | 6th |
| Reservoir area | 5.5 km2 | 3rd smallest |

It ranks in the lower middle on every energy measure. Its position comes from readiness rather than efficiency: JICA graded it progress A and risk B alongside Nalsyau Gad and Dudhkoshi, the only three sites with a completed feasibility study. The high head (307 m) is good for energy per cubic metre, but a small catchment (475 km2) limits how much water there is to store.

### What would change the decision

1. **NEA's feasibility update and licence.** The generation licence is the next step, and the updated feasibility study would give the first cost since 2014. With a 21.1% dry share, the project needs a lower cost than the 2014 figure to compete with Naumure and Lower Badigad.
2. **Irrigation value.** IMP2019 proposes transferring Kali Gandaki water to Rupandehi through a 25 km tunnel (66 m3/s), irrigating about 31,500 ha with the tunnel alone and about 42,000 ha if an Andhi Khola storage dam is added; the table notes it is a trans-valley project requiring agreement with India ([[jica-ipsdp-main-report-vol2]] Table 4.1-5). That would add a second revenue base for the dam.
3. **Resettlement and dewatering.** 542 households is just over the 500-household exclusion threshold in the IPSDP's first screening, and the 60 km dewatered reach is joint longest. A current assessment of both would test the case.
4. **Why it stalled.** NEA reports that the application and studies continue, but gives no reason for six years without a licence. A published reason (cost, hydrology, funding or an irrigation dependency) would show which of these governs.

## Limitations & Controversies

- **Old design basis.** The figures rest on a 1998 feasibility study and 2014 desk estimates.
- **Operating-plant confusion.** The DoED operating overlay matches the 9.4 MW plant by name; the curated project-specs status (survey) is shown here. Public registry and operating-map records for a smaller Andhi Khola plant should not be read as describing this 180 MW storage candidate.
- **Source conflict on storage volume** (see above).
- **Map marker.** The anchor is a planning marker for the storage candidate, not a dam-axis location.

## Related

- [[storage-shortlist-compared]]: the nine JICA sites side by side
- [[gandaki-basin]]
- [[run-of-river-hydropower]]
- [[storage-deficit]]
- [[firm-power]]
- [[stranded-generation]]
- [[data-layer-storage-shortlist]]
- [[data-layer-priority-watchlist]]

<!-- generated:sources:start -->

## Sources

- [[jica-ipsdp-main-report-vol2|JICA IPSDP Final Report Annexes (Vol. 2)]]
- [[wb-ganges-strategic-basin-assessment|World Bank Ganges Strategic Basin Assessment]]
- [[jica-storage-master-plan-vol2|JICA/NEA Nationwide Master Plan Study on Storage-type Hydroelectric Power Development (Vol. 2)]]
- [[doed-hydropower-registry|DoED Hydropower Registry Tables (July 2026 Snapshot)]]
- [[moewri-ipsdp-exec-summary-2025|MoEWRI IPSDP Executive Summary]]
- [[nea-annual-report-fy2022-23|NEA Annual Report FY 2022/23]]
- [[nea-annual-report-fy2024-25|NEA Annual Report FY 2024/25]]
- [[nea-transmission-annual-book-2077|NEA Transmission Annual Book 2077]]

<!-- generated:sources:end -->

<!-- generated:status:start -->

<details class="wiki-provenance">
<summary>Verification &amp; Registry Record — Survey / study · Storage · candidate</summary>

- **Project record:** JICA Storage Master Plan Vol 2, Salient Features (C-08, p.10-110); as of 2026-11-24
- **DoED registry:** Operating record; table updated 2026-07-02; exact name match (high confidence). Curated project specs and DoED registry differ on status; curated value is shown

</details>

<!-- generated:status:end -->
