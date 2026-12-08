---
title: Listed Hydropower Companies, Offering Promises and Credit Ratings
type: data
created: 2026-12-01
updated: 2026-12-09
reviewed: 2026-12-01
review_due: 2027-03-01
sources: [chilime-disclosures, nepse-q4-fy2082-83-filing-mirrors, nepse-listed-hydropower-discovery-2026, sebon-hydropower-offering-records, icra-nepal-hydropower-ratings-2026, api-power-disclosures, butwal-power-disclosures, sanima-mai-disclosures, sahas-urja-disclosures]
tags: [nepse, hydropower, ipo, rights-issue, credit-rating, sebon, csv]
excerpt: "Three CSVs that start the listed-company layer: a census of 112 NEPSE Hydro Power companies, 29 offering records for 14 of the pilot 15 with the projections their prospectuses or rating reports stated, and 14 ICRA Nepal and CARE rating observations."
caveat: The census and tickers rest on a secondary aggregator because NEPSE's own list could not be fetched. Projections are quoted from prospectus indicator tables or ICRA IPO-grading reports, and only some offerings could be retrieved.
maturity: working-page
page_quality: analysis
---

# Listed Hydropower Companies, Offering Promises and Credit Ratings

## Summary

This page describes the data behind the listed-company layer of the plant pages. It is an accountability record (what was promised, what was delivered, who carries the debt), not investment guidance. No share prices are recorded.

| File | Rows | What it holds |
|---|---:|---|
| [listed_hydro_companies.csv](../../../data/listed_hydro_companies.csv) | 112 | Every company in NEPSE's Hydro Power sector: ticker, paid-up capital (as of 2026-12-01), mapped plant slugs, source tier |
| [ipo_promises.csv](../../../data/ipo_promises.csv) | 29 | IPO, local and rights offerings of the pilot companies: units, price, amount, allotment notes, projected COD and return indicators |
| [hydro_credit_ratings.csv](../../../data/hydro_credit_ratings.csv) | 14 | ICRA Nepal and CARE Ratings Nepal actions with a short verbatim observation and locator |
| [nepse_hydro_performance.csv](../../../data/nepse_hydro_performance.csv) | 13 | Delivered energy and financial results; see [[data-nepse-hydro-performance]] |

## What This Shows

- **The sector is large.** NEPSE lists 112 Hydro Power companies; 25 can be mapped to a plant slug in the wiki, and the rest are not yet tied to a wiki page. Paid-up capital across the census is dominated by Upper Tamakoshi, Chilime and Api Power.
- **Rights issues recur.** Api Power made four rights offerings between 2020 and 2023 totalling NPR 3,873 m; Arun Valley and Barun each appear with three rights offerings in the offering records.
- **Projections were optimistic.** Api Power's 2023 rights prospectus projected EPS of NPR 15.83 for FY 2080/81 and NPR 16.62 for FY 2081/82; the audited, restated FY 2081/82 figure is NPR 5.25. Middle Bhotekoshi's 2018 prospectus projected EPS of NPR 14.09 for FY 2076/77, but the plant reached commercial operation on 6 October 2025.
- **Schedules slipped.** ICRA Nepal's IPO grading in January 2018 gave Upper Tamakoshi an expected COD of mid-January 2019 and a project cost of NPR 65,860 m including interest during construction; ICRA's 2026 rationale records about NPR 90,139 m, a cost overrun of +155.4% on the original NPR 35,294 m estimate (computed from 90,139 / 35,294; +36.9% over the NPR 65,860 m IPO-grading figure). Rasuwagadhi (target mid-February 2020) and Sanjen (target mid-January 2020) entered operation in January 2025 and 2024 respectively, per [[rasuwagadhi]] and [[sanjen]].
- **Credit stress is visible.** ICRA Nepal rates Upper Tamakoshi D (delayed debt service since October 2025), Arun Valley's loans fell to LB- after the June 2023 flood, and National Hydro was downgraded to BB over a cost escalation and an expired required COD.

