# Culvert inspection list, re-issued with the NAACC records linked (30 Nov 2026)

Replaces the condition column of the 24 Nov list (`PARAMETRIC_CLEAN.md`, Fig. 2). The ranking rule is unchanged (100 % blockage, added
water above the road crest, ties by pool rise; same runs). Two readout fixes, fixed before the rerun (`proto/inspection_relink.py`):
1. each crossing takes the NAACC survey within 40 m, placed by its crossing code (exact position), not by the rounded latitude in our
   copy (section 4b of `docs/proto/naacc/NAACC_FULL_PULL.md`);
2. one culvert, one row: crossings within 10 m of a higher-ranked one are merged.

| # | Crossing | Added water over the road (blocked) | Pool rise | NAACC survey | Crossing condition | Condition score (0–1, 0 = worst) | On the 24 Nov list |
|---|---|---|---|---|---|---|---|
| 1 | Dewey Street, Fitchburg (= also u67108) | +1.01 m | +2.48 m | 2025-05-15 | OK | 0.1 | yes |
| 2 | Meadow Pond Drive, Leominster | +0.66 m | +2.9 m | 2025-04-22 | survey, no condition value | – | yes |
| 3 | Commercial St, Fitchburg | +0.43 m | +1.76 m | – | no NAACC record | – | yes |
| 4 | Tisdale Street and Manchaster Street, Leominster | +0.43 m | +1.42 m | 2025-04-14 | OK | 1.0 | yes |
| 5 | Manchester St, Leominster | +0.3 m | +1.05 m | 2025-04-14 | survey, no condition value | – | yes |
| 6 | Ball Hill Road, Princeton | +0.25 m | +0.33 m | 2017-11-15 | Poor | – | yes |
| 7 | Pratt St, Fitchburg | +0.19 m | +4.69 m | 2025-05-11 | survey, no condition value | – | yes |
| 8 | Lakeview Dr, Leominster | +0.18 m | +1.24 m | 2024-12-19 | Poor | – | yes |
| 9 | Theresa Ave, Leominster | +0.15 m | +1.78 m | 2025-04-17 | survey, no condition value | – | yes |
| 10 | Pleasant St, Leominster | +0.14 m | +3.32 m | 2025-03-14 | Poor | 0.8 | new (#10) |

- 24 Nov #1 and #7 were the same culvert (Dewey Street, Fitchburg): merged; Pleasant St (Leominster) moves in as #10.
- **5 of 10 now carry a condition** (Dewey St score 0.1 / "OK"; Tisdale St 1.0 / "OK"; Ball Hill Rd, Lakeview Dr, Pleasant St "Poor").
  4 have a 2025 survey with no condition value. **Only Commercial St (Fitchburg, North Nashua River) has no NAACC record.**
- Inspection priority, plain words: Dewey Street first (most water over the road when blocked, and the lowest condition score in the
  list); then the three "Poor" crossings and the four surveyed without a condition value; Commercial St has never been surveyed.
