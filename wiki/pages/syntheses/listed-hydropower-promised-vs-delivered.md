---
title: "Promised vs. Delivered: Nepal's Listed Hydropower"
type: synthesis
created: 2026-12-02
updated: 2026-12-09
reviewed: 2026-12-02
review_due: 2027-03-02
as_of: 2026-12-01
sources: [sebon-hydropower-offering-records, icra-nepal-hydropower-ratings-2026, nepse-listed-hydropower-discovery-2026, nea-annual-report-fy2025-26, nea-annual-report-fy2019-20, nea-annual-report-fy2020-21, api-power-disclosures, sanima-mai-disclosures, sahas-urja-disclosures, utkhpl-disclosures-2026, chilime-disclosures, nepse-q4-fy2082-83-filing-mirrors]
tags: [nepse, hydropower, ipo, rights-issue, cost-overrun, credit-rating, accountability, cod-slip, leverage, cross-holding]
excerpt: "What IPO-era documents projected for fourteen NEPSE-listed hydropower companies (commercial operation date, cost, earnings), set against what NEA, audited filings and rating agencies later record. Where both sides are sourced, the project is later, costlier or earns less than projected, and the FY 2082/83 filings show several of the late plants carrying debt that their revenue does not yet cover."
caveat: "A 14-company pilot of 112 listed hydropower companies, not a sector sample. Most rows rest on rating-agency reports, unaudited filings or NEPSE mirrors of them, no offering row carries projected energy, and each comparison needs both a promise and a later record, which only a few companies have."
maturity: working-page
page_quality: analysis
---

# Promised vs. Delivered: Nepal's Listed Hydropower

## Summary

**Where an IPO-era document and a later record can both be read, the later record is worse than the promise: the plant started years after the stated date, cost more than the stated figure, or earned less than the projected return.** Upper Tamakoshi reached commercial operation about 2.6 years after the date ICRA Nepal expected at its January 2018 IPO grading and cost about 2.5 times its initial estimate. Sanjen and Rasuwagadhi, graded in 2018 and 2019 at 65-70% physical progress with targets of early 2020, started in December 2024. Api Power's 2023 rights prospectus projected EPS of NPR 16.62 for FY 2081/82; its audited, restated figure is NPR 5.25. Middle Bhotekoshi's two prospectuses projected earnings for fiscal years that ended before the plant first operated. Where a prospectus EPS can be set beside a reported one (Api Power, Arun Valley, Barun, Ridi), six of seven pairs fall short, and three of those four companies rest on `secondary` NEPSE mirrors of unaudited filings.

The FY 2082/83 filings add what late and costly construction looks like on a balance sheet. Rasuwagadhi, 111 MW, reported revenue of NPR 1,266.67 m and a net loss of NPR 1,445.89 m, against debt of NPR 17,820.07 m (`secondary`, an unaudited NEPSE mirror). Upper Tamakoshi lost NPR 4,108.66 m in FY 2079/80 and NPR 2,523.32 m in FY 2080/81 (audited statements), with debt of NPR 72,396.81 m at the end of the second year. The Chilime group shows a mechanism: Chilime's FY 2081/82 group profit of NPR 358.30 m was about half its standalone NPR 676.52 m (audited) because it carries a share of the losses of Sanjen, Rasuwagadhi and Middle Bhotekoshi. Sanjen reported its first profit, NPR 81.98 m, in FY 2082/83, after a loss of NPR 278.94 m (`secondary`).

The second finding is about the evidence itself. Of 14 companies with an offering record, only three have both a promised and an actual COD, one has a promised and a completed cost, and four have a projected and a reported EPS (seven fiscal-year pairs). Reported financials now exist for all 14, but 18 of the 33 company-years in the performance file are `secondary` mirrors of NEPSE Q4 filings rather than audited reports. Seven of 29 offering records, covering five issuers, include a prospectus energy projection. These are not seven independent plant forecasts and do not establish seven matched delivery comparisons. The accountability trail exists on paper but cannot yet be audited at sector scale, and the weakest evidence sits behind several of the largest losses reported here.

