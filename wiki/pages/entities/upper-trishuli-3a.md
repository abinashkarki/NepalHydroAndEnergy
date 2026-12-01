---
title: Upper Trishuli 3A
type: entity
created: 2026-04-20
updated: 2026-12-02
sources: [nea-transmission-annual-book-2077, nea-annual-report-fy2024-25, kathmandupost-bhotekoshi-flood-tunnel-rescues-2026, doed-hydropower-registry, nea-annual-report-fy2025-26, kathmandupost-bhotekoshi-flood-hydropower-damage-2026]
tags: [project, operating, gandaki, rasuwa, nuwakot]
images:
  - src: upper-trishuli-3a/nea2077-p002-img01.png
    caption: "Inauguration of Upper Trisuli 3A Hydroelectric Project"
    credit: "Nepal Electricity Authority, A Year in Review FY 2019/20 (B.S. 2077)"
    license: gov-permissive
    source_url: "../../../data/raw/corridor_tracing/nea/nea_transmission_annual_book_2077.pdf"
  - src: upper-trishuli-3a/nea2077-p028-img01.png
    caption: "Excitation Floor"
    credit: "Nepal Electricity Authority, A Year in Review FY 2019/20 (B.S. 2077)"
    license: gov-permissive
    source_url: "../../../data/raw/corridor_tracing/nea/nea_transmission_annual_book_2077.pdf"
generator: specs-refresh
page_quality: brief
---

# Upper Trishuli 3A

## Summary

Upper Trishuli 3A is a 60 MW operating NEA run-of-river plant on the Trishuli, with NEA generation data showing performance below its high design-energy assumption.

<figure class="wiki-inline-figure">
  <img src="../assets/images/upper-trishuli-3a/nea2425-p023-img01.png" alt="Lifting of upper bracket during overhauling">
  <figcaption>Lifting of upper bracket during overhauling</figcaption>
</figure>

60 MW · operating · on the Trishuli · in Rasuwa and Nuwakot districts.

<!-- generated:status:start -->

## Status & Provenance

**Status:** Operating · **Plant class:** Hydro · operating

**Provenance**

- Project specs: DoED operating-plants register (snapshot 2026-07-02), record 43, COD 2076-05-13 BS; NEA FY 2025/26 Annual Report, Generation Directorate "Summary of NEA Owned Power Plants" appendix p. 178 (type, gross head, design generation, runner, year); 2 x 30 MW units per entity page; affected by the 26 Aug 2026 Bhotekoshi flood (Kathmandu Post, 30 Aug 2026), post-flood output not verified; design_discharge_m3s=nea-annual-report-fy2025-26 PDF p.187 (NEA power-station salient table): 25.5 m3/s per unit x 2 units; as of 2026-12-01
- DoED registry overlay: Operating record; DoED table updated 2026-07-02; exact name match (high confidence)

<!-- generated:status:end -->

<!-- generated:specs:start -->

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 60 MW |
| Status | Operating |
| DoED register | Operating record no. 43; commercial operation 2076-05-13 BS (about AD 2019) |
| Registry licence | Generation |
| River | Trishuli ([[gandaki-basin]]) |
| District | Rasuwa |
| Province | Bagmati Pradesh |

<!-- generated:specs:end -->

<!-- generated:owner:start -->

### Ownership

- Owner / developer: [[nea|Nepal Electricity Authority]]

Other plants owned by this company:

- [[tamor-storage]] — 200 MW, survey / study
- [[kali-gandaki-a]] — 144 MW, operating
- [[madhya-marsyangdi]] — 70 MW, operating
- [[marsyangdi]] — 69 MW, operating
- [[kulekhani-i]] — 60 MW, operating
- [[kulekhani-ii]] — 32 MW, operating
- [[chameliya-hydropower]] — 30 MW, operating
- [[trishuli]] — 24 MW, operating
- [[devighat]] — 15 MW, operating
- [[gandak]] — 15 MW, operating
- [[modi-khola-nea]] — 14.8 MW, operating
- [[kulekhani-iii]] — 14 MW, operating
- [[sunkoshi-nea]] — 10.05 MW, operating
- [[puwa-khola]] — 6.2 MW, operating
- [[chatara]] — 3.2 MW, operating
- [[panauti]] — 2.4 MW, operating
- [[seti-pokhara]] — 1.5 MW, operating
- [[fewa]] — 1 MW, operating
- [[sundarijal]] — 0.97 MW, operating

<!-- generated:owner:end -->

<!-- generated:grid:start -->

### Grid evacuation

| Substation | kV | Line / corridor | Basis | Source |
|---|---|---|---|---|
| Trishuli 3B Hub | 132 | Trishuli 3A-Trishuli 3B Hub, double circuit, 6 km | Stated in source | [[nea-annual-report-fy2025-26]] (Appendix, Existing High Voltage Transmission Lines, 132 kV list no. 43, printed p.198) |

_Connection points last checked 2026-12-02. Only connections stated in a cited source are shown._

<!-- generated:grid:end -->

## Specifications (NEA FY 2081/82)

