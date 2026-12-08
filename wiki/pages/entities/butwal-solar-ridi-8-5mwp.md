---
title: Butwal Solar (Ridi Hydropower Development, 8.5 MWp)
type: entity
created: 2026-04-23
updated: 2026-12-08
sources: [nea-annual-report-fy2024-25, nea-annual-report-fy2025-26, doed-solar-power-plants-table]
tags: [solar, butwal, ridi, rupandehi, ipp, phase-i, operating]
generator: manual
page_quality: analysis
---

# Butwal Solar (Ridi Hydropower Development, 8.5 MWp)

## Summary

**Butwal Solar is an 8.5 MW operating IPP solar plant in Rupandehi, built by Ridi Hydropower Development Co. Ltd. in Nepal's first utility-scale solar IPP cycle; NEA's FY 2025/26 list gives a PPA date of 25 September 2018 and commercial operation on 31 October 2020, about 25 months later.** It is a Terai plant on a 33 kV connection, a pattern the later [[nea-960mw-solar-tender]] repeated at scale. The repo holds no generation series for it, so its output against the planning estimate is untested.

## Specifications

The table below is generated from `data/solar_project_specs.csv`.

<!-- generated:specs:start -->

### Registry Specifications

#### Capacity & output

| Parameter | Value |
|-----------|-------|
| Capacity (DC) | 8.5 MWp |
| Capacity | 8.5 MW |
| Capacity basis | source-reported-mw-ac-dc-unspecified |
| Generation basis | not-published-in-source |

#### Commercial

| Parameter | Value |
|-----------|-------|
| Procurement stage | commissioned |

#### Location & grid

| Parameter | Value |
|-----------|-------|
| District | Rupandehi |
| Province | Lumbini |
| Resource zone | B1 |
| Siting archetype | substation-adjacent |
| Location precision | DoED coordinate midpoint |
| Location basis | DoED operating solar table coordinate midpoint |

#### Ownership

| Parameter | Value |
|-----------|-------|
| Owner | Ridi Power Company Ltd. |
| Developer type | IPP |

#### Record

| Parameter | Value |
|-----------|-------|
| Status | operating |
| Status as of | 2026-01-09 |
| Source note | DoED Power Plants :: Solar table, updated Jan 9 2026 |
| Source | [[doed-solar-power-plants-table]] |
| Confidence | high |
| Verified on | 2026-07-19 |

<!-- generated:specs:end -->

<!-- generated:owner:start -->

### Ownership

- Owner / developer: Ridi Power Company Ltd. (IPP)

<!-- generated:owner:end -->

### Additional specifications

| Field | Value | Basis |
|---|---|---|
| PPA date | 25 September 2018 (2075-06-09 BS) | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| Commercial operation | 31 October 2020 (2077-07-15 BS) | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| Interconnection | Rupandehi 33 kV | Earlier wiki entry, not verified |
| Site elevation | about 200 m | Earlier wiki entry, not verified |
| Expected annual generation | about 13 to 14 GWh a year | Planning estimate, not an operating figure |
| PPA tariff | First-round band of NPR 7.30 to 8.40 per kWh | Round-level figure from [[solar-lcoe-crossover]]; the plant's own tariff is not recorded |

## Performance / Timeline

| Date | Event | Source |
|---|---|---|
| 25 Sep 2018 | PPA signed with NEA | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| 31 Oct 2020 | Commercial operation | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |

PPA to commercial operation took about 25 months. No generation series exists for Butwal Solar in the repo, so there is no performance table.

## Significance

Butwal Solar is one of three plants from the first IPP round that reached COD (the others: [[mithila-solar-dhanusha-10mwp]] and [[bishnu-priya-nawalparasi]]). Together they showed:

1. **IPP-delivered utility solar works in Nepal.** The first round moved three plants from PPA to COD, validating the procurement model NEA expanded later.
2. **Terai grid-adjacency is the default archetype.** All three surviving first-round plants were in Terai districts, supporting the siting logic later encoded in the [[nea-960mw-solar-tender]].
3. **First-round tariffs are above today's tender prices.** The 960 MW tender awarded NPR 4.99 to 5.54 per kWh (capacity-weighted about 5.43; [[nea-solar-loi-2024]]), against a first-round band of about 7.30 to 8.40 ([[solar-lcoe-crossover]]). The first-round PPAs are locked in.

**Hydro-solar complementarity.** Run-of-river hydro, which dominates Nepal's fleet, produces least in the dry winter months when this plant's daytime output is strongest, so a Terai solar plant helps the dry-season daytime gap described in [[seasonal-mismatch]] and [[solar-hydro-complementarity]]. That help is limited: solar output ends at sunset, before the winter evening demand peak, and the repo holds no plant-level generation series, so the plant's actual dry-season contribution has not been measured here.

## Limitations & Controversies

**Registry conflicts.** The solar registry puts the site in resource zone B1, while the earlier version of this page said B2 (Western Terai); the registry value is the one in the generated table. The registry names the owner "Ridi Power Company Ltd." while NEA's list names "Ridi Hydropower Development Co. Ltd."; the two are presumed to be the same company but the sources used here do not say so.

**Round dating.** Wiki tariff pages describe a "2016-17 first round" with three plants reaching COD in 2019-20 ([[solar-lcoe-crossover]]). NEA's FY 2025/26 appendix shows PPAs in 2017 and 2018 and commercial operation in 2018, 2020 and 2021 for the three plants; the appendix dates are used here.

**Unverified rows.** Interconnection, elevation and expected generation come from the earlier version of this page; the generation figure is a planning estimate. The registry gives no capacity basis, so "8.5 MWp" should not be read as a confirmed DC rating.

**What is missing.** Plant-level generation, availability, land and interconnection details, and the actual PPA tariff.

## Related

- [[nea-solar]] — programme context
- [[mithila-solar-dhanusha-10mwp]], [[bishnu-priya-nawalparasi]] — first-round cohort
- [[hetauda-bharatpur-bardaghat-corridor]] — grid the plant feeds into
- [[solar-hydro-complementarity]]
- [[seasonal-mismatch]]
- [[data-solar-fleet-inventory]]

## Sources

- [[nea-annual-report-fy2024-25]]
- [[nea-annual-report-fy2025-26]]
- [[doed-solar-power-plants-table]]

<!-- generated:status:start -->

<details class="wiki-provenance">
<summary>Verification &amp; Registry Record — Operating · Solar</summary>

- **Solar record:** DoED Power Plants :: Solar table, updated Jan 9 2026; source [[doed-solar-power-plants-table]]; as of 2026-01-09; confidence high
- **Delivery check:** Listed as operating in the DoED source snapshot; no plant-output series is included.

</details>

<!-- generated:status:end -->