This is an accountability record, not investment guidance. It makes no valuation, price or buy/sell judgement and records no share prices.

## What This Shows

### The cohort table

The table below is generated from the CSVs in `data/` by [`scripts/build_promised_vs_delivered.py`](../../../scripts/build_promised_vs_delivered.py). Empty cells mean no sourced value. Nothing in the table is computed from an unsourced input.

<!-- generated:promised-vs-delivered:start -->

One row per company with an offering record in `data/ipo_promises.csv`. A blank cell means no sourced value, not zero. Promised COD is the month stated in an IPO-era document (ICRA IPO grading or prospectus), taken as the 15th; slips are in years (actual minus promised, to one decimal) and are measured only where the company maps to one plant. "NEA RCOD slip" is NEA's required commercial operation date from its project annexes, a regulator-side target kept separate from the offering-era promise. Cost reads initial estimate → IPO-grading estimate → completed cost, with the percentage being completed over the first figure. EPS pairs a prospectus projection with the reported figure for the same fiscal year. Rights issues are the count and total amount in the offering file. Tier is the weakest input behind the row (audited > regulator > unaudited-quarterly > rating-rationale > secondary); a projection quoted from an ICRA IPO grading counts as `rating-rationale` even when the offering record is a SEBON prospectus.

| Company | Promised COD | Actual COD | Slip (yr) | NEA RCOD slip (yr) | Cost, NPR m | EPS, projected vs reported | Delivered vs contract or design | Rights issues | Latest rating | Weakest tier |
|---|---|---|---|---|---|---|---|---|---|---|
| Api Power Company Ltd. |  | 2023-08-13 |  | 0.5 |  | 16.62 vs 5.25 (FY 2081/82) | 75.97% (FY 2082/83) | 4; NPR 3,873 m | LB (withdrawn) (ICRA loan, 2022-06-06) | `rating-rationale` |
| Arun Valley Hydropower Development Co. Ltd. | September 2016 |  |  |  |  | 5.78 vs 11.65 (FY 2081/82); 6.56 vs 3.41 (FY 2082/83) |  | 3; NPR 2,743 m | LB- (withdrawn) (ICRA loan, 2024-02-12) | `secondary` |
| Barun Hydropower Co. Ltd. |  |  |  |  |  | 4.54 vs 3.71 (FY 2081/82); 3.28 vs 2.08 (FY 2082/83) |  | 3; NPR 1,059 m |  | `secondary` |
| Chilime Hydropower Company Limited |  | 2003-08-25 |  |  |  |  |  |  |  | `secondary` |
| Himalayan Power Partner Ltd. |  | 2022-09-30 |  | 3.1 |  |  |  | 1; NPR 533 m |  | `rating-rationale` |
| Khanikhola Hydropower Co. Ltd. | November 2015 |  |  |  |  |  |  |  | B+ (ICRA issuer, 2026-02-13) | `rating-rationale` |
| Madhya Bhotekoshi Jalavidyut Company Limited |  | 2025-10-06 |  | 5.5 |  |  | 103.24% (FY 2082/83, partial year, vs deemed-energy target) |  |  | `regulator` |
| National Hydro Power Company Limited |  |  |  |  |  |  |  | 1; NPR 822 m | BB (ICRA issuer, 2026-03-12) | `rating-rationale` |
| Rasuwagadhi Hydropower Company Limited | mid-February 2020 | 2024-12-31 | 4.9 | 5.0 |  |  |  |  |  | `rating-rationale` |
| Ridi Power Company Limited | July 2018 |  |  |  |  | 6.2 vs 4.6 (FY 2081/82); 6.55 vs 2.04 (FY 2082/83) |  | 2; NPR 890 m |  | `secondary` |
| Sahas Urja Limited |  | 2023-03-01 |  | 2.4 |  |  |  |  | BBB (ICRA issuer, 2026-04-16) | `rating-rationale` |
| Sanima Mai Hydropower Ltd. |  | 2015-01-28 |  |  |  |  |  | 1; NPR 1,055 m |  | `rating-rationale` |
| Sanjen Jalavidhyut Company Limited | mid-January 2020 | 2024-12-16 | 4.9 | 5.0 |  |  |  |  |  | `rating-rationale` |
| Upper Tamakoshi Hydropower Ltd | mid-January 2019 | 2021-08-20 | 2.6 |  | 35,294 → 65,860 → 90,139 (+155%) |  | 104.69% (FY 2082/83) | 1; NPR 10,590 m | D (ICRA issuer, 2026-05-27) | `rating-rationale` |

