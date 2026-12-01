---
title: Chera-1
type: entity
created: 2026-05-06
updated: 2026-12-02
sources: [jica-ipsdp-main-report-vol2, moewri-ipsdp-exec-summary-2025, jica-storage-master-plan-vol2, doed-hydropower-registry]
tags: [project, storage, karnali]
images: []
generator: specs-refresh
page_quality: analysis
---

# Chera-1

## Summary

**Chera-1 is a 149 MW JICA storage candidate in the Jajarkot area that the IPSDP has moved to its cancelled list, with the weakest storage per MW of the nine sites and the densest resettlement.** The 2014 design returns 120.6 GWh in the dry season (21.4% of annual energy) at about USD 4.8 million per dry GWh and displaces 566 households from a 4.0 km2 reservoir. JICA's 2018 survey said it should be reconsidered because of another downstream project; the IPSDP has not revived it, and it is not on the MoEWRI milestone ladder.

<!-- generated:status:start -->

## Status & Provenance

**Status:** Survey / study · **Plant class:** Storage · candidate

**Provenance**

- Project specs: JICA Storage Master Plan Vol 2, Salient Features (W-02, p.10-113); river system: Chera Khola, Jajarkot, Karnali-Bheri system (DoED Chera 1 Storage HPP record; IPSDP vol2 Annex 6 Bheri 4 remark), downstream system Ghaghara, not Rapti; as of 2026-12-02

<!-- generated:status:end -->

### Where the project stands

Chera-1 is a government study record, not a licensed project. The DoED registry (snapshot 2026-07-02) lists "Chera 1 Storage HPP" at 176 MW under study by government and has no survey or generation licence for it; private applications on the same river are small run-of-river schemes (29 MW and 14.9 MW), all in the cancelled-applications list ([[doed-hydropower-registry]]).

| Date | Event | Source |
|---|---|---|
| 2002 | NEA update of its storage identification study is the design basis for the site | [[jica-storage-master-plan-vol2]] Table 10.2.1.1-4 |
| 2014-02 | JICA/NEA master plan lists Chera-1 among ten promising projects; MP2014 base case commissioning 2031/32, high case 2029/30 | [[jica-ipsdp-main-report-vol2]] Table 4.1-2 |
| 2018 | JICA data-collection survey: progress C and risk C, "to be reconsidered because of other downstream project" | [[jica-ipsdp-main-report-vol2]] Table 4.1-4 |
| 2024 | IPSDP section 4.1.6 places Chera-1 on the list of cancelled projects; Annex 6 says Bheri 4 was "considering combining with Chera-1" | [[jica-ipsdp-main-report-vol2]] |

The milestone register carries 2031/32 as the original target and no current target. There is no ladder window.

<!-- generated:specs:start -->

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 149 MW |
| Category | jica promising storage |
| Basin | Karnali ([[karnali-basin]]) |
| Annual energy | 563.2 GWh |
| Dry-season energy | 120.6 GWh |
| Dry share | 21.4% |
| Total storage | 254.9 MCM |
| Effective storage | 141.1 MCM |

<!-- generated:specs:end -->

### Basis of the figures above

These are the JICA/NEA 2014 salient features (Table 10.2.1.1-3): dam height 186 m, gross head 220 m, design discharge 80.5 m3/s, 809 km2 catchment, and a unit generation cost of 10.2 US cents per kWh. DoED carries the site at 176 MW against 148.7 MW in JICA's design ([[jica-storage-master-plan-vol2]]).

## Performance / Timeline

### Cost estimates

One estimate exists: **USD 576.9 million** at 2014 prices for 148.7 MW (about USD 3.88 million per MW), with an EIRR of 12.6% and an FIRR of 17.8% ([[jica-storage-master-plan-vol2]]; `data/project_cost_revisions.csv`). No later estimate exists, and none is likely while the site is on the cancelled list.

## Blockers & Risks

- **Cancelled by the planning study.** The IPSDP moved the project to its cancelled list without giving a project-specific reason in the text held.
- **Downstream project.** JICA's 2018 remark ties its reconsideration to another downstream project. Annex 6 says Bheri 4 was considering combining with Chera-1, but does not say that is the downstream project. [[bheri-4]]'s survey licence is itself listed as cancelled in the July 2026 registry.
- **Resettlement density.** The 566 households on a 4.0 km2 reservoir give about 141 households per km2 (computed here), the highest of the ten sites; Sun Koshi No.3 is about 53 and Naumure about 23.

## Significance

### Position in the shortlist

Among the nine JICA sites scored on the same basis ([[storage-shortlist-compared]]):

| Measure | Chera-1 | Rank among nine sites |
|---|---|---|
| Dry-season energy | 120.6 GWh | 7th |
| Dry share of annual energy | 21.4% | 6th |
| Effective storage per MW | 0.95 MCM | 8th |
| Cost per dry GWh | USD 4.78 million | 5th |
| Households displaced | 566 | 7th |
| Reservoir area | 4.0 km2 | 1st (smallest) |

It is a small plant on every measure and holds the least water per MW after Nalsyau Gad; the difference is that Nalsyau Gad's 649 m head converts that water into a 41% dry share, while Chera-1's 220 m head does not. It has no strength that offsets its resettlement density and its dependence on another project.

### What would change the decision

1. **The downstream project.** If a downstream scheme on the Bheri system is built or relicensed in a way that either needs Chera-1's regulation or drowns its tailwater, the case for Chera-1 changes in either direction. The one candidate named in the sources, Bheri 4, has a cancelled survey licence.
2. **A combined design.** An integrated study that values the regulated flow to downstream plants would count a benefit the standalone figures omit; the repo has no downstream-regulation estimate for any Nepali cascade.
3. **Resettlement.** A site survey that finds fewer than the 566 households in the 2014 desk estimate would remove its worst feature.
4. **A sponsor.** No developer or licence exists. Without one the IPSDP's cancelled status stands.

## Limitations & Controversies

- **Old design basis.** The 2014 figures rest on a 2002 desk study; resettlement and reservoir area are desk estimates.
- **Two capacities.** JICA's 148.7 MW and DoED's 176 MW are not reconciled.
- **Reason for cancellation not stated.** The IPSDP text held gives the status but not the analysis behind it.
- **Basin.** The page places the site in the Karnali (Bheri) system, from the IPSDP's Bheri 4 remark and the registry coordinates in Jajarkot; the storage comparison table lists a Rapti-Ghaghara downstream system for it.
- **Map marker.** The marker is a river-aligned reference, not a dam axis.

## Related

- [[storage-shortlist-compared]]: the nine JICA sites side by side
- [[karnali-basin]]
- [[bheri-4]]
- [[nalsyau-gad]]: the best-ranked JICA site
- [[storage-deficit]]
- [[firm-power]]
- [[data-layer-storage-shortlist]]

<!-- generated:sources:start -->

## Sources

- [[jica-ipsdp-main-report-vol2|JICA IPSDP Final Report Annexes (Vol. 2)]]
- [[moewri-ipsdp-exec-summary-2025|MoEWRI IPSDP Executive Summary]]
- [[jica-storage-master-plan-vol2|JICA/NEA Nationwide Master Plan Study on Storage-type Hydroelectric Power Development (Vol. 2)]]
- [[doed-hydropower-registry|DoED Hydropower Registry Tables (July 2026 Snapshot)]]

<!-- generated:sources:end -->
