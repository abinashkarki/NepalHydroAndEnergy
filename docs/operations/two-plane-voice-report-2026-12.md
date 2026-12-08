# Report: Two-Plane Voice Cleanup and Data Intake (Dec 2026)

**Date:** 2026-12-08 · **Plan:** [`two-plane-voice-plan-2026-12.md`](two-plane-voice-plan-2026-12.md) · **Branch:** `feat/two-plane-voice` (PR A: foundation and tooling; PR B: data and content, stacked on PR A)

## Outcome

- Voice findings went from 0 tracked to **441 tracked and 441 resolved**. The linter was widened twice during the pass, so this is more than the original 142. `validate_voice_hygiene()` now **fails the build**.
- `make release-check` passes: 320 Python tests, plant blocks current on 159 pages, static site current (540 files), dataset catalog current (65 datasets), page-quality check with 0 over-declared.
- **New data**:
  - `river_geography_facts.csv` (104 rows)
  - `grid_route_confidence.csv` (26 rows)
  - +39 rows in `infrastructure_hazard_events.csv` (now 52, from 1993 to 2026)
  - status, length and financing updates to 15 `corridor_specs.csv` rows and 6 substations
  - Betan Karnali status set from the DoED register
- **New pages**: 27 source pages and 2 data pages (`data-river-geography-facts`, `data-grid-route-confidence`).

## Factual corrections found by sourcing (not just voice)

| Page(s) | Was | Now (source) |
|---|---|---|
| upper-bhotekoshi | "operating continuously since 2001" (exemplar draft) | Shut by the 2015 earthquake until 23 Dec 2019; the 2014 Jure landslide and 2016 flood are documented (2015 PDNA, press) |
| kulekhani-cascade | "operated continuously for over 40 years" | Documented 1993 flood halt (JICA 2002 evaluation) |
| betan-karnali | "DoED registry still carries 688 MW" | DoED register: 439 MW generation licence issued 2082-03-15 BS; 688 MW is legacy map data |
| madhya-bhotekoshi, rasuwagadhi, flood synthesis, upper-bhotekoshi | "about 60 km" east/west between the two Bhote Koshi valleys | About 65 km, Sindhupalchok south-east of Rasuwa (derived from DoED registry coordinates) |
| chilime-trishuli line | 36 km (circuit-km / 2) | 28 km (20 km double + 8 km four-circuit) |
| kabeli-132 / damak-godak-phidim | whole corridor "under construction" | Main line operating 2015–2019; two extensions under construction |
| dhungesangu-basantapur, kohalpur-surkhet, tingla, modi-lekhnath, nawalpur, purbi-chitwan | under construction / planned | Operating (NEA FY 2024/25–2025/26) |
| mca-central-400 | "partial energisation 2025", "~US$500M" | No energisation; US$399.3M transmission project, ground-breaking 10 Jun 2026 |
| hydro-geopolitics, ganges-contribution, downstream-river-geopolitics | "40–45% of mean annual flow" stated as fact | World Bank: ~70% of low flows; the 40–45% annual share is unsupported by the opened sources |
| super-madi | body still said "under construction" | Operating since 10 April 2023 (DoED) |
| storage-shortlist-compared | "seventeen" plants | 18 (matches the CSV) |

## Tooling changes

- **Linter**: reports every match with line numbers. It checks body-level "this/the page/wiki/marker" and "the repo", changelog phrasing (`earlier version of…`), `voice_lint_skip`, and `sources/` + `data/` CSV-path exemptions. It now fails the build.
- **`claim_diff.py`** (new numbers and links, removed hedges) and **`voice_tracker.py`** (findings tracker).
- **`gen_wiki_stubs.py`**: where the curated CSV status supersedes the legacy map licence, the "Registry licence" row is now marked "(legacy map snapshot)" and the curated status overrides it.
- **`build_storage_comparison.py`**: the generated note links `[[data-storage-comparison]]` instead of the raw CSV path.
- Pages tagged `page_role: meta`: `provider-comparison`, `ipsdp-2025-vs-wiki-claims`, `start-here`.
- Governed claims re-dated after re-checking against their (framing-only) edited sources: `claim-timing-not-volume`, `claim-storage-physical-fix`, `claim-pror-not-storage`, `claim-systems-conversion-failure`.

## Follow-ups (priority order)

1. **Ganges Water Treaty term ends 2026-12-12.** The date is derived from Article XII. Renewal status is unverified, and the press items were seen only in search summaries. Check it and update [[ganges-padma-transition]].
2. **Hetauda–Dhalkebar energisation.** Spotlight Nepal reported completion on 1 Dec 2026; NEA confirmation is still needed.
3. **Two map points are misplaced.** `bay-of-bengal-terminal` sits at Chandpur, about 136 km inland of the Bay. `mahakali-sharda-handoff` sits near the Sharda–Ghaghara junction, not the border reach. Fix the route callout coordinates in the map pipeline.
4. **Digitise the available alignment documents** to upgrade route confidence: MCA-Nepal Annex D-1 maps, the Marsyangdi RAP angle-point tables and the Kabeli IEE sheets 1–15. Several lines are drawn with 4–6 vertices.
5. **Legacy map licence values** (Naxa snapshot) may be stale on other plant pages, as on Betan Karnali. Audit them against the DoED register. The legacy-capacity row text says "superseded here", which is generator wording to rephrase.
6. **Upper Trishuli 3A flood date.** NEA prints 24 Asar 2081 (8 July 2024), and the page reads it as 2025. A Spotlight Nepal item of 6 July 2024 lists 3A shut in early-July 2024 flooding. Resolve this from the NEA FY 2024/25 PDF.
7. **Source pages still missing**:
   - ICRA rationales (8 projects).
   - Three slugs cited in `ppa-pricing` with no page: `care-ratings-nyadi`, `icra-nepal-sahas-urja`, `fenner-school-nepal-state-of-knowledge-renewables-psh`.
   - The Spotlight Nepal Solu energisation article.
   - The Global Energy Monitor source page was built from search snippets (the site returned 403) and needs verifying.
8. **Unsourced text left in place, to source or remove**:
   - butwal-solar unverified rows (interconnection, elevation, generation)
   - nalsyau-gad geology and seismic claims
   - betan-karnali NPR 93 billion cost
   - HDDI N-1 and thermal-margin statements
   - kataiya-kushaha 1971 origin
   - Pancheshwar 6,480 MW (not in the treaty; cite the DPR)
   - dana-kushma image captions that belong to other assets
9. **Housekeeping**:
   - likhu-1 and likhu-2 repeat the same New Khimti paragraph.
   - sun-koshi-no-3 survey licence expiry (2026-12-10).
   - NWR Map's Mristi Khola COD conflicts with DoED.
   - The Kosi 2008 breach casualty figures need the primary report.