14 companies with an offering record. Cells filled: promised COD 6, actual COD 9, slip against the offering-era promise 3, slip against NEA's required COD 6, promised and completed cost 1, projected and reported EPS 4, delivered energy 3, at least one rights issue 8, a rating 6. Weakest-tier counts: regulator 1, rating-rationale 9, secondary 4.

<!-- generated:promised-vs-delivered:end -->

> [!finding]
> Slips are large where measurable: 2.6 years for Upper Tamakoshi and 4.9 years each for Sanjen and Rasuwagadhi against offering-era expectations (rating rationale), and 0.5 to 5.5 years against NEA's own required COD for the six companies where it is recorded ([[nea-annual-report-fy2019-20]], [[nea-annual-report-fy2020-21]], [[nea-annual-report-fy2025-26]]).

### Upper Tamakoshi: delivered the energy, still rated D

ICRA Nepal's January 2018 IPO grading expected commercial operation in "mid-January 2019" at a project cost of NPR 65,860 m including interest during construction, against an initial estimate of NPR 35,294 m (rating rationale). ICRA's May 2026 surveillance rationale records the plant as completed at about NPR 90,139 m (about NPR 198 m per MW), against about NPR 35,294 m originally budgeted (rating rationale). Computed from those two figures, the completed cost is 2.55 times the initial estimate (+155%) and 37% above the IPO-grading figure. [[icra-nepal-hydropower-ratings-2026]] states the overrun as +153%; the reported figures give +155%, which is the value used here. NEA's annex lists commercial operation on 2078-05-04 BS (20 August 2021) ([[nea-annual-report-fy2025-26]], PDF p.188), 2.6 years after ICRA's expected date.

The plant then delivered. In FY 2082/83 it supplied 2,388.02 GWh against 2,281 GWh of design energy, 104.7% (computed), the first year above design ([[nea-annual-report-fy2025-26]], PDF p.111; see [[data-nepse-hydro-performance]]). Output had fallen to 67.0% of design in FY 2081/82, when the September 2024 flood left the project non-operational for 88 days (rating rationale; [[upper-tamakoshi]]). ICRA Nepal rated the issuer D on 25 September 2025 and reaffirmed D on 27 May 2026, citing "elongated delays in clearance of its debt obligations since mid-October 2025" (rating rationale). ICRA had earlier moved the issuer to the Issuer Not Cooperating category on 12 March 2026 for "limited cooperation from UTHL for rating information, despite multiple follow-ups". SEBON's record of a 1:1 rights prospectus for NPR 10,590 m is dated 4 September 2023. The entity page records accumulated losses of NPR 12.18 billion at FY 2081/82 from a secondary summary (secondary).

The audited statements in [[data-nepse-hydro-performance]] show the cost of that financing. UTKHPL lost NPR 4,108.66 m in FY 2079/80 on revenue of NPR 8,109.25 m, and NPR 2,523.32 m in FY 2080/81 on revenue of NPR 8,679 m, with total debt of NPR 79,979.70 m and then NPR 72,396.81 m (audited; [[utkhpl-disclosures-2026]]). A loss of about NPR 2,570 m for FY 2081/82 comes from a rounded NEPSE tearsheet (secondary, unaudited); press reports put the audited figure near NPR 2,067 m, so the size of that year's loss is not settled. No net profit is entered for FY 2082/83, because the tearsheet figure was inconsistent with the reserve movement. The plant produced above design that year; the dataset holds no profit figure for it.

