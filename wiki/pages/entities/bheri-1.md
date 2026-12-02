---
title: Bheri-1 HEP
type: entity
created: 2026-04-20
updated: 2026-12-02
sources: [moewri-ipsdp-exec-summary-2025, doed-hydropower-registry]
tags: [project, top-capacity, survey, karnali, rukum_w]
images: []
generator: manual
page_quality: brief
---

# Bheri-1 HEP

## Summary

**Bheri-1 HEP is a survey-stage project on the Bheri in Rukum West whose capacity is disputed: the map carries 440 MW, while the DoED generation-licence application is for 270 MW.** The developer is Gezhouba Group Power Investment Nepal Pvt. Ltd. The wiki treats it as a capacity-ranking and basin-context marker, not a near-term project; the IPSDP places it in the 2036-2040 window.

## Status & Provenance

The DoED registry snapshot of 2 July 2026 carries record 8997, a generation-licence application for 270 MW by Gezhouba Group Power Investment Nepal. The 440 MW figure is the legacy Naxa map value; the repo's capacity decision keeps both and publishes them as a dual value ([[doed-hydropower-registry]]).

<!-- generated:status:start -->

### Data (generated)

**Status:** Survey / study · **Plant class:** Hydro · pipeline

**Provenance**

- Project specs: DoED hydropower registry snapshot 2026-07-02 (doed-hydropower-registry), generation-licence application rec 8997 (270 MW, Gezhouba Group Power Investment Nepal); capacity_mw follows the DoED record under the capacity-authority convention (data/capacity_authority_decisions.csv, publish_dual_value); the legacy Naxa map value of 440 MW is retained on the map and shown as the legacy map capacity; no source explains the difference; as of 2026-12-02
- DoED registry overlay: Generation-licence application; DoED table updated 2026-07-02; exact name match (high confidence)

<!-- generated:status:end -->

<!-- generated:specs:start -->

## Specifications

| Parameter | Value |
|-----------|-------|
| Capacity | 270 MW |
| Legacy map capacity | 440 MW (Naxa registry snapshot, retained on the map; superseded here by the curated project-specs value; current DoED record 270 MW) |
| Status | Survey / study |
| Registry licence | Survey |
| River | Bheri ([[karnali-basin]]) |
| District | Rukum_W |
| Province | Karnali Pradesh |
| Promoter | Gezhouba Group Power Investment Nepal Pvt. Ltd. |

<!-- generated:specs:end -->

<!-- generated:owner:start -->

### Ownership

- Owner / developer: Gezhouba Group Power Investment Nepal Pvt. Ltd.

<!-- generated:owner:end -->

## Performance / Timeline

No rows exist for Bheri-1 in `data/project_milestones.csv`, `data/project_cost_revisions.csv`, `data/project_events.csv` or `data/project_blockers.csv`, so there is no schedule or cost history. The only dated reference is the IPSDP 2036-2040 planning window, shared with Betan Karnali, Mugu Karnali STO, [[tamakoshi-3]] and other later-stage projects ([[moewri-ipsdp-exec-summary-2025]]).

| Question | Current read |
|----------|--------------|
| Is it operating or under construction? | No evidence in the current wiki source set. |
| Is there a confirmed construction start? | Not found in the sources used here. |
| Is there a planning window? | IPSDP groups Bheri-1 in 2036-2040. |

## Blockers & Risks

The open questions are basic: design maturity, sponsor status, licence status, grid evacuation, environmental and social impact, and offtake. None is documented in the evidence set, and no evacuation plan is recorded.

## Significance

Bheri-1 matters as a capacity-ranking marker, not because the evidence shows it is near construction. Its analytical role is to keep the Bheri sub-basin visible inside the larger Karnali discussion: the top-10 layer is otherwise dominated by Karnali mainstem, Arun/Koshi and Tama Koshi projects, and Bheri-1 is the large Bheri-side entry.

It also tests [[claim-mw-not-equal-value]]. A 440 MW marker can look decisive on a map, but the sourced application is for 270 MW, and the useful question is whether the project has a credible development path, transmission route, financing and offtake. The evidence is much stronger on registry identity than on those delivery steps.

## Limitations & Controversies

**Capacity conflict.** 440 MW (legacy map and top-10 layer) against 270 MW (DoED application 8997). Following the capacity-authority convention, the project specs and the table above use the DoED 270 MW and list 440 MW as the legacy map capacity. The gap is logged in `data/capacity_authority_decisions.csv` and `data/electricity_system_data_gaps.csv`; no source here explains it.

**Location.** The top-10 layer labels Bheri-1 a low-confidence registry reference, even though the point sits close to the mapped Bheri reach. It shows that a large Bheri candidate exists in the inventory, not where the works would be.

**Delivery.** Until design maturity, sponsor status, licence status, evacuation, impact assessment and offtake are documented, treat Bheri-1 as a later-horizon planning candidate. The map data comes from the Naxa / DoED-linked public hydropower dataset.

## Related

- [[karnali-basin]]
- [[buildability]]
- [[claim-mw-not-equal-value]]
- [[tamakoshi-3]]
- [[data-ipsdp-milestone-ladder-2022-2040]]
- [[data-layer-top-10-capacity-projects]]

## Sources

- [[moewri-ipsdp-exec-summary-2025]]
- [[doed-hydropower-registry]]
