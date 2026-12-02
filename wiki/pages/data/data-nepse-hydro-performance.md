---
title: Listed Hydropower Performance (Starter)
type: data
created: 2026-11-25
updated: 2026-12-01
reviewed: 2026-12-01
review_due: 2027-03-01
sources: [chilime-disclosures, nepse-q4-fy2082-83-filing-mirrors, nea-annual-report-fy2025-26, nea-annual-report-fy2024-25, utkhpl-disclosures-2026, api-power-disclosures, butwal-power-disclosures, sanima-mai-disclosures, sahas-urja-disclosures]
tags: [nepse, hydropower, generation, financial-performance, ipp, csv]
excerpt: "A strictly sourced table of delivered energy against design or contract energy and company financial results for listed hydropower companies. It now covers six companies and 13 company-years, each row labelled with a confidence tier (audited, regulator or unaudited-quarterly)."
caveat: This is a six-company sample of the pilot 15, not a sector census. Rows appear only where an annual report, quarterly report or NEA report states the figure; blanks mean the figure was not found.
maturity: working-page
page_quality: analysis
---

# Listed Hydropower Performance (Starter)

## Summary

[nepse_hydro_performance.csv](../../../data/nepse_hydro_performance.csv) records how much energy listed hydropower companies delivered compared with design or contract energy, together with financial results, where a primary document states them. NEA's annual report gives design energy for every project but does not itemise actual output for independent power producers, so company disclosures fill the gap.

Coverage is **33 company-years for 15 pilot companies**. By tier: 6 audited (Api Power 2, Butwal Power 2, Chilime 2), 4 unaudited-quarterly (Sanima Mai, Sahas Urja), 5 regulator (Upper Tamakoshi 4, Middle Bhotekoshi 1) and 18 secondary. Upper Tamakoshi FY 2079/80-2080/81 financial columns are from UTKHPL audited statements and its FY 2081/82-2082/83 columns and the Middle Bhotekoshi FY 2082/83 financial columns are mirrored, as the row notes say. The secondary rows are the final-quarter FY 2082/83 filings and their year-end comparatives as reproduced by an aggregator ([[nepse-q4-fy2082-83-filing-mirrors]]), for Chilime, Sanjen, Rasuwagadhi, Middle Bhotekoshi, Arun Valley, Ridi, Barun, National Hydro, Khanikhola and Himalayan Power Partner. Secondary rows should be replaced by audited annual reports as the companies publish them.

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
| Chilime (standalone) | 2082/83 | — | 1,167.63 | 720.06 | 7.59 | secondary |
| | 2081/82 | — | 1,125.71 | 676.52 | 7.70 | audited |
| | 2080/81 | — | 1,115.92 | 678.55 | 8.50 | audited |
| Sanjen Jalavidhyut | 2082/83 | — | 1,641.57 | 81.98 | 2.25 | secondary |
| | 2081/82 | — | 878.45 | -278.94 | -7.63 | secondary |
| Rasuwagadhi Hydropower | 2082/83 | — | 1,266.67 | -1,445.89 | -21.13 | secondary |
| | 2081/82 | — | 1,147.76 | -429.54 | — | secondary |
| Middle Bhotekoshi (financials) | 2082/83 | — | 2,144.67 | 169.58 | 2.83 | secondary |
| | 2081/82 | — | — | -41.70 | — | secondary |
| Arun Valley | 2082/83 | — | — | 137.9 | 3.41 | secondary |
| | 2081/82 | — | — | 448.1 | 11.65 | secondary |
| Ridi Power | 2082/83 | — | — | 47.3 | 2.04 | secondary |
| | 2081/82 | — | 355.75 | 106.81 | 4.60 | secondary |
| Barun Hydropower | 2082/83 | — | 109.24 | 23.37 | 2.08 | secondary |
| | 2081/82 | — | 97.02 | 19.86 | — | secondary |
| National Hydro Power | 2082/83 | — | 137.27 | -22.93 | — | secondary |
| | 2081/82 | — | 162.89 | 3.22 | — | secondary |
| Khanikhola Hydropower | 2082/83 | — | 101.37 | -28.01 | -3.01 | secondary |
| | 2081/82 | — | 107.71 | -34.99 | -7.51 | secondary |
| Himalayan Power Partner | 2082/83 | — | — | 200.9 | 12.57 | secondary |
| | 2081/82 | — | — | 72.6 | 6.82 | secondary |
| Upper Tamakoshi (financial columns) | 2080/81 | — | 8,679 | -2,523.32 | -11.91 | audited (UTKHPL annual report) |

> [!finding]
> Upper Tamakoshi delivered more than its 2,281 GWh design energy for the first time in FY 2082/83 (2,388.02 GWh, 104.7%), yet ICRA Nepal rated it D on 27 May 2026 for delayed debt service (see [[icra-nepal-hydropower-ratings-2026]]).

> [!finding]
> Api Power's 40 MW Upper Chameliya plant delivered 75.97% of contract energy in FY 2082/83. The company's audited profit for FY 2081/82 was NPR 334.71 m after restatement, against projected EPS of NPR 16.62 for that year in its 2023 rights-issue prospectus (EPS 5.25 actual; see [[data-listed-hydro-companies]]).

> [!finding]
> Rasuwagadhi (111 MW, Chilime-group) lost NPR 1,445.89 m in FY 2082/83 on NPR 1,266.67 m of revenue: finance cost (NPR 1,326 m) and depreciation (NPR 984 m) exceed gross profit (NPR 956 m). Debt of about NPR 17.8 bn against equity of NPR 4.6 bn. Sanjen turned profitable (NPR 82 m), Chilime itself earned NPR 720 m standalone with no debt, and Chilime's FY 2081/82 group profit (NPR 358 m) was roughly half its standalone profit because of its share of losses in the three subsidiaries. See [[chilime-disclosures]].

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

- **Audited annual reports** for Sanjen, Rasuwagadhi, Middle Bhotekoshi, Arun Valley, Ridi, Barun, National Hydro, Khanikhola and Himalayan Power Partner were not retrievable: the company sites are script-rendered or blocked, and SEBON's annual-report submission lists give status only. Their rows are therefore `secondary` mirrors of unaudited Q4 filings.
- **Arun Valley, Ridi and Himalayan Power Partner** have only rounded net profit, EPS and net worth (revenue and debt were not readable); **Upper Tamakoshi FY 2081/82 and 2082/83** financial columns are likewise partial.
- **FY 2080/81** is filled only for Chilime and Upper Tamakoshi; no FY 2080/81 statements were retrieved for the others.
- **Chilime's FY 2082/83 final-quarter report** is not on the company site; its row is a mirror.
- Aggregator figures are labelled `secondary` and are never presented as primary data.

## Limitations

- Fifteen pilot companies are not a sample of the listed sector, and most of their rows are unaudited aggregator mirrors. Delivered energy reflects grid curtailment and outages as well as hydrology.
- Unaudited figures can be restated: Api Power's FY 2081/82 profit was reported higher before audit restatement.
- Revenue for multi-plant companies is company-level, while generation is for one named plant.

## Related

- [[data-listed-hydro-companies]]
- [[data-plant-annual-generation]]
- [[data-major-developers]]
- [[upper-tamakoshi]]
- [[madhya-bhotekoshi]]
- [[data-open-data-catalog]]
