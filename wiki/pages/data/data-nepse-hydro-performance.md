---
title: Listed Hydropower Performance (Starter)
type: data
created: 2026-11-25
updated: 2026-12-01
reviewed: 2026-12-01
review_due: 2027-03-01
sources: [nea-annual-report-fy2025-26, nea-annual-report-fy2024-25, utkhpl-disclosures-2026, api-power-disclosures, butwal-power-disclosures, sanima-mai-disclosures, sahas-urja-disclosures]
tags: [nepse, hydropower, generation, financial-performance, ipp, csv]
excerpt: "A strictly sourced table of delivered energy against design or contract energy and company financial results for listed hydropower companies. It now covers six companies and 13 company-years, each row labelled with a confidence tier (audited, regulator or unaudited-quarterly)."
caveat: This is a six-company sample of the pilot 15, not a sector census. Rows appear only where an annual report, quarterly report or NEA report states the figure; blanks mean the figure was not found.
maturity: working-page
page_quality: analysis
---

# Listed Hydropower Performance (Starter)

## Summary

[nepse_hydro_performance.csv](../../../data/nepse_hydro_performance.csv) records how much energy listed hydropower companies delivered compared with design or contract energy, together with financial results, where a primary document states them. NEA's annual report gives design energy for every project but does not itemise actual output for independent power producers, so company disclosures fill the gap.

Coverage is **13 company-years for 6 companies**: Upper Tamakoshi, Middle Bhotekoshi, Api Power, Butwal Power, Sanima Mai and Sahas Urja. Every value carries a page-level locator. The other nine pilot companies (Chilime, Sanjen, Rasuwagadhi, Arun Valley, Ridi, Barun, National Hydro, Khanikhola, Himalayan Power Partner) are listed in [[data-listed-hydro-companies]] but have no performance rows yet.

## What This Shows

| Company | FY | Delivered vs design or contract | Revenue (NPR m) | Net profit (NPR m) | EPS | Tier |
|---|---|---:|---:|---:|---:|---|
| Upper Tamakoshi Hydropower, [[upper-tamakoshi]] | 2079/80 | 85.3% | — | — | — | regulator |
| | 2080/81 | 90.2% | 8,679 | — | — | regulator |
| | 2081/82 | 67.0% | — | — | — | regulator |
| | 2082/83 | 104.7% | ≈ 10,660 | — | — | regulator |
| Madhya Bhotekoshi Jalavidhyut, [[madhya-bhotekoshi]] | 2082/83 (from COD) | > 103.2% of deemed target | — | — | — | regulator |
| Api Power, [[upper-chameliya]] (40 MW plant) | 2082/83 | 75.97% of contract energy | 1,766.56 | 901.31 | 14.13 | audited |
| | 2081/82 | — | 1,650.10 | 334.71 | 5.25 | audited |
| Butwal Power | 2081/82 | — | 733.79 | 217.34 | 6.38 | audited |
| | 2080/81 | — | 693.64 | 193.99 | 5.69 | audited |
| Sanima Mai, [[mai]] | 2082/83 | — | 512.74 | 293.45 | 7.85 | unaudited-quarterly |
| | 2081/82 | — | 684.80 | 320.42 | 8.57 | unaudited-quarterly |
| Sahas Urja, [[sahas-urja]] | 2082/83 | — | 2,844.53 | 1,359.16 | 29.72 | unaudited-quarterly |
| | 2081/82 | — | 2,648.17 | 895.13 | 23.68 (computed) | unaudited-quarterly |

> [!finding]
> Upper Tamakoshi delivered more than its 2,281 GWh design energy for the first time in FY 2082/83 (2,388.02 GWh, 104.7%), yet ICRA Nepal rated it D on 27 May 2026 for delayed debt service (see [[icra-nepal-hydropower-ratings-2026]]).

> [!finding]
> Api Power's 40 MW Upper Chameliya plant delivered 75.97% of contract energy in FY 2082/83. The company's audited profit for FY 2081/82 was NPR 334.71 m after restatement, against projected EPS of NPR 16.62 for that year in its 2023 rights-issue prospectus (EPS 5.25 actual; see [[data-listed-hydro-companies]]).

> [!finding]
> Sanima Mai's two plants were shut from 18 Ashwin to 10 Falgun 2082 after headworks damage, and revenue fell 25% to NPR 512.74 m.

## Method and Coverage

- **Delivered energy** is NEA's figure for energy delivered to NEA ([[nea-annual-report-fy2025-26]], PDF p.111 for Upper Tamakoshi and PDF p.117 for Middle Bhotekoshi) or, for Api Power, the monthly contract-versus-delivered tables in its audited annual report ([[api-power-disclosures]], PDF p.50). Delivered vs contract is delivered ÷ contract (or design) energy.
- **Financials** come from audited annual reports ([[api-power-disclosures]], [[butwal-power-disclosures]]) or unaudited fourth-quarter reports ([[sanima-mai-disclosures]], [[sahas-urja-disclosures]]). Comparatives printed in a later report keep the tier of that report.
- **Confidence tiers** (`confidence_tier`): `audited` (annual report with auditor's report), `regulator` (NEA/DoED/SEBON), `unaudited-quarterly` (company Q4 statement), `rating-rationale`, `secondary`. The older `confidence` column (high/medium/low) is retained.
- **Ratios.** Interest coverage is computed as (profit before tax + finance costs) ÷ finance costs. Book value per share is printed by the company where available, otherwise computed from total equity and shares, as the row notes say. Accumulated profit is the retained-earnings balance where the report splits it out.
- **Capital actions.** `dividend_cash_pct`, `bonus_share_pct` and `right_share_ratio` are filled only where a report states them for that fiscal year; most are blank. Rights-issue ratios are in [ipo_promises.csv](../../../data/ipo_promises.csv).
- **Tickers** are filled from [listed_hydro_companies.csv](../../../data/listed_hydro_companies.csv), a secondary-tier listing.

## Not Yet Covered

- **Chilime, Sanjen, Rasuwagadhi, Middle Bhotekoshi (financials)** — company annual reports were not retrievable in this pass; NEA gives no annual generation for the first three.
- **Arun Valley, Ridi, Barun, National Hydro, Khanikhola, Himalayan Power Partner** — no annual or Q4 statements retrieved.
- **FY 2080/81 and 2082/83 for companies with only one report** — blank rather than filled from memory.
- Quarterly summaries on aggregator sites were not used as primary data.

## Limitations

- Six companies are not a sample of the listed sector. Delivered energy reflects grid curtailment and outages as well as hydrology.
- Unaudited figures can be restated: Api Power's FY 2081/82 profit was reported higher before audit restatement.
- Revenue for multi-plant companies is company-level, while generation is for one named plant.

## Related

- [[data-listed-hydro-companies]]
- [[data-plant-annual-generation]]
- [[data-major-developers]]
- [[upper-tamakoshi]]
- [[madhya-bhotekoshi]]
- [[data-open-data-catalog]]