Upper Trishuli 3A is NEA's **second-largest plant by annual design energy**
(489.76 GWh) despite only 60 MW of installed capacity — a reflection of the
Trishuli River's high and relatively stable discharge. Two 30 MW vertical
Francis units operate at 70% probability of exceedance as a pure run-of-river
plant (not peaking RoR — it runs on whatever the river provides).

| Parameter | Value |
|-----------|-------|
| Type | Run-of-river (ROR) |
| Units | 2 × 30 MW Francis |
| PE design basis | 70% POE |
| Design generation | 489.76 GWh/yr |
| FY 2081/82 generation | 356 GWh |
| FY 2081/82 vs design | 72.7% |
| FY 2081/82 vs target | 78% |
| Year-over-year change | −17% |
| Cumulative lifetime generation | 2,391.5 GWh |
| Districts | Rasuwa and Nuwakot, Bagmati Province |

> [!note] **Registry status resolved (24 Nov 2026).** The specification table now follows the DoED
> operating-plants register (snapshot 2 July 2026), which lists this plant as operating. Older legacy
> registry fields carried it as under construction; that label is retired here. NEA's FY 2024/25
> report already covered it as an operating station with multi-year generation data.

For the first time in FY 2081/82, NEA's in-house maintenance team
overhauled both Units 1 and 2 — a significant operational milestone
that included repairs to draft tube gates, inlet valves, and head covers.
Radial gates received major maintenance with seal, plate, and rail bar
replacements. SCADA systems and communication links were restored with
sensor and PLC upgrades, and pre-monsoon civil works included concrete
repairs and gabion spur construction near the tailrace.

## The 73% Problem — Why Design Energy Fails Here

At **72.7% of design generation**, Upper Trishuli 3A has the lowest
design-performance ratio in NEA's large-plant fleet alongside Chameliya
(77.3%). Compare:

| Plant | MW | % of Design (FY 2081/82) | Type |
|---|---|---|---|
| Middle Marsyangdi | 70 | **107.6%** | PROR, glacier-fed |
| Kali Gandaki A | 144 | 102.5% | PROR with pondage |
| Marsyangdi | 69 | 97.0% | PROR |
| Chameliya | 30 | 77.3% | PROR, major construction failure |
| **Upper Trishuli 3A** | **60** | **72.7%** | **ROR, high-design-energy** |

The 489.76 GWh design figure is aggressive for a 60 MW plant — it implies
a plant load factor of ~93%, which would place it among the highest PLFs
in the global hydro fleet. At 356 GWh actual, the PLF is ~68% — still
respectable for a RoR plant but dramatically below the design assumption.

This is the [[q-design-discharge]] problem at NEA scale. A plant built
on 70% POE hydrology with a 93% PLF design has almost no margin for
actual seasonal variability. The 17% year-over-year decline (FY 2080/81
to 2081/82) suggests the hydrology assumption was tested and failed.

## The Flood Event — Climate-Resilience in Real Time

On the morning of **2081/03/24 at approximately 4:30 AM**, a sudden flood
caused by intense rainfall in the upper catchment sent uncontrolled water
and debris into the dam premises. Because there was no early warning
system, several key structures were affected before operators could
respond.

**Damage summary:**
- Diversion Radial Gate-1: ~1.5 m of lower gate skin plate detached;
  control panel and hydraulic unit submerged
- Gates 2, 3, and 4: structurally intact but currently inoperative due
  to damaged hydraulic systems
- Gate-2's pressure unit submerged; Gate-3's hydraulic cylinder broken
- Stoplog gantry crane and lifting mechanism damaged
- Control building, piers, staff quarters, and operating platforms
  impacted by debris and silt deposition
- Gate operating panels, motors, and sensors submerged

No human casualties were reported. But the event is a real-world test of
what Nepal's RoR fleet faces as rainfall intensity increases in the
Himalayan catchment. The missing early warning system — flagged in the
NEA's own incident report — is the operational gap that climate-resilient
design would need to close across the fleet. See [[glof-risk]] and
[[buildability]] for the broader infrastructure-resilience context.

### August 2026 — workers trapped in the underground powerhouse

The 26 August 2026 Bhote Koshi avalanche flood hit the plant again, this
time far more severely: the Ministry of Energy described a special
operation to reach the underground powerhouse after the cable-tunnel
entrance was buried, with NEA's acting managing director citing 40–45
people unaccounted and the Army drilling through debris with technical
teams. See [[kathmandupost-bhotekoshi-flood-tunnel-rescues-2026]] and
[[bhotekoshi-trishuli-flood-2026]]. The contrast with the 2025 event is
instructive: headworks damage alone left operators able to respond, while
a burial event severs the access path that rescue — and recovery — depend
on.

<!-- generated:performance:start -->

## Performance / Timeline

### Performance