> [!finding]
> Delivering 104.7% of design energy did not cure the balance sheet: the cost was NPR 90,139 m, not NPR 35,294 m, and debt service has been late since October 2025 (rating rationale).

### Rasuwagadhi and Sanjen: early-2020 targets, December 2024 operation

ICRA's January 2019 IPO grading of Rasuwagadhi (111 MW) gave a construction completion target of mid-February 2020 and a project cost of NPR 16,785 m, up from NPR 16,331 m earlier, at 65-70% physical progress in mid-December 2018 (rating rationale). Its December 2018 grading of Sanjen (42.5 MW) gave mid-January 2020 and NPR 8,912 m, up 10.9% from NPR 8,034 m, at the same progress band in mid-October 2018 (rating rationale). Sanjen's SEBON-approved prospectus opened about 19 April 2019 for NPR 547.5 m.

NEA's annex records commercial operation on 2081-09-01 BS for Sanjen (16 December 2024) and 2081-09-16 BS for Rasuwagadhi (31 December 2024). The slips are 4.9 years each against the ICRA targets (computed) and 5.0 years against NEA's required COD of 2076-09-15 BS, 31 December 2019 ([[nea-annual-report-fy2019-20]]). The [[rasuwagadhi]] page, drawing on NEA Engineering, gives January 2025 for commissioning, a few days later than the annex date. No completed cost is sourced for either project, so no cost overrun can be stated. Rasuwagadhi was damaged by the July 2025 glacial lake outburst and destroyed on 26 August 2026 ([[bhotekoshi-trishuli-flood-2026]]).

The FY 2082/83 filings cover the year to mid-July 2026, so they end before the August 2026 flood, and they show how little room the finished plants have. Rasuwagadhi reported revenue of NPR 1,266.67 m and a net loss of NPR 1,445.89 m, with debt of NPR 17,820.07 m (long-term loans NPR 13,888.70 m plus current loans NPR 3,931.37 m). The filing's finance cost of NPR 1,326.46 m and depreciation of NPR 984.23 m each exceed gross profit of NPR 956.17 m, so the plant could not service its debt from tariff revenue even in a year without the flood (`secondary`: unaudited, mirrored from the Q4 filing; [[nepse-q4-fy2082-83-filing-mirrors]]). The FY 2081/82 loss was NPR 429.54 m in the comparative column, which looks restated against the NPR 487.23 m first reported. Sanjen reported its first profit, NPR 81.98 m on revenue of NPR 1,641.57 m, in FY 2082/83, after a loss of NPR 278.94 m the year before, with debt of NPR 9,416.16 m and an accumulated loss of NPR 592.81 m still on the books (`secondary`). Both plants are Chilime subsidiaries, which is why the group figures below matter.

### Chilime: a profitable parent carrying its subsidiaries' losses

Chilime Hydropower's standalone FY 2081/82 profit was NPR 676.52 m with no borrowings on the balance sheet. Its group profit was NPR 358.30 m, because the group accounts include Chilime's share of losses in Sanjen, Rasuwagadhi and Middle Bhotekoshi (audited; [[chilime-disclosures]]). The gap is NPR 318 m (computed), about 47% of standalone profit. For FY 2082/83 the standalone profit is NPR 720.06 m, from a NEPSE mirror of the unaudited Q4 filing (`secondary`); no group figure for that year is in the dataset. The three subsidiaries' own FY 2081/82 results were losses of NPR 278.94 m (Sanjen), NPR 429.54 m (Rasuwagadhi) and NPR 41.70 m (Middle Bhotekoshi), all `secondary`. Chilime's ownership share of each is not in the dataset, so the group gap cannot be reconciled to them. The mechanism is the point: a parent's earnings can be absorbed by subsidiaries that started years after their promised dates, so a parent's standalone profit overstates what the group earns for its shareholders. Chilime's own COD is 2003-08-25 and the dataset holds no IPO projection for it, so it is a comparison point, not a test of a promise.

