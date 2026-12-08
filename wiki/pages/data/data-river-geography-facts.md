---
title: Downstream River Geography Facts (Nepal to the Bay of Bengal)
type: data
created: 2026-12-08
updated: 2026-12-08
reviewed: 2026-12-08
review_due: 2027-06-08
sources: [wb-ganges-strategic-basin-assessment, fao-aquastat-gbm-basin-2011, bihar-wrd-fmis-river-basins, banglapedia-ganges-padma-meghna, icimod-koshi-sediment-management-brief-2021, paszkowski-gbm-delta-geomorphic-change-2021, kosi-agreement-1954, gandak-agreement-1959, mahakali-treaty-1996, ganges-water-treaty-1996, nhpc-tanakpur-power-station, bshpc-valmikinagar-gandak-project, wecs-river-basin-plan-2024, doed-hydropower-registry]
tags: [rivers, ganges, koshi, gandaki, karnali, mahakali, padma, meghna, treaties, sediment, csv]
excerpt: 104 sourced facts on the rivers that carry Nepal's water to the Bay of Bengal, covering confluences, catchments, flows, sediment, barrages and the four water treaties, each with a source, locator and confidence grade.
caveat: Sources disagree on lengths, catchment areas, flood casualties and the Nepal share of Ganges flow; the table records each figure with its source rather than picking one. Low-confidence rows rest on secondary summaries.
maturity: working-page
page_quality: record
---

# Downstream River Geography Facts (Nepal to the Bay of Bengal)

## Summary

[river_geography_facts.csv](../../../data/river_geography_facts.csv) holds 104 facts about the rivers that leave Nepal and reach the Bay of Bengal: where the Kosi, Gandak, Ghaghara and Sharda join the Ganges, how the Ganges becomes the Padma and meets the Meghna, and the barrages and treaties along the way. Each row has a metric, value, unit, source, locator, verification date and confidence grade (62 high, 28 medium, 14 low). It backs the downstream river pages: [[kosi-ganges-merge]], [[gandak-ganges-merge]], [[ghaghara-ganges-merge]], [[mahakali-sharda-handoff]], [[ganges-padma-transition]], [[padma-meghna-delta]] and [[bay-of-bengal-terminal]].

## What This Shows

| Feature | Rows | Main sources |
|---|---:|---|
| Koshi basin and Kosi–Ganges confluence | 27 | Bihar WRD, ICIMOD 2021 brief, Kosi Agreement 1954 |
| Gandaki basin and Gandak–Ganges confluence | 15 | Bihar WRD, Gandak Agreement 1959, BSHPC |
| Karnali basin and Ghaghara–Ganges confluence | 10 | FAO AQUASTAT, WECS river basin plan |
| Mahakali basin and Sharda | 10 | Mahakali Treaty 1996, NHPC |
| Ganges basin, Farakka and the Ganges–Padma transition | 21 | World Bank Ganges assessment, AQUASTAT, Ganges Water Treaty 1996 |
| Padma–Meghna delta and the Bay of Bengal | 18 | Banglapedia, Paszkowski et al. 2021 |
| Distance between the two Bhote Koshi valleys | 3 | Derived from DoED registry coordinates |

> [!finding]
> Four treaties govern the rivers Nepal shares with India, and one of them is close to a deadline: the Ganges Water Treaty between India and Bangladesh was signed on 12 December 1996 for 30 years, so its term runs to 12 December 2026 ([[ganges-water-treaty-1996]]).

> [!finding]
> No public source states the distance between the Sindhupalchok and Rasuwa Bhote Koshi valleys. From DoED licence-envelope centres, Upper Bhotekoshi is about 66 km south-east of Rasuwagadhi (63.8–67.9 km across registry pairs).

## Coverage / Method

- Facts were collected for the seven downstream river nodes and their parent basins, preferring treaty texts, government and multilateral reports (World Bank, FAO AQUASTAT, Bihar Water Resources Department, ICIMOD) and peer-reviewed reviews; Banglapedia is used for Bangladesh river naming and lengths.
- Derived values (for example the Bhote Koshi valley distance, or mean discharge from annual runoff) say `derived:` in the `qualifier` column and show the inputs.
- Where sources disagree, each figure gets its own row; nothing is averaged.
- Rows whose source could only be read as a search summary or a general encyclopedia entry have no `source_slug`, carry `low` confidence, and say so in `note`.

## Caveats

- **Nepal's share of Ganges flow** is often quoted as 40–45% of annual flow and 70–80% of dry-season flow. The World Bank assessment supports "about 70% of low flows"; no opened source supports the annual share, and a ratio derived from AQUASTAT (about 40%) mixes gauge bases.
- **Kosi catchment** is 74,030 km² (Bihar WRD) or 87,481 km² (ICIMOD, including the Bagmati and Kamla Balan); **Gandak length** is 640 km or 814 km depending on source.
- **The 2008 Kosi breach** figures (people affected, deaths, discharge at the breach, distance of the course shift) vary widely between sources; see rows `kgm-023` to `kgm-027`.
- **Farakka's completion date** is given as 1970, 1974 or 1975 depending on whether construction, completion or commissioning is meant.
- **Pancheshwar's capacity** is not in the Mahakali Treaty text, which sets equal entitlement and equal power stations but no MW figure.
- Some Banglapedia figures contain apparent unit errors (monsoon discharge in "cumec", Bengal Fan area) and are not used.

## Related

- [[downstream-river-geopolitics]]
- [[data-layer-nepal-origin-route-callouts]]
- [[koshi-basin]]
- [[gandaki-basin]]
- [[karnali-basin]]
