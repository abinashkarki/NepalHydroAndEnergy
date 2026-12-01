---
title: NEA 960 MW National Solar Tender
type: entity
created: 2026-04-23
updated: 2026-12-02
sources: [nea-annual-report-fy2024-25, wb-grid-solar-ee-project, nea-solar-loi-2024, nea-annual-report-fy2025-26]
tags: [nea, solar, tender, 960mw, ipp, ppa, terai, competitive-bid]
generator: manual
page_quality: analysis
---

# NEA 960 MW National Solar Tender

## Summary

**NEA's 2024 solar tender is the largest solar procurement in Nepal's history: 63 awards totalling 960 MW at tariffs of NPR 4.99 to 5.54 per kWh (capacity-weighted about 5.43), but the evidence shows only that the awards were made, not that the plants are being built.** Nepal's installed solar was 154.94 MW in NEA's FY 2025/26 list, so the tender is more than six times the whole current fleet.

The awards are a letter-of-intent list (NEA's corrected notice of 12 November 2024). In FY 2082/83 (2025/26) NEA reports signing PPAs with 49 competitively selected solar projects totalling 675 MW, which is the strongest sign that awards are converting, though the report does not say these are the same 49 projects as in the 63-row LoI table. No project from the tender is recorded as operating. The tender's test is conversion: land, grid access, financing and NEA's ability to pay as a single buyer.

## Status & Provenance

Status as of the sources used here: **awarded, pre-PPA for the LoI rows; PPA-signed for 49 projects (675 MW) in NEA's FY 2025/26 report**. All 63 rows in `data/solar_project_specs.csv` carry the stage "loi-awarded", from [[nea-solar-loi-2024]]. The NEA FY 2025/26 annual report ([[nea-annual-report-fy2025-26]], FY 2082/83 power trade section and solar PPA tables) is the later source for PPA signing; the solar entries in its operating-plant appendix all have PPA dates before the November 2024 LoI notice, so no tender project had reached commercial operation when it was compiled. The repo has not matched individual LoI rows to PPA records.

## Key Facts

| Item | Value |
|---|---|
| **Total capacity tendered** | 960 MWp |
| **Number of projects selected** | 63 |
| **Project size** | 1–50 MW; median 10 MW; 8 projects of 30 MW or more (310 MW combined) |
| **Geographic distribution** | Lumbini holds 53% of awarded MW; see the table below |
| **Procurement model** | Tariff-based competitive bidding |
| **Tariff range (awarded)** | NPR 4.99–5.54/kWh (NEA corrected LoI) ≈ $0.037–$0.041 |
| **PPA tenor** | 25 years, standard NEA PPA structure (earlier wiki figure; not re-checked against the PPA text) |
| **Grid integration study** | Cumulative Grid Impact Study completed FY 2024/25 under [[wb-grid-solar-ee-project]] TA line |
| **PPA status** | 49 competitively selected projects (675 MW) signed in FY 2082/83 per [[nea-annual-report-fy2025-26]] |
| **Expected first CODs** | FY 2026/27 |
| **Expected full portfolio COD** | FY 2028/29 (if ~70% conversion rate) |

## Tender structure by province

Totals below are summed from the 63 LoI rows in `data/solar_project_specs.csv` ([[nea-solar-loi-2024]]). Provinces come from the district or substation anchor in each row, not from parcel coordinates.

| Province | Awards | MW | Share | Mean tariff (NPR/kWh, unweighted) |
|---|---:|---:|---:|---:|
| Lumbini | 29 | 511 | 53% | 5.45 |
| Madhesh | 19 | 206 | 21% | 5.40 |
| Koshi | 6 | 124 | 13% | 5.49 |
| Gandaki | 4 | 70 | 7% | 5.50 |
| Sudurpashchim | 3 | 34 | 4% | 5.43 |
| Bagmati | 2 | 15 | 2% | 5.00 |
| **Total** | **63** | **960** | | |

The largest districts by awarded MW are Kapilvastu (115 MW), Nawalparasi (105), Sunsari (95), Dhanusha (69), and Banke and Bardiya (55 each). An earlier version of this page gave approximate provincial ranges that put Madhesh first and Lumbini at 200-250 MW; the row-level data do not support that, so those ranges were replaced. Every awarded row is anchored to a named substation, so the tender is a grid-adjacent programme by construction, including mid-hill nodes such as [[khungri-solar-hybrid-50mw]] in Rolpa.

## Blockers & Risks

| Risk | Mitigation | Status |
|---|---|---|
| Land-acquisition delays on fee-simple conversion | Lease templates, agrivoltaic structures | Not yet in tender docs |
| Grid-integration penetration issues | Completed Grid Impact Study + future BESS requirements | First pass complete |
| Local-currency long-tenor debt availability | Nepal Rastra Bank policy; donor blending | Partial; FX risk persists |
| PPA settlement delays from NEA | Escrow accounts; performance guarantees | Standard PPA mechanisms |
| Weather / monsoon COD delays | Schedule discipline, grid-extension coordination | Developer-by-developer |
| Tariff-crash political backlash | Transparent bidding + price disclosure | Tender ran transparently |

## Significance

Four reasons:

### 1. It establishes the price floor for Nepal solar.

The awarded tariff range (4.99–5.54 NPR/kWh) is the first **portfolio-scale** solar price discovery in Nepal. Earlier rounds (Phase I at 8.40, Phase III around the 6.40 band) were single-digit-count project awards; 960 MW with 63 awards is the first price point that reflects actual competitive equilibrium. The tariff is a current benchmark for comparing future project evaluations against older 2017-era numbers.

### 2. It validates the market.

63 IPPs winning awards implies a functional pipeline of developers, advisors, local EPC firms, and debt financiers. The Nepal solar market was single-digit-developer-deep before this tender; it is now dozens-of-developer-deep. This matters more than the physical MW — a market of depth 1 cannot scale; a market of depth 60 can.

### 3. It stress-tests the institutional fit.

The tender has four binding constraints: **land acquisition** (Terai agricultural politics), **grid integration** (penetration levels, forecast management), **financial close** (local-currency long-tenor debt), **PPA discipline** (NEA single-buyer liability). If the tender's 70%+ of awards reach COD on the FY 2026–28 schedule, the model works; if conversion falls below 50%, each of these four binding constraints becomes a programme-level fix.

### 4. It is the test case for [[agrivoltaics-and-land]].

The first awarded projects will surface which land-acquisition model works at scale. If pure-purchase / fee-simple conversion dominates and succeeds, agrivoltaics is merely an add-on. If land-acquisition delays kill > 30% of awards, agrivoltaic lease templates become a programme-level requirement for the next tender round.

### 5. It is the largest single lever on the dry-season daytime gap.

Run-of-river output falls to a fraction of its monsoon peak in January and February ([[seasonal-mismatch]]), while dry-season days are the clearest of the year. [[solar-hydro-complementarity]] sets out why solar fills that gap: strong seasonal complementarity, but only a partial answer to the winter evening peak, which still needs storage, batteries or demand shifting. The 960 MW of awards would matter for that argument only if they reach operation, and nothing in the repo yet measures how a Nepali plant's output tracks the hydro shortfall, because no plant-level generation series exists for any operating solar plant.

## Tariff context

The tender tariff sits at the crossover point between solar and hydro ([[solar-lcoe-crossover]]):

| Benchmark | Price (NPR/kWh) |
|---|---:|
| 960 MW tender awarded (capacity-weighted) | **~5.43** |
| NEA small RoR hydro PPA (blended) | 6.20 |
| NEA PRoR hydro PPA (blended) | 6.80 |
| NEA time-weighted-value of solar | **~4.80** |
| NEA time-weighted-value of small RoR | ~7.00 |

Each MW in this tender is already materially cheaper than equivalent small RoR hydro on a *blended* basis and ~30% cheaper on a *time-weighted* basis. This is the tariff point that [[claim-solar-cheaper-than-small-hydro]] stands on.

## Limitations & Controversies

- **Award is not delivery.** The 63 rows are LoI awards. The NEA FY 2025/26 report gives 49 PPAs (675 MW) signed in the year, but the repo has not matched them to LoI rows, so the conversion rate from awards to PPAs is not established here.
- **Earlier regional ranges were wrong.** Approximate province ranges previously shown here conflicted with the row data (see the province table).
- **Scenario figures are unsourced extrapolation.** The "70% conversion" and full-portfolio COD of FY 2028/29 in the key facts are planning assumptions from earlier versions of this page, not NEA commitments.
- **Land acquisition delays.** Terai agricultural land politics may stall >30% of awards if fee-simple purchase becomes contentious. Agrivoltaic lease templates are not yet in tender documents.
- **Grid integration at scale.** Cumulative Grid Impact Study completed, but actual penetration levels and forecast management at 960 MW+ are untested in Nepal's grid.
- **Financial close risk.** Local-currency long-tenor debt availability remains partial; FX risk persists for imported components.
- **PPA settlement delays.** NEA single-buyer liability creates counterparty risk; standard PPA mechanisms (escrow, performance guarantees) are untested at this portfolio scale.
- **Weather and monsoon COD delays.** Grid-extension coordination and schedule discipline are developer-by-developer variables.
- **Tariff-crash political backlash risk.** The transparent bidding process mitigates this, but a future tariff revision or policy reversal could chill investor confidence.

## Related

- [[nea-solar]] — programme parent
- [[nea-solar-loi-2024]] — corrected row-level LoI award source
- [[nea-annual-report-fy2024-25]] — programme context
- [[nea-annual-report-fy2025-26]] — PPA signing and operating-plant appendix
- [[solar-hydro-complementarity]] — why dry-season solar matters
- [[seasonal-mismatch]] — the problem the tender partly addresses
- [[solar-lcoe-crossover]] — the price story this tender anchors
- [[data-solar-fleet-inventory]] — the fleet this tender expands
- [[data-solar-hydro-lcoe]] — the numerical crossover
- [[agrivoltaics-and-land]] — the next-round institutional enhancement
- [[hybrid-siting-logic]] — the siting logic this tender operationalises
- [[claim-solar-cheaper-than-small-hydro]], [[claim-solar-terai-only-short-cycle-build]] — the tracked claims this tender evidences

## Sources

- [[nea-annual-report-fy2024-25]]
- [[wb-grid-solar-ee-project]]
- [[nea-solar-loi-2024]]
- [[nea-annual-report-fy2025-26]]