### Middle Bhotekoshi: projections for years before the plant existed

The 2018 prospectus for Middle Bhotekoshi (placement of NPR 1,440 m, SEBON record 31 October 2018) projected EPS of NPR 0.17 for FY 2075/76, 14.09 for FY 2076/77, 17.57 for FY 2077/78 and 21.42 for FY 2078/79, on a total project cost of NPR 16,404.348 m including interest during construction. The revised prospectus approved in 2021 (local and general issues, SEBON records 28 April and 28 September 2021) projected EPS of 5.00 for FY 2077/78, 15.07 for FY 2078/79 and 21.36 for FY 2079/80, on the same cost figure. The revision cut the projection for FY 2077/78 from 17.57 to 5.00, but the three revised years all ended before the plant's commercial operation on 6 October 2025 (2082-06-20 BS; [[nea-annual-report-fy2025-26]], PDF p.188). NEA's required COD was 2076-12-28 BS, 10 April 2020, a slip of 5.5 years. No reported EPS exists in the dataset for the company, so the projections cannot be tested against results. In FY 2082/83 NEA reports 413.75 GWh from COD, 3.24% above the initial deemed energy target, whose size is not printed (part year; [[nea-annual-report-fy2025-26]], PDF p.117; [[madhya-bhotekoshi]]). Design energy in the project specs is 542.2 GWh a year ([[madhya-bhotekoshi]]; NEA Annual Report FY 2024/25), so 413.75 GWh is 76.3% of a full year's design (computed). But it covers only 6 October 2025 to mid-July 2026, so it is not a like-for-like shortfall. The 542.2 GWh is a design figure, not an IPO projection; no prospectus energy is in the dataset. The company carried debt of NPR 15,869.60 m at the end of FY 2082/83, on revenue of NPR 2,144.67 m and a net profit of NPR 169.58 m (generation `regulator`; the financial columns are `secondary` mirrors), after a net loss of NPR 41.70 m in FY 2081/82. Its accumulated loss was NPR 225.26 m.

### Api Power: projected EPS 16.62, reported 5.25

Api Power's August 2023 rights prospectus (1:0.40, NPR 1,653.3 m) projected EPS of NPR 0.94 for FY 2079/80, 15.83 for FY 2080/81 and 16.62 for FY 2081/82. The FY 2082/83 annual report, audited, restates FY 2081/82 profit to NPR 334.71 m and EPS to 5.25, against a projected 16.62 ([[api-power-disclosures]], PDF p.72). The company's unaudited fourth-quarter announcement for FY 2081/82 had reported about NPR 427.65 m, a figure known only through a secondary report (unaudited Q4, secondary). The audit lowered reported profit by about 22% (computed). Recovery followed: FY 2082/83 profit was NPR 901.31 m and EPS 14.13, but the 40 MW Upper Chameliya plant delivered 199.64 GWh of 262.79 GWh contract energy, 75.97% ([[api-power-disclosures]], PDF p.50). No source in the dataset says why.

The company made four rights offerings between 2020 and 2023: NPR 567 m, 567 m, 1,086 m and 1,653.3 m, a total of NPR 3,873 m (SEBON records 18 October 2020, 31 May 2021, 7 April 2022 and 15 August 2023). CARE Ratings Nepal's February 2021 issuer rating of B+ noted that the company "has delayed the payment of bank’s debt obligations on multiple times during FY20" (rating rationale), and ICRA's loan rating was withdrawn at the company's request in June 2022 (rating rationale). Borrowings were NPR 7,386.98 m at the end of FY 2082/83 (audited). Interest coverage was 1.60 in FY 2081/82 and 3.35 in FY 2082/83 (computed).

> [!finding]
> Api Power's audited FY 2081/82 EPS was less than a third of its prospectus projection, and the profit announced before audit was higher than the audited figure (unaudited Q4, secondary).

