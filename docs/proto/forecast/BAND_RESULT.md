# Band coverage test (N5): result, 3 Dec 2026

Pre-registration `PREREG_BAND_COVERAGE.md` (19daebd95d) + execution note (f42dd2a0fb), scored once by `proto/band_eval.py`
(`band_result.json`). Normal = deployed settings (recalibration round 1 not adopted); dry = ARC I, wet = ARC III, same settings otherwise.
23 held-out District 3 storms, 98 report sites, all 46 band runs completed, none missing. Flag = the published rule (P ≥ 0.5).

| | Sites hit (rule) | Segments flagged | Lift |
|---|---|---|---|
| Normal (N) | 6 | 423 | 18.4 |
| Normal or wet (U) | 12 (+6) | 759 (1.79×) | added sites: 23.1 |
| Dry (D) | 3 | – | – |

Rule: added sites ≥ 3 (6, pass); added-site lift ≥ normal lift (23.1 ≥ 18.4, pass); flags ≤ 2× normal (1.79×, pass). **Verdict: band useful.**
Without the 26 sites within 150 m of the 29 H1 sites (72 sites): N 2, U 8 (+6), flags 1.79×, added-site lift 29.1 vs 7.6: also useful.

The 6 added sites come from 5 storms (sep2021 +2; aug2026, sep2022, sep2018, jul2021b +1 each). The dry bound keeps half of the normal
hits (3 of 6). Reporting only: the headline forecast is unchanged. Running the dry/wet bound runs live (+2 runs per fired cycle, band shown
per road) is a live change and needs Mo's yes.