| Fiscal year | Design (GWh) | Delivered (GWh) | % of design | Implied PLF | Source |
|---|---|---|---|---|---|
| FY 2018/19 | 489.76 | 16.19 | 3.3% | 3.1% | [[nea-annual-report-fy2020-21]] |
| FY 2019/20 | 489.76 | 407.55 | 83.2% | 77.5% | [[nea-annual-report-fy2020-21]] |
| FY 2020/21 | 489.76 | 314.77 | 64.3% | 59.9% | [[nea-annual-report-fy2020-21]] |
| FY 2021/22 | 489.76 | 172.75 | 35.3% | 32.9% | [[nea-annual-report-fy2023-24]] |
| FY 2022/23 | 489.76 | 437.12 | 89.3% | 83.2% | [[nea-annual-report-fy2023-24]] |
| FY 2023/24 | 489.76 | 427.06 | 87.2% | 81.3% | [[nea-annual-report-fy2023-24]] |
| FY 2024/25 | 489.8† | 355.97 | 72.7% | 67.7% | [[nea-annual-report-fy2024-25]] |
| FY 2025/26 | 489.76 | 391.9 | 80.0% | 74.6% | [[nea-annual-report-fy2025-26]] |

- † Design energy taken from the project specs table, not the source row.
- Locators: FY 2018/19: PDF p.44 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2075/76; design generation column same row · FY 2019/20: PDF p.44 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2076/77; design generation column same row · FY 2020/21: PDF p.44 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2077/78; design generation column same row · FY 2021/22: PDF p.200 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2078/79; design generation column same row · FY 2022/23: PDF p.200 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2079/80; design generation column same row · FY 2023/24: PDF p.200 Generation Directorate 'Generation Related Statistics and Performance Factors' table, Actual Generation (MWh) FY 2080/81; design generation column same row · FY 2024/25: PDF p.155 Generation Directorate monthly energy generation table (Total Actual, MWh); capacity p.154 · FY 2025/26: PDF p.186 Generation Directorate monthly energy generation table (Total Actual, MWh); capacity p.185; design generation plant fact-sheet p.26

<!-- generated:performance:end -->

<!-- generated:hazards:start -->

## Blockers & Risks

### Hazard exposure

| Date | Hazard | Impact | Confidence | Source |
|---|---|---|---|---|
| 2026-11-25 (BS 2083-08-09) | GLOF lake upstream (downstream on the river network; derived, HydroRIVERS) | ICIMOD-listed potentially dangerous lake GL085630E28162N (Gandaki/Trishuli, rank I); indicative river-network proximity, not a flood-routing result | high | [[icimod-glacial-lake-inventory-2020]] |
| 2026-08-30 (BS 2083-05-14) | Flood (Aug 2026 register) | **severe** — Ministry of Energy: special operation under way to reach underground powerhouse; cable tunnel entrance buried; Army and technical teams excavating with heavy equipment. | confirmed_official | [[kathmandupost-bhotekoshi-flood-tunnel-rescues-2026]] |

_Sources: the 2026 flood impact register and the infrastructure hazard register. Glacial-lake links are derived by tracing the river network downstream of each ICIMOD-listed lake (HydroRIVERS, 150 km) and are indicative only._

<!-- generated:hazards:end -->

## Significance — NEA's Highest-Design-Energy RoR Asset

Upper Trishuli 3A's design energy (489.76 GWh from 60 MW) reflects
what the Trishuli River basin can deliver: reliable, year-round baseflow
from a catchment that drains the Langtang-Helambu massif. At 356 GWh
actual, it still delivers more energy per MW than any other NEA RoR
plant — a function of basin hydrology, not engineering superiority.

But the plant also shows that no RoR asset, regardless of basin
quality, can guarantee its design energy. The 489.76 GWh target is the
high-end assumption; 356 GWh is reality. The gap between them is the
structural reason Nepal's RoR-heavy fleet cannot close the
[[seasonal-mismatch]] without storage — even in its best basins.

## Limitations & Controversies

The page corrects stale registry status using NEA operating data, but its analysis is still bounded by the FY 2024/25 annual-report snapshot and does not include a full hydrology series, post-flood recovery data, or independent engineering review of the early-warning gap.

## Related

- [[q-design-discharge]] — why 72.7% of design is a structural signal
- [[seasonal-mismatch]] — the system problem even a well-sited RoR cannot fix
- [[buildability]] — how flood events test infrastructure resilience
- [[glof-risk]] — the broader hazard context for Himalayan RoR headworks
- [[gandaki-basin]] — basin context; the Trishuli feeds the Narayani
- [[run-of-river-hydropower]]

<!-- generated:sources:start -->

## Sources

- [[nea-transmission-annual-book-2077|NEA Transmission Annual Book 2077]]
- [[nea-annual-report-fy2024-25|NEA Annual Report FY 2024/25]]
- [[kathmandupost-bhotekoshi-flood-tunnel-rescues-2026|Kathmandu Post — Hundreds feared trapped in hydropower tunnels after Bhotekoshi flood (2026)]]
- [[doed-hydropower-registry|DoED Hydropower Registry Tables (July 2026 Snapshot)]]
- [[nea-annual-report-fy2025-26|NEA Annual Report FY 2025/26]]
- [[kathmandupost-bhotekoshi-flood-hydropower-damage-2026|Kathmandu Post — Flood damage to Nepal's hydropower sector could run into billions (2026)]]

<!-- generated:sources:end -->