### Barun, Ridi and Arun Valley: reported EPS against the prospectus

Three other rights-issue prospectuses project EPS for years that the dataset now has reports for. All three sets of reported figures are `secondary` NEPSE mirrors of unaudited filings, so they carry less weight than Api Power's audited comparison.

| Company | Fiscal year | Projected EPS (NPR) | Reported EPS (NPR) |
|---|---|---|---|
| Barun | FY 2081/82 | 4.54 | 3.71 (computed) |
| Barun | FY 2082/83 | 3.28 | 2.08 |
| Ridi | FY 2081/82 | 6.20 | 4.60 |
| Ridi | FY 2082/83 | 6.55 | 2.04 |
| Arun Valley | FY 2081/82 | 5.78 | 11.65 |
| Arun Valley | FY 2082/83 | 6.56 | 3.41 |

Barun's FY 2081/82 figure is computed from profit of NPR 19.86 m and 5.358 m year-end shares, not printed in the filing; paid-up capital then rose to NPR 1,122.53 m in FY 2082/83, so the later EPS rests on a changed base. Ridi's reported EPS was 74% of the projection in FY 2081/82 and 31% in FY 2082/83 (computed). Arun Valley beat its projection in FY 2081/82, at 11.65 against 5.78, then reported about half of it, 3.41 against 6.56, the following year; its quarterly EPS is annualised by the aggregator, a further caveat. Of the seven pairs including Api Power's, six fall short and one exceeds. These comparisons use the prospectus projection as the baseline and do not say why earnings differed.

### Sanima Mai: a shutdown and an unpaid claim

Sanima Mai's June 2017 rights issue (NPR 1,055 m at par) was graded when both plants were already operating, so the offering record holds no COD or return projection to test (rating rationale). Its unaudited fourth-quarter FY 2082/83 report shows both plants non-operational from 18 Ashwin to 10 Falgun 2082 (4 October 2025 to 22 February 2026) after headworks damage; revenue fell from NPR 684.80 m to NPR 512.74 m, down 25% (computed). A NPR 286.01 m posted-rate claim against NEA remained unpaid at year end, and NPR 170.70 m of the NPR 293.45 m net profit came from the equity-method share of associates ([[sanima-mai-disclosures]]; unaudited Q4). The company's construction loan on the 22 MW plant was fully repaid in Ashadh 2083.

### Arun Valley and National Hydro: downgrades

ICRA Nepal downgraded Arun Valley's NPR 1,385 m loan limits from LBBB- to LB- on 17 January 2024 after the central bank's restructuring and rescheduling period expired, and recorded that both projects were affected by the June 2023 flood. The rating was withdrawn at the issuer's request on 12 February 2024 (rating rationale). SEBON's record of a 1:1 rights prospectus for NPR 1,868.0 m, projecting EPS of NPR 2.85, 5.78 and 6.56 for FY 2080/81 to 2082/83, is dated 1 March 2024. The sequence is recorded here without inference about use of proceeds; no reported EPS is available to test the projection. Its earlier rights issue for Kabeli B-1 equity cited a PPA required COD of September 2016 (rating rationale), but the actual COD of that plant is not mapped to the company.

ICRA downgraded National Hydro Power's issuer rating from BB+ to BB and its NPR 650 m loan limits from LBB+ to LBB on 12 March 2026, noting that the required COD of December 2024 for the 4.5 MW Lower Indrawati project had expired; the source page records a 23% cost increase on that project ([[icra-nepal-hydropower-ratings-2026]]; rating rationale). Its 2023 rights prospectus (1:0.5, NPR 822.1 m) projected EPS of 0.88 and 3.85 for FY 2080/81 and 2081/82, with the actual and projected split inferred from the table layout.

