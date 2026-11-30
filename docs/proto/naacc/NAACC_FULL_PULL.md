# NAACC culvert data: full pull by watershed (30 Nov 2026)

Brief: `claude/model_colab/2026-11-30_Prompt_NAACC_Full_Pull.md` (Mo approved 11:50 ET; source: Stefanie Covino, Blackstone Watershed
Collaborative). **Data collection only.** Nothing in the model changed; the copy in use (`docs/network/naacc_ma.json`, 21 Oct) is kept.

## In plain words (for Mo)
- **Our copy was already wider than the brief assumed.** The model does not use the CMRPC-only set (5,535). Since 21 Oct it has used the
  statewide NAACC and UMass surveys (11,737 crossings, newest survey per crossing, with condition scores). Leominster and Fitchburg
  are in it.
- **The new pull adds little:** 12 new crossings in District 3 towns, 42 with a newer survey than our copy, and 41 that now have a
  condition score. So the data was mostly there already.
- **The useful finding is about our inspection list.** The 24 Nov list said 7 of the 10 culverts were "not assessed". In fact 6 of
  those 7 have a NAACC field survey from Dec 2024 to May 2025 at the same spot. For 3 of them (Meadow Pond Dr, Manchester St, Pratt St)
  the record was attached, but its condition field is empty ("No data"), and our table printed that as "not assessed". For the other 3
  (Lakeview Dr, Theresa Ave, the unnamed Fitchburg road), the record sits 1 m away and was never attached to our crossing. Only
  Commercial St (Fitchburg, North Nashua River) has no record at all.
- **The list also counted one culvert twice:** #1 Dewey Street and #7 (unnamed road, Fitchburg) are the same crossing. That crossing
  has a 2025 condition score of 0.1 on NAACC's 0–1 scale (0 = worst). "OK" in our table came from a different field.
- **The CMRPC hub holds the same NAACC data,** older (to 9 Oct) and with fewer fields. It adds one thing: 8,364 crossing locations in
  District 3 towns that **nobody has assessed yet**. That is a ready list of where condition data is missing.

## 1. Watersheds (USGS WBD HUC8 × the model's District 3 road graph, by road length)
| HUC8 | Watershed | Share of District 3 roads | NAACC watershed id |
|---|---|---|---|
| 01070005 | Concord (SuAsCo) | 24.1 % | 280 |
| 01090003 | Blackstone | 21.6 % | 286 |
| 01070004 | Nashua | 20.1 % | 279 |
| 01090001 | Charles | 10.8 % | 248 |
| 01100001 | Quinebaug (incl. French) | 9.5 % | 157 |
| 01080204 | Chicopee | 6.5 % | 282 |
| 01070006 | Merrimack | 4.7 % | 283 |
| 01080202 | Millers | 2.6 % | 281 |
| 01090004 | Narragansett | < 0.1 % | not pulled |

Method: segment start points in WBD polygons (hydro.nationalmap.gov WBD layer 4); 0.1 % of road length unassigned (edge). The
Narragansett sliver (Foxborough, Wrentham) holds 65 crossings that are in our copy but outside this pull.

## 2. The pull
- NAACC Data Center (naacc.org), public search and export, no login. The Data Center says most data can be searched, viewed and
  downloaded without logging on. Search: the 8 watersheds above, all states, all survey dates.
- Files are in `data/naacc/2026-11-30/`, with `provenance.json` holding the URLs, SHA-256 and the search.

| Dataset | Rows | MA rows in District 3 towns |
|---|---|---|
| NAACC after 6/1/2015, aquatic connectivity, detailed | 5,977 | 3,621 |
| Culvert Condition, 2018 NAACC protocol | 2,465 | 1,231 |
| UMass Stream Continuity 2005–2017 | 1,797 | 450 |

Newest survey in the pull: 18 Nov 2026.

## 3. Compared with the copy in use (`proto/naacc_compare.py` → `COMPARE_2026-11-30.json`)
**Crossings in District 3 towns**
- **Count:** 3,436 in our copy, 3,388 in the pull (the pull leaves out the 65 Narragansett-watershed crossings).
- **New crossings:** 12. By town: Carlisle 7, Grafton 2, Holland 1, Brookfield 1, Fitchburg 1.
- **Newer survey than our copy:** 42.
- **Condition score:** 41 crossings now have one that was empty before. In total, 984 of the pull's crossings have a condition score, against 957 in our copy.
- **Aquatic-passage score:** none newly filled.
- **More than one survey date:** 185 crossings. The pull keeps every survey; our copy kept only the newest.

## 4. The 24 Nov inspection list, re-checked
"Before" is the condition column of the 24 Nov table. The photo link is the NAACC survey page, which shows the inlet and outlet photos.