> [!finding]
> Only six of the 15 pilot companies (Upper Tamakoshi, Sahas Urja, National Hydro, Khanikhola, Arun Valley, Api Power) have a rating rationale this pass could retrieve from ICRA Nepal or CARE Ratings Nepal, so the debt-service picture for Chilime, Butwal Power, Sanjen, Rasuwagadhi, Middle Bhotekoshi, Sanima Mai, Ridi, Barun and Himalayan Power Partner comes from filings only.

The comparison of these offering projections with the later COD, cost, EPS, delivered-energy and rating record is on [[listed-hydropower-promised-vs-delivered]].

## Coverage and Method

- **Census.** Names, symbols and listed shares come from MeroLagani's Hydro Power table and company pages ([[nepse-listed-hydropower-discovery-2026]]), tier `secondary`. Capital is listed shares × NPR 100. Listing dates and promoter/public splits were not available and are blank.
- **Plant mapping.** `plants_owned` is a `;`-list of slugs from `project_specs.csv` matched on the developer name; names that did not map are in `plants_owned_unmapped` for the pilot companies. `sanima-mai` and `mai` are duplicate pages pending the Phase 0 merge; the census uses `mai`.
- **Offerings.** SEBON's prospectus archive ([[sebon-hydropower-offering-records]]) was crawled in full (524 records, 2018 onward). Prospectus PDFs are in legacy Preeti encoding; issue size, price and the key-indicator table (net worth and EPS per share, actual and projected) were read from page 1 and the digits cross-checked. Pre-2018 offerings (Chilime 2009, Khanikhola, Ridi, Barun, Sanima Mai, Himalayan Power Partner) and Rasuwagadhi's 2019 IPO are not in the archive, so their rows rest on ICRA Nepal IPO-grading reports (`rating-rationale`) or one news item (`secondary`). Butwal Power has no offering row.
- **Ratings.** ICRA Nepal's release archive was crawled and every pilot-company PDF downloaded ([[icra-nepal-hydropower-ratings-2026]]). Each key observation is at most 30 words and was checked against the PDF text.
- **Tier order.** `audited` > `regulator` > `unaudited-quarterly` > `rating-rationale` > `secondary`.

## Not Yet Covered

- NEPSE primary records (symbol, listing date, promoter share); the exchange site is script-rendered.
- Projected annual energy for the remaining 22 of 29 offering records is unverified. Blank fields are missing evidence, not zero projected generation.
- Offering rows for Butwal Power; audited financials for nine pilot companies (mirrored unaudited rows only, see [[data-nepse-hydro-performance]]); ratings for nine (searches of ICRA Nepal and CARE Ratings Nepal found no current issuer or loan rating for Chilime, Butwal Power, Sanjen, Rasuwagadhi, Middle Bhotekoshi, Sanima Mai, Ridi or Barun; Himalayan Power Partner has only a 2020 CARE rating reported by press, not retrieved from CARE).
- Listing dates are still empty; websites are filled for ten pilot companies (secondary tier).
- Seven SEBON prospectus rows cover five issuers: Upper Tamakoshi (2,281 GWh), Rasuwagadhi (613.87 GWh), Middle Bhotekoshi (542 GWh), Arun Valley’s Likhu Khola (173.80 GWh) and Ridi’s Lower Balephi (105.306 GWh). The Middle Bhotekoshi figure recurs in three offerings. The Arun Valley and Ridi rows are project-level, not company-wide forecasts. The offering records give PDF locators.
- Governance flags (qualified audit opinions, delayed AGMs) and dated market capitalisation.

## Limitations

- Aggregator data can lag NEPSE; tickers and capital are for discovery.
- Actual-versus-projected comparisons use different bases (rating-agency reports, restated audited figures); the CSV notes say which.
- Projected indicators for National Hydro's 2023 rights prospectus have an inferred actual/projected split.

## Related

- [[data-nepse-hydro-performance]]
- [[data-major-developers]]
- [[ipo-hydropower-bailout]]
- [[sebon-hydropower-offering-records]]
- [[data-open-data-catalog]]
