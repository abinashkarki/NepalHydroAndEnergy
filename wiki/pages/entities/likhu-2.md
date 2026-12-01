---
title: Likhu -2
type: entity
created: 2026-04-20
updated: 2026-12-02
sources: [likhu-cascade-research-compilation, doed-hydropower-registry, nea-annual-report-fy2025-26]
tags: [project, operating, private-ipp, ramechhap, okhaldhunga, koshi]
images: []
generator: specs-refresh
page_quality: brief
---

# Likhu -2

## Summary

55 MW · operating · on the Likhu Khola · in Ramechhap and Okhaldhunga districts. Part of the **Likhu Cascade** (213 MW combined across 4 plants).

<!-- generated:status:start -->

## Status & Provenance

**Status:** Operating · **Plant class:** Hydro · operating

**Provenance**

- Project specs: DoED operating-plants register (snapshot 2026-07-02), record 146, COD 2080-04-15 BS; NEA FY 2025/26 Annual Report, appendix "Status of IPPs and NEA's Subsidiary Companies owned Power Projects (Operation)" p. 180; type, PPA tariff and lead bank from Likhu cascade research compilation (entity page); NEA appendix lists 52.465 MW; Sprint 2 (2026-11-25): gross head, discharge, 6.57 km HRT, surface powerhouse, Francis per Mogha Energy 'Likhu 2 Hydroelectric Project' page (via Likhu cascade research compilation); contracted energy 242.36 MU at 50.30% PLF for 52.465 MW from CARE Ratings Nepal, Global Hydropower Associate Ltd bank-facility rating revised (Mar 2025); ~78:22 D/E per CARE Nepal GHAL rating reaffirmed (Apr 2024); num_units=2 (1 x 44 MW + 1 x 11 MW vertical Francis, so unit_capacity_mw left blank): ANDRITZ Hydro (equipment supplier) Hydronews no. 37 (2023) https://www.andritz.com/hydro-en/hydronews/hn37/likhu-nepal; rated net head 229.53 m there, not stored (gross head already from the Mogha Energy figure); as of 2026-12-02
- DoED registry overlay: Operating record; DoED table updated 2026-07-02; exact name match (high confidence)

<!-- generated:status:end -->

<!-- generated:specs:start -->

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 55 MW |
| Status | Operating |
| DoED register | Operating record no. 146; commercial operation 2080-04-15 BS (about AD 2023) |
| Registry licence | Generation |
| River | Likhu Khola (eastern [[koshi-basin]]) |
| District | Solukhumbu |
| Province | Province No 1 |

<!-- generated:specs:end -->

<!-- generated:owner:start -->

### Ownership

- Owner / developer: Global Hydropower Associate Ltd

<!-- generated:owner:end -->

<!-- generated:grid:start -->

### Grid evacuation

| Substation | kV | Line / corridor | Basis | Source |
|---|---|---|---|---|
| New Khimti | — | New Khimti substation into the Khimti-Dhalkebar 220 kV line — [[khimti-dhalkebar-corridor]] | Stated in source | [[likhu-cascade-research-compilation]] (Key data extracted, Cascade bullet (all four plants share New Khimti evacuation)) |

_Connection points last checked 2026-12-02. Only connections stated in a cited source are shown._

<!-- generated:grid:end -->

## Specifications (CARE Nepal data)

| Parameter | Value |
|-----------|-------|
| Type | Run-of-river |
| COD | July 31, 2023 |
| Developer | Global Hydropower Associate Limited (GHAL) |
| Primary equity | MV Dugar Group + Mogha Energy DMCC (UAE) |
| Contracted energy | 242.37 GWh/yr |
| PPA tariff (wet / dry) | NPR 4.80 / NPR 8.40/kWh |
| Project cost | ~NPR 10,968–11,246 million (~NPR 204M/MW) |
| Debt / equity | ~78:22 |
| Lead financier | Machhapuchchhre Bank (MBL) — consortium of 6 banks |
| CARE Nepal rating | CARE-NP BBB- (Is) (March 2026) |

> [!note] **Registry status resolved (24 Nov 2026).** The specification table now follows the DoED
> operating-plants register (snapshot 2 July 2026), which lists this plant as operating. Older legacy
> registry fields carried it as under construction; that label is retired here.

## The Stranded Generation Case Study

Likhu-2 generated only **~146 GWh (60% of contracted energy)** in its first full
operating year (FY 2023/24). The COD was July 31, 2023 — two weeks into the fiscal
year — making FY 2023/24 a full operating year. At 60% of contracted energy,
Likhu-2 would appear in the bottom quartile of Nepal's private IPP generation
performance data, alongside projects genuinely failing due to [[q-design-discharge]]
optimism.

**This appearance is misleading.** CARE Ratings Nepal's analysis confirms that the
cause was not hydrology, not Q-design failure, and not a turbine defect. It was a
**grid evacuation bottleneck** at the NEA New Khimti substation.