| # | Crossing | Before | NAACC record | Last survey | Condition score (2018 protocol) | Aquatic evaluation | Survey page (photos) |
|---|---|---|---|---|---|---|---|
| 1 | Dewey Street, Fitchburg | OK | yes | 2025-05-15 | 0.1 (2025-05-15) | no score (missing data) | https://naacc.org/naacc_display_crossing.cfm?aqId=107453 |
| 2 | Meadow Pond Drive, Leominster | not assessed | yes | 2025-04-22 | surveyed, no score | No barrier | https://naacc.org/naacc_display_crossing.cfm?aqId=108186 |
| 3 | Commercial St, Fitchburg (North Nashua River) | not assessed | **no** | – | – | – | – |
| 4 | Tisdale St / Manchester St, Leominster | OK | yes | 2025-04-14 | 1.0 (2025-04-14) | no score (missing data) | https://naacc.org/naacc_display_crossing.cfm?aqId=107958 |
| 5 | Manchester St, Leominster | not assessed | yes (1 m) | 2025-04-14 | none | No barrier | https://naacc.org/naacc_display_crossing.cfm?aqId=107971 |
| 6 | Ball Hill Road, Princeton | Poor | yes | 2017-11-15 | none | Minor barrier | https://naacc.org/naacc_display_crossing.cfm?aqId=56148 |
| 7 | (unnamed), Fitchburg | not assessed | **same crossing as #1** (1 m) | 2025-05-15 | 0.1 | – | https://naacc.org/naacc_display_crossing.cfm?aqId=107453 |
| 8 | Pratt St, Fitchburg | not assessed | yes (1 m) | 2025-05-11 | none | No barrier | https://naacc.org/naacc_display_crossing.cfm?aqId=107193 |
| 9 | Lakeview Dr, Leominster | not assessed | yes (1 m) | 2024-12-19 | none (crossing condition field: Poor) | Insignificant barrier | https://naacc.org/naacc_display_crossing.cfm?aqId=105956 |
| 10 | Theresa Ave, Leominster | not assessed | yes (1 m) | 2025-04-17 | surveyed, no score | no score (missing data) | https://naacc.org/naacc_display_crossing.cfm?aqId=108130 |

**Why "not assessed" was misleading.** All of these records were already in our 21 Oct copy. Two things went wrong in the table:
- **The column showed the "crossing condition" field, and printed "No data" as "not assessed".** Meadow Pond Dr, Manchester St and
  Pratt St are like this: they have a survey, but no condition value.
- **Three inventory crossings (`u…` ids) were never linked to the NAACC record 1 m away:** Lakeview Dr (crossing condition "Poor"),
  Theresa Ave and the unnamed Fitchburg road. The `naacc_merge.py` 40 m join attached those surveys elsewhere, or added them as
  separate rows. That is also why #1 and #7 are the same culvert twice: one row is the NAACC record, the other the unlinked inventory
  point.

The ranking itself (water over the road when blocked) is unaffected. Two fields should not be confused:
- **"Crossing condition"** (OK / Poor / Critical): the field crew's quick rating on the aquatic survey.
- **"Condition score"** (0–1): from the separate 2018 condition protocol.

For example, Dewey Street is "OK" on the first and 0.1 on the second.

## 5. CMRPC culvert hub (https://culverts-cmrpc.hub.arcgis.com/, owner `trans_cmrpc`)
- **Two public feature services (layers last edited 16 Oct 2026):**
  - `Culverts_in_CMMPO_Region` (5,535 points: the set the brief refers to)
  - `naacc_crossing_points_view`, "Culverts in Massachusetts" (31,221 points, 8,458 assessed)
- **Fields:** Assessed, SurveyID, CrosCode, CrosType, AopNaacc, AqScNaac, DateObsd, Eval, Road, StrmName, CrTown, coordinates,
  gTown, gWshed, gState, NoCross, Approved. There is **no** size, material, condition score or blockage, so it has fewer fields than
  the NAACC export.
- **Same data as NAACC:** 3,040 of the hub's 3,065 assessed District 3 crossings are in the pull. The other 25 are in the Narragansett
  sliver.
- **What the hub adds: 8,364 unassessed crossing locations in District 3 towns.** These are road–stream crossing points with no field
  survey, and they show where condition data is missing. Downloaded as `data/drainage/cmrpc_culvert_hub/` (provenance included).
- **Also on the hub:** town culvert assessment reports and dashboards (Blackstone 2025–26, Berlin 2024, Boylston 2024, Sturbridge
  2023, West Brookfield 2021).

## 6. Not done (needs Mo)
- **The swap is not done:** the new snapshot is not swapped into the model.
- **Inspection list correction:** it needs a fixed linking rule first. Proposal: an inventory crossing takes the NAACC record within
  40 m, as `naacc_merge.py` already does for the closure rule. It would also merge the duplicate #1/#7. Only after that is the
  table re-issued.
- **Photos are not copied:** the photos are linked, not copied.
