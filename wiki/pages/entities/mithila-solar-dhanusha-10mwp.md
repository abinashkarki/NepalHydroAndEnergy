---
title: Mithila Solar PV Electric Project (Eco Power, 10 MWp)
type: entity
created: 2026-04-23
updated: 2026-12-08
sources: [nea-annual-report-fy2024-25, nea-annual-report-fy2025-26, doed-solar-power-plants-table]
tags: [solar, mithila, eco-power, dhanusha, madhesh, ipp, phase-i, operating]
generator: manual
page_quality: analysis
---

# Mithila Solar PV Electric Project (Eco Power, 10 MWp)

## Summary

**Mithila Solar is a 10 MW operating IPP solar plant in Dhanusha district, Madhesh Province, developed by Eco Power Development Company, and it is the largest of Nepal's first-generation IPP solar plants.** NEA's FY 2025/26 list gives a PPA date of 31 December 2018 and commercial operation on 6 March 2021, about 26 months later. It is about 8% of the 129.94 MW of IPP solar in that list. There is no generation record for it in the repo, so its delivery against its planning estimate cannot be tested.

## Specifications

The table below is generated from `data/solar_project_specs.csv`.

<!-- generated:specs:start -->

### Registry Specifications

#### Capacity & output

| Parameter | Value |
|-----------|-------|
| Capacity (DC) | 10 MWp |
| Capacity | 10 MW |
| Capacity basis | source-reported-mw-ac-dc-unspecified |
| Generation basis | not-published-in-source |

#### Commercial

| Parameter | Value |
|-----------|-------|
| Procurement stage | commissioned |

#### Location & grid

| Parameter | Value |
|-----------|-------|
| District | Dhanusha |
| Province | Madhesh |
| Resource zone | B2 |
| Siting archetype | unknown |
| Location precision | DoED coordinate midpoint |
| Location basis | DoED operating solar table coordinate midpoint |

#### Ownership

| Parameter | Value |
|-----------|-------|
| Owner | Eco Power Development Pvt. Ltd. |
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

- Owner / developer: Eco Power Development Pvt. Ltd. (IPP)

<!-- generated:owner:end -->

### Additional specifications

| Field | Value | Basis |
|---|---|---|
| PPA date | 31 December 2018 (2075-09-16 BS) | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| Commercial operation | 6 March 2021 (2077-11-22 BS) | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| Interconnection | Dhanusha 33 kV | Earlier wiki entry, not verified |
| Site elevation | about 80 m | Earlier wiki entry, not verified |
| Expected annual generation | about 16 GWh a year | Planning estimate, not an operating figure |
| PPA tariff | First-round band of NPR 7.30 to 8.40 per kWh | Round-level figure from [[solar-lcoe-crossover]]; the plant's own tariff is not recorded |

## Performance / Timeline

| Date | Event | Source |
|---|---|---|
| 31 Dec 2018 | PPA signed with NEA | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| 6 Mar 2021 | Commercial operation | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |

PPA to commercial operation took about 26 months, against about 17 months for the later [[dharamnagar-solar]] plant. No generation series exists for Mithila in the repo, so there is no performance table.

## Significance

Mithila Solar's siting is the clearest first-round validation of the **grid-adjacent Terai siting archetype** later encoded in the [[nea-960mw-solar-tender]]:

- Mithila / Janakpur is the heart of Nepal's densest 132 kV grid cluster ([[hetauda-dhalkebar-inaruwa-backbone]]).
- Dhanusha has **Zone B2 GHI of ~4.9–5.1 kWh/m²/day**, among the best Terai solar resource.
- Flat agricultural terrain with <2° slope.
- Proximity (within ~70 km) to the **Dhalkebar–Muzaffarpur 400 kV** cross-border interconnection ([[dhalkebar-muzaffarpur]]).

Mithila Solar is the pattern match for dozens of 960 MW tender awards in Dhanusha, Mahottari, Sarlahi and Bara; its operational record is the evidence base IPPs would cite when bidding in later rounds.

**Hydro-solar complementarity.** Run-of-river hydro, which dominates Nepal's fleet, produces least in the dry winter months when this plant's daytime output is strongest, so a Terai solar plant helps the dry-season daytime gap described in [[seasonal-mismatch]] and [[solar-hydro-complementarity]]. That help is limited: solar output ends at sunset, before the winter evening demand peak, and the repo holds no plant-level generation series, so the plant's actual dry-season contribution has not been measured here.

**Tariff context.** The first-round tariff band is far above what the 960 MW tender awarded (NPR 4.99 to 5.54 per kWh, capacity-weighted about 5.43; [[nea-solar-loi-2024]]), so Mithila is a legacy-price plant whose PPA is locked in. The plant-specific rate is not published in the sources used here.

## Limitations & Controversies

**Round dating.** Wiki tariff pages describe a "2016-17 first round" with three plants reaching COD in 2019-20 ([[solar-lcoe-crossover]], [[nea-solar]]). NEA's FY 2025/26 appendix instead shows PPAs in 2017 and 2018 and commercial operation in 2018 (Bishnu Priya), 2020 (Butwal) and 2021 (Mithila). The appendix dates are used on this page.

**Unverified rows.** Interconnection, elevation and expected generation come from the earlier version of this page and have no document behind them; the generation figure is a planning estimate, not a verified output. The registry gives no capacity basis, so the "MWp" in the title and the registry's 10 MW should not be read as a confirmed DC or AC rating. The distance and resource figures in Significance are likewise earlier entries.

**What is missing.** Monthly generation, availability, degradation, land tenure, O&M terms and the actual tariff.

## Related

- [[nea-solar]]
- [[butwal-solar-ridi-8-5mwp]], [[bishnu-priya-nawalparasi]] — first-round cohort
- [[hetauda-dhalkebar-inaruwa-backbone]] — grid backbone
- [[dhalkebar-muzaffarpur]] — adjacent cross-border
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