The New Khimti substation — the single gateway connecting the Likhu basin to the
national grid via the Khimti–Dhalkebar 220 kV backbone — was equipped with a
single 100 MVA transformer when Likhu-2 commissioned. It had been sized to service
Upper Tamakoshi (456 MW). As the Likhu cascade plants (combined ~213 MW) came
online between 2021 and 2024, they saturated the node. When the substation cannot
step up and push power down the 220 kV line, a run-of-river plant has one option:
dump water. Likhu-2 effectively wasted 40% of viable contracted generation because
the state transmission infrastructure was not ready for the private generation it
had approved. See [[buildability]].

## The Recovery — Grid Fixed, Plant Proved

In late 2023, NEA installed a new **200 MVA auto-transformer** at New Khimti,
raising total substation capacity to 300 MVA. The result was immediate:

| Fiscal Year | Contracted (GWh) | Actual (GWh) | % of Contracted | Cause |
|---|---|---|---|---|
| FY 2023/24 | 242.37 | ~146 | **60%** | NEA substation bottleneck (stranded generation) |
| FY 2024/25 | 242.37 | ~221 | **91%** | Bottleneck resolved + favourable hydrology |

Source: CARE Ratings Nepal (March 2026 issuer rating disclosure for GHAL).

91% of contracted energy in a fully operational year places Likhu-2 among the
better-performing private IPPs in the sector — not an underperformer. The jump from
60% to 91% is not explained by improved hydrology (though that helped); it is
explained by whether the state had built the transmission infrastructure to receive
what the private plant was ready to generate.

This has a direct implication for how the [[q-design-discharge]] performance table
should read Likhu-2. The FY 2023/24 figure is not evidence of design-energy
overestimation. It is evidence of transmission planning failure.

## Financial Architecture

The Likhu-2 SPV (GHAL) was originally budgeted at NPR 9,313 million. A capacity
upgrade from 33.4 MW to 55 MW, combined with Interest During Construction, raised
the final cost to NPR 10,968–11,246 million (~NPR 204 million/MW). Financing:

- Debt: NPR 8,534 million (~78% of capital)
- Equity: ~22%
- Debt consortium led by **Machhapuchchhre Bank (MBL)**, with Mega Bank, Nepal
  SBI, Nepal Bangladesh Bank, Everest Bank, and Vibor Society Development Bank

The financial metrics in FY 2024/25 (post-recovery):

| Metric | Value |
|---|---|
| Overall gearing ratio | 3.60x |
| Total debt / Gross Cash Accruals | 19.51x (improved from 35.45x in FY 2023/24) |
| Interest coverage ratio | 1.66x |
| CARE Nepal rating (March 2026) | CARE-NP BBB- (Is) |

A 1.66x interest coverage ratio is thin but serviceable — typical for a highly
leveraged first-decade IPP when generation is near contracted levels. The main
ongoing risk is exposure to Nepal's floating interest rate environment: with
NPR 8.5 billion in variable-rate debt, base rate movements can quickly erode the
1.66x cushion.

## The Take-and-Pay Exposure

Approximately **25% of Likhu-2's contracted energy** is on "take-and-pay" terms —
NEA only purchases this tranche if the national grid requires it. During monsoon
season, when all domestic RoR projects peak simultaneously and export channels
to India are saturated, NEA actively curtails take-and-pay purchases. This
structural revenue leakage is a persistent risk on top of the leverage ratio.

Likhu-1 (the larger MV Dugar project upstream) has better terms: 80% take-or-pay,
20% take-and-pay.

## The Likhu Cascade

Likhu-2 is one of four projects in the Likhu cascade, all now fully operational:

| Project | MW | Developer | COD | Primary Equity |
|---|---|---|---|---|
| Likhu-1 | 77.0 | Pan Himalaya Energy Ltd | Apr 2024 | MV Dugar Group + Mogha Energy (UAE) |
| **Likhu-2** | **55.0** | **Global Hydropower Associate Ltd** | **Jul 2023** | **MV Dugar Group + Mogha Energy (UAE)** |
| Likhu-4 | 52.4 | Green Ventures Ltd | Nov 2021 | Triveni Group + Bhilwara Energy (India) |
| Likhu Khola A | 29.04 | Numbur Himalaya Hydropower Ltd | Feb 2022 | MV Dugar Group + Mogha Energy (UAE) |

Note: Butwal Power Company (BPC) has no equity stake in any cascade plant.
BPC's subsidiary HCEL provided engineering consultancy only.

The MV Dugar Group secured Foreign Direct Investment from **Mogha Energy DMCC**,
an energy investment firm based in the UAE. This FDI model — a Nepali conglomerate
pairing with foreign capital for a cluster of simultaneous projects — is a
structural development in Nepal's IPP financing beyond the traditional domestic
bank consortium.