Not every rating moved down. ICRA upgraded Sahas Urja to BBB on 16 April 2026, citing net generation of about 89% of contract energy in FY2025, and upgraded Khani Khola to B+ on 13 February 2026 after its two plants resumed operation on 16 September 2025 (rating rationale). Khanikhola's financial rows read less brightly than its rating. Both plants were flood-damaged in October 2024, and its FY 2081/82 revenue of NPR 107.71 m includes a NPR 51.67 m insurance claim for loss of profit; energy sales alone were NPR 56.04 m. It lost NPR 34.99 m that year and NPR 28.01 m in FY 2082/83, on revenue of NPR 101.37 m and debt of NPR 602.17 m (`secondary`). The upgrade followed the restart, not a return to profit.

> [!finding]
> Of the six companies with a retrievable ICRA or CARE rating, one was downgraded to D in 2025, two were downgraded later (Arun Valley in 2024, National Hydro in 2026), two were upgraded (Sahas Urja and Khani Khola in 2026), and two had ratings withdrawn at the issuer's request (Api Power in 2022, Arun Valley in 2024) (rating rationale). Eight of the 14 companies appear with at least one rights issue in the offering file.

## Mechanisms

The data supports describing these mechanisms, not ranking them. None of the projections in the dataset can be decomposed into a cause.

- **Hydrology and floods.** Four of the cases involve a flood or a damaging event after the offering: Upper Tamakoshi's 88-day outage after September 2024, Arun Valley's June 2023 flood, Sanima Mai's headworks damage in October 2025, and Rasuwagadhi's July 2025 and August 2026 events. These are hazards, not forecast errors, but a return projection that assumes uninterrupted operation inherits them. How prospectuses disclose flood and glacial-lake risk ([[ipo-hydropower-bailout]]; [[glof-risk]]).
- **Cost overruns and interest during construction.** Upper Tamakoshi's cost rose from NPR 35,294 m to NPR 90,139 m, and ICRA's IPO grading already included interest during construction in the NPR 65,860 m figure. The entity page attributes an effective 88:12 debt-to-equity ratio at COD to capitalised interest (secondary). ICRA's gradings recorded cost increases before completion for Sanjen (+10.9%), Rasuwagadhi (+2.8%, computed) and Khanikhola (about NPR 1,079 m to NPR 1,178 m).
- **Transmission and curtailment.** In the September 2024 Upper Tamakoshi flood, a 220 kV evacuation tower was destroyed, and an NPR 2.0 billion insurance claim remained unpaid in May 2026 because the policy excluded transmission failures ([[upper-tamakoshi]]; entity page, medium confidence). NEA's reports quantify no plant-level spill or curtailment ([[data-plant-annual-generation]]), so a shortfall such as Api Power's 75.97% cannot be assigned to hydrology, outages or the grid from public data.
- **Leverage after delay.** Late plants carry interest that the original return projections did not. Rasuwagadhi's finance cost and depreciation each exceeded its gross profit, and Upper Tamakoshi's debt of NPR 72,396.81 m compares with revenue of NPR 8,679 m in FY 2080/81 (audited). Middle Bhotekoshi carries NPR 15,869.60 m. The Rasuwagadhi and Middle Bhotekoshi figures are `secondary`; the Upper Tamakoshi ones are audited.
- **Cross-holding in the Chilime group.** Chilime's profit as a parent is reduced by its share of losses in Sanjen, Rasuwagadhi and Middle Bhotekoshi: group NPR 358.30 m against standalone NPR 676.52 m in FY 2081/82 (audited). A holding company's standalone result is not the same as the group's earnings, and a plant's delay can reach investors in a different listed company.
- **Rights issues.** Eight of the 14 companies have at least one rights issue in the offering file, with Api Power at four. Stated uses of proceeds differ and are not reconciled: Barun's February 2018 grading says about 90% would repay project loans (rating rationale), Ridi's 2016 rights issue was graded as funding the Iwa Khola project, and the SEBON cohort on [[ipo-hydropower-bailout]] mixes expansion equity and bank-debt repayment. Rights issues are not shown to have funded overruns; they only recur.
- **Governance.** Four signals appear in filings: a profit announced before audit that was restated downward (Api Power), projections for years before the plant existed (Middle Bhotekoshi), ratings withdrawn at the issuer's request (Api Power 2022, Arun Valley 2024), and an issuer placed in the Not Cooperating category (Upper Tamakoshi 2026). Qualified audit opinions and delayed annual general meetings have not been collected.

