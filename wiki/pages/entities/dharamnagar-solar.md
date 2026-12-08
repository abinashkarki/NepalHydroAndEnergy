---
title: "Dharamnagar Solar Farm Project"
type: entity
created: 2026-05-07
updated: 2026-12-08
sources: [doed-solar-power-plants-table, nea-annual-report-fy2025-26]
tags: [solar, operating, grid-tied, kapilbastu]
generator: specs-refresh
page_quality: brief
---

# Dharamnagar Solar Farm Project

## Summary

**Dharamnagar Solar Farm is a 10 MW operating IPP solar plant in Kapilvastu, Lumbini, owned by Pashupati Renewables, which entered commercial operation on 17 April 2025, about 17 months after its PPA.** The same company runs the 15 MW [[dharamnagar-solar-ii]] in the same district; together the two are 25 MW, about 19% of the 129.94 MW of IPP solar in NEA's FY 2025/26 list. The repo has no generation record for either plant.

<!-- generated:specs:start -->

## Specifications

### Capacity & output

| Parameter | Value |
|-----------|-------|
| Capacity (DC) | 10 MWp |
| Capacity | 10 MW |
| Capacity basis | source-reported-mw-ac-dc-unspecified |
| Generation basis | not-published-in-source |

### Commercial

| Parameter | Value |
|-----------|-------|
| Procurement stage | commissioned |

### Location & grid

| Parameter | Value |
|-----------|-------|
| District | Kapilbastu |
| Province | Lumbini |
| Resource zone | B1 |
| Siting archetype | unknown |
| Location precision | DoED coordinate midpoint |
| Location basis | DoED operating solar table coordinate midpoint |

### Ownership

| Parameter | Value |
|-----------|-------|
| Owner | Pashupati Renewables Ltd. |
| Developer type | IPP |

### Record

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

- Owner / developer: Pashupati Renewables Ltd. (IPP)

<!-- generated:owner:end -->

## Performance / Timeline

| Date | Event | Source |
|---|---|---|
| 26 Nov 2023 (2080-08-10 BS) | PPA signed with NEA | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |
| 17 Apr 2025 (2082-01-04 BS) | Commercial operation | [[nea-annual-report-fy2025-26]] (Appendix, solar IPP table, printed pp. 181-182) |

PPA to commercial operation took about 17 months, against about 25 to 26 months for the first-round plants [[butwal-solar-ridi-8-5mwp]] and [[mithila-solar-dhanusha-10mwp]], which suggests build times shortened between rounds. Dharamnagar is one of the later IPP-round plants, so its PPA date falls in FY 2080/81, the year for which [[solar-lcoe-crossover]] and [[data-solar-hydro-lcoe]] list IPP solar tariffs in the NPR 5.94 to 6.50 per kWh range, compared with a capacity-weighted NPR 5.43 awarded in the 960 MW tender ([[nea-solar-loi-2024]]).

## Significance

Kapilvastu is the district with the most awarded capacity in the 960 MW tender (115 MW, summed from the LoI rows in [[nea-solar-loi-2024]]), so the Dharamnagar plants sit in a district where much more solar is expected. Run-of-river hydro, which dominates Nepal's fleet, produces least in the dry winter months when a Terai solar plant's daytime output is strongest, so the plant helps the dry-season daytime gap described in [[seasonal-mismatch]] and [[solar-hydro-complementarity]]. That help is limited: solar output ends at sunset, before the winter evening demand peak, and no generation series is published for this plant, so its actual dry-season contribution has not been measured here.

## Limitations & Controversies

**Capacity basis.** The registry does not say whether 'MW' and 'MWp' are AC or DC (its capacity basis is "source-reported-mw-ac-dc-unspecified"), and NEA lists installed capacity in kW. Both give the same figure, but neither confirms a DC rating.

**Tariff.** The DoED table does not publish the plant's tariff, and no plant-specific PPA tariff is published. The round-level tariff sources disagree slightly on the 2023 IPP round: [[solar-lcoe-crossover]] gives NPR 5.94 to 6.50 per kWh and [[data-solar-hydro-lcoe]] gives 6.40 to 6.50.

**Missing.** Generation, availability, evacuation substation (blank in the registry row) and land details.


## Related

- [[data-solar-fleet-inventory]]
- [[data-layer-solar-plants-nea-awards]]
- [[nea-solar]]
- [[solar-hydro-complementarity]]
- [[seasonal-mismatch]]
- [[solar-lcoe-crossover]]

<!-- generated:sources:start -->

## Sources

- [[doed-solar-power-plants-table|DoED Power Plants: Solar Table]]

<!-- generated:sources:end -->

<!-- generated:status:start -->

<details class="wiki-provenance">
<summary>Verification &amp; Registry Record — Operating · Solar</summary>

- **Solar record:** DoED Power Plants :: Solar table, updated Jan 9 2026; source [[doed-solar-power-plants-table]]; as of 2026-01-09; confidence high
- **Delivery check:** Listed as operating in the DoED source snapshot; no plant-output series is included.

</details>

<!-- generated:status:end -->