All four plants share the New Khimti evacuation corridor. Following the 2023
transformer upgrade, NEA secured export approvals from India's Central Electricity
Authority (CEA) to wheel power from Likhu-4 and Likhu-2 across the
Dhalkebar–Muzaffarpur 400 kV interconnector into the Indian day-ahead market —
transforming the same corridor that caused stranded generation in 2023 into an
export pathway by 2024/25.

## Likhu-4 — A Different Story in the Same Cascade

Likhu-4 (52.4 MW, Green Ventures Ltd) was originally designed as a **120 MW
export-oriented** project, intended to wheel power directly to India. A dispute over
cross-border transmission wheeling charges caused GVL to abandon the export model
entirely — redesigning and downscaling to 52.4 MW for the domestic grid. The
project commissioned November 2021 but suffered a structural collapse of a
desanding basin wall on the eve of production testing (May 2021), publicly blamed
on the Indian civil contractor SSNR Projects. Green Ventures currently carries a
CARE-NP BB rating, constrained by high capital costs and the legacy of its
commissioning failures. See [[buildability]].

<!-- generated:timeline:start -->

## Performance / Timeline

### Timeline

| Date | Event | Status after | Source | Confidence |
|---|---|---|---|---|
| 2023-07-31 (BS 2080-04-15) | **Commercial operation of 55 MW Likhu-2** (operations) — CARE Ratings Nepal records commercial operation from 31 July 2023 (RCOD extended to the same date, preserving all tariff escalations). | operating | [CARE Ratings Nepal press release: Global Hydropower Associate Ltd (Mar 2025)](https://www.careratingsnepal.com/upload/CompanyFiles/PR/202503040327_Global_Hydropower_Associate_Limited_-_Bank_Facilities_Ratings_Revised.pdf) | high |

_Events last verified 2026-11-25._

<!-- generated:timeline:end -->

<!-- generated:blockers:start -->

## Blockers & Risks

| Category | Status | Blocked milestone | Detail | Last verified | Source |
|---|---|---|---|---|---|
| offtake | monitoring | Full offtake of contracted energy | About 25% of contracted energy (19.065 MW added in June 2022) is on take-and-pay terms, exposed to wet-season curtailment. | 2025-03-04 | [CARE Ratings Nepal press release: Global Hydropower Associate Ltd (Mar 2025)](https://www.careratingsnepal.com/upload/CompanyFiles/PR/202503040327_Global_Hydropower_Associate_Limited_-_Bank_Facilities_Ratings_Revised.pdf) |
| evacuation | resolved | Unconstrained evacuation | FY24 generation was ~60% of contracted energy partly due to transformer problems at NEA's New Khimti substation; performance rose to 93.74% in H1FY25 after the transformer upgrade. | 2025-03-04 | [CARE Ratings Nepal press release: Global Hydropower Associate Ltd (Mar 2025)](https://www.careratingsnepal.com/upload/CompanyFiles/PR/202503040327_Global_Hydropower_Associate_Limited_-_Bank_Facilities_Ratings_Revised.pdf) |

<!-- generated:blockers:end -->

## Limitations & Controversies

**Grid evacuation bottleneck.** Likhu-2 generated only ~60% of contracted energy in FY 2023/24 because the New Khimti substation transformer was undersized (100 MVA) for the cascade load. This is a state transmission planning failure, not a project failure — but the revenue loss fell entirely on the private developer.

**Take-and-pay exposure.** ~25% of contracted energy is on take-and-pay terms, exposed to NEA curtailment during monsoon peaks when export channels are saturated. This structural revenue leakage persists even after the transformer upgrade.

**Thin interest coverage.** A 1.66x interest coverage ratio is serviceable but vulnerable to Nepal's floating interest rate environment. With NPR 8.5 billion in variable-rate debt, base rate movements can quickly erode the cushion.

**Single-corridor dependency.** All four Likhu cascade plants share the New Khimti → Khimti–Dhalkebar 220 kV evacuation route. A single substation or line failure returns all four plants to stranded-generation status.

## Related

- [[buildability]] — transmission planning failure as a structural IPP risk
- [[q-design-discharge]] — why Likhu-2's 60% PLF in FY23/24 should not be read as design-energy failure
- [[ad-penalties]] — take-and-pay curtailment risk and the AD penalty interaction
- [[ppa-pricing]] — the wet/dry tariff structure and its effect on Likhu-2's revenue profile
- [[koshi-basin]] — the Likhu Khola drains to the Sun Koshi
- [[upper-tamakoshi]] — the 456 MW plant that shared the New Khimti bottleneck

<!-- generated:sources:start -->

## Sources

- [[likhu-cascade-research-compilation|Likhu Cascade Research Compilation]]
- [[doed-hydropower-registry|DoED Hydropower Registry Tables (July 2026 Snapshot)]]
- [[nea-annual-report-fy2025-26|NEA Annual Report FY 2025/26]]

<!-- generated:sources:end -->
