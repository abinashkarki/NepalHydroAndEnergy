---
title: NEPSE Hydro Power Sector Listing (Discovery Snapshot, 2026-12-01)
type: source
created: 2026-12-01
updated: 2026-12-01
source_url: https://merolagani.com/CompanyList.aspx
publisher: MeroLagani (secondary aggregator of NEPSE data)
source_type: secondary-aggregator
source_date: 2026-12-01
page_quality: brief
tags: [source, nepse, listed-companies, hydropower, secondary]
---

# NEPSE Hydro Power Sector Listing (Discovery Snapshot, 2026-12-01)

## Summary

A snapshot of the "Hydro Power" sector table and the 112 company detail pages on MeroLagani, a market-data aggregator that republishes NEPSE listings. It was used only to discover which companies are listed, their trading symbols and their listed shares. Every row that rests on it carries `confidence_tier=secondary` in [listed_hydro_companies.csv](../../../data/listed_hydro_companies.csv).

## Key Findings

- The sector table lists **112 companies** on 2026-12-01 with sector label "Hydro Power" and a symbol for each.
- Each company page states listed shares, paid-up value per share and total paid-up value. Total paid-up capital in the CSV is listed shares times NPR 100 face value, taken from the detail page rather than the list table, because the list table lagged recent bonus and rights listings for some companies (Chilime showed 72.58 million shares in the list table and 94.85 million on its detail page).
- Counts reported elsewhere differ with date: 87 (an undated 2020s article), 91 (March 2026) and 97 (December 2025) hydropower companies appear in secondary coverage. The 112 here includes IPOs listed through mid-2026 (for example Suryakunda Hydro Electric and Sanigad Hydro).

## Relevance

Provides the company-name and ticker spine for [[data-listed-hydro-companies]] and the ticker backfill in [[data-major-developers]].

## Limitations

- NEPSE's own company list (nepalstock.com) is script-rendered and its API refused automated requests, so no primary NEPSE record was retrieved. Tickers and capital should be re-checked against NEPSE before being cited as official.
- Listing dates, promoter/public splits and sector sub-classification are not on the pages used and are left blank.
- Share prices were visible on the pages and deliberately not recorded.

## Official records

- [MeroLagani Hydro Power company list](https://merolagani.com/CompanyList.aspx) (accessed 2026-12-01)
- [MeroLagani company detail pattern](https://merolagani.com/CompanyDetail.aspx?symbol=CHCL) (accessed 2026-12-01; one page per symbol)
- [NEPSE listed companies](https://www.nepalstock.com/company) (not retrievable; script-rendered)