## Limitations and evidence gaps

- **Fourteen companies, not the sector.** NEPSE lists 112 Hydro Power companies; this pilot covers 14 with an offering record, chosen in pilot order and not sampled ([[data-listed-hydro-companies]]). Nothing here estimates a sector-wide rate of slippage or overrun.
- **Mixed confidence.** The weakest-tier column shows that most rows rest on ICRA or CARE rating documents, and a rating agency's "expected COD" is its own assessment of a company's schedule, not necessarily a number the company promised. Several offering rows are unaudited or secondary, and so are most of the new financial rows: 18 of 33 company-years in [[data-nepse-hydro-performance]] are NEPSE Q4 filing mirrors, including every Rasuwagadhi, Sanjen, Barun, Ridi, Arun Valley, National Hydro and Khanikhola row cited above. Pre-2018 offerings and Rasuwagadhi's 2019 IPO are not in the SEBON archive.
- **Secondary census.** Company names, tickers and plant mapping come from an aggregator because NEPSE's own list could not be fetched ([[nepse-listed-hydropower-discovery-2026]]).
- **Limited projected-energy coverage.** Seven offering rows across five issuers carry prospectus energy figures; repeated Middle Bhotekoshi offerings cite the same project figure. Some projections cover a project financed by a rights issue, not the issuer’s whole fleet. Delivered energy is compared only with contract or design energy where a filing states it, which is possible for three companies. This is not a like-for-like test of every offering projection.
- **Few paired comparisons.** One cost pair, four companies with EPS pairs (seven pairs) and three COD pairs exist. A blank cell is a gap in the dataset, not evidence of on-time or on-budget delivery.
- **Computed values.** COD slips use a mid-month convention for promised dates and a BS to AD conversion, so they are approximate to about 0.1 year. NEA's required COD can be amended; the earliest listed version is used.
- **Accumulated losses cover only the pilot.** Latest-year accumulated deficits are on record for Upper Tamakoshi (NPR 11,760 m, secondary), Rasuwagadhi (NPR 2,257.06 m), Sanjen (NPR 592.81 m), Madhya Bhotekoshi (NPR 225.26 m), Khanikhola (NPR 122.44 m) and National Hydro (NPR 111.89 m), six of the 13 companies with a figure (Sahas Urja has none). That is a count within a pilot, not a share of the 112 listed companies.
- **Open data tasks.** Governance flags and dated market capitalisation are not collected, revenue and debt are missing for Arun Valley and Himalayan Power Partner, audited reports are missing for the nine companies whose rows are NEPSE mirrors, and eight of the 14 companies have no rating on file ([[data-nepse-hydro-performance]]).

## Related

- Plants: [[upper-tamakoshi]], [[rasuwagadhi]], [[sanjen]], [[madhya-bhotekoshi]], [[upper-chameliya]], [[mai]], [[sahas-urja]], [[chilime]], [[dordi-khola]]
- Data: [[data-listed-hydro-companies]], [[data-nepse-hydro-performance]], [[data-plant-annual-generation]], [[data-major-developers]], [[data-open-data-catalog]]
- Concepts and events: [[ipo-hydropower-bailout]], [[nea-triple-authority]], [[bhotekoshi-trishuli-flood-2026]]

## Sources

- [[sebon-hydropower-offering-records]]
- [[icra-nepal-hydropower-ratings-2026]]
- [[nepse-listed-hydropower-discovery-2026]]
- [[nea-annual-report-fy2025-26]]
- [[nea-annual-report-fy2019-20]]
- [[nea-annual-report-fy2020-21]]
- [[api-power-disclosures]]
- [[sanima-mai-disclosures]]
- [[sahas-urja-disclosures]]
- [[utkhpl-disclosures-2026]]
