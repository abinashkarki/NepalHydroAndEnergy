---
title: Grid Route Confidence (Transmission Lines and Substations)
type: data
created: 2026-12-08
updated: 2026-12-08
reviewed: 2026-12-08
review_due: 2027-03-08
sources: [rpgcl-nepal-transmission-network-map-2021, nea-annual-report-fy2025-26, nea-annual-report-fy2024-25, nea-transmission-annual-book-2077, nea-kabeli-corridor-iee, nea-marsyangdi-corridor-rap-manang-udipur-2021, nea-marsyangdi-corridor-rap-udipur-bharatpur-2021, mca-nepal-transmission-construction-reports-2025-26, wb-nietttp-hdd-vcdp-2016]
tags: [transmission, substations, grid, geometry, route-confidence, csv]
excerpt: How well public sources establish the route of 21 Nepali transmission lines and the location of their substations, graded from surveyed alignment to conceptual, with the basis and source for each.
caveat: Grades describe how well the published record fixes a route, not the quality of the line itself. No line here is mapped from tower coordinates, which NEA does not publish.
maturity: working-page
page_quality: record
---

# Grid Route Confidence (Transmission Lines and Substations)

## Summary

[grid_route_confidence.csv](../../../data/grid_route_confidence.csv) grades 21 transmission lines, interconnections and substations by how precisely public sources fix where they run. Each of its 26 rows gives a grade, a one-sentence basis, how the map geometry was drawn, and the source and locator. A second row appears where status or length rests on a different source from the route.

## What This Shows

| Grade | Meaning | Assets |
|---|---|---:|
| Surveyed alignment | Traced from a published alignment survey or official GIS | 0 |
| Official schematic | Path follows a national network-map vector or at least three waypoints from an official figure; endpoints exact, path approximate | 10 |
| Endpoint-only | Only the end substations are fixed; the line between them is straight or narrative | 6 |
| Conceptual | Planned line or programme with no published alignment | 2 |
| Location approximate | Substation placed to within about 1 km to a few km | 3 |

> [!finding]
> Alignment-grade documents exist for several corridors (MCA-Nepal Annex D-1 maps, the Marsyangdi Corridor RAP angle-point tables, the Kabeli IEE alignment sheets), but none has been digitised. Lines that cite them are drawn with only 4–6 points, so they show the corridor and endpoints, not the alignment.

> [!finding]
> Where a line follows a vector from RPGCL's November 2021 national network map (the western 132 kV backbone, Chameliya–Attariya, Dana–Kushma–New Butwal and Hetauda–New Bharatpur), its traced length agrees with NEA's route-km to within about 1–3.3% ([[rpgcl-nepal-transmission-network-map-2021]]).

## Coverage / Method

- Grades were assigned from the number of vertices in the drawn geometry and the document behind it: an official map vector or a polyline with at least three intermediate waypoints from an official figure counts as official schematic; two to four vertices or narrative alone counts as endpoint-only.
- Lengths were compared against NEA route-km (circuit-km divided by circuits where needed) and against RAP/IEE totals.
- Status and length facts found during the review were also written to the corridor and substation spec tables.

## Caveats

- The New Bharatpur–Bardaghat route cites an NEA social impact assessment that is no longer online; that section is graded endpoint-only.
- The document behind the Hetauda–Dhalkebar–Inaruwa trace is NEA's 2016 Vulnerable Community Development Plan ([[wb-nietttp-hdd-vcdp-2016]]), not the 2021 resettlement action plan described in [[world-bank-hddi-rap]].
- PDF page numbers in the locators are PDF indices, which can differ from printed page numbers.

## Related

- [[transmission-and-cross-border-trade]]
- [[data-layer-transmission-corridors-curated]]
- [[data-layer-transmission-connected-traced-network]]
- [[data-nea-grid-infrastructure-fy2025-26]]
