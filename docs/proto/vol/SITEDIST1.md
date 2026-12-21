# SITEDIST1: distance from report sites to wet roads (descriptive; PREREG_SITEDIST1.md)

Reading (rule written first): **threshold or ranking**. Beds not in yet: ['ev20180814w3', 'ev20230706w3', 'ev20250510w3'].

| arm | sites | median distance to a road with 0.10 m+ (m) | within 100 m | over 200 m |
|---|---|---|---|---|
| A | 108 | 0.0 | 81 | 26 |
| B | 108 | 0.0 | 95 | 11 |
| C | 108 | 0.0 | 92 | 15 |
| D | 108 | 0.0 | 95 | 11 |

Site HAND as a percentile of the box's roads, leaving out HAND 0: median 65.03479125248508. Sites with HAND 0 (stream-mask flaw or truly on a stream): 96 of 108; within 30 m of a mapped stream: 27.

## Per bed, sites the control missed at 3 % (added after a first look; descriptive)

| bed | missed sites | A median m / within 100 m | B median m / within 100 m | C median m / within 100 m | D median m / within 100 m |
|---|---|---|---|---|---|
| ev20170712 | 1 | 3296.0 / 0 | 3233.0 / 0 | 3233.0 / 0 | 3233.0 / 0 |
| ev20221222 | 3 | 720.0 / 1 | 433.0 / 1 | 433.0 / 1 | 433.0 / 1 |
| ev20230702 | 3 | 3039.0 / 0 | 32.0 / 3 | 34.0 / 2 | 32.0 / 3 |
| ev20231218 | 14 | 1038.5 / 1 | 60.5 / 9 | 60.5 / 9 | 60.5 / 9 |
| sep2023 | 53 | 0.0 / 46 | 0.0 / 48 | 0.0 / 46 | 0.0 / 48 |


## Reconciliation and storm-weighted reading (added 21 Dec ~14:55Z, after the autopilot's 14:45Z review; the prereg rule and its reading stand)

- sep2023, sites the control missed (53): 14 have 0.10 m or more on one of their own matched roads (the same 14 CASE1 calls "ranked");
  18 more show 0 m only because a wet road touches theirs at a shared junction vertex (12 of those 18 have a single matched segment, so
  this is not over-generous match lists); 14 more are within 100 m. So "lose on rank" holds for about 14 sep2023 sites, not 46.
- The pooled reading ("threshold or ranking") is decided by sep2023, which holds 86 of the 108 sites. Storm-weighted (median of the
  per-bed medians for missed sites): A 1038 m, B 60 m, C 60 m, D 60 m.
- Plain reading: mixed by storm. In sep2023 (a wet storm) most misses sit on or next to water and lose on rank; in the dry beds the
  water is far in the control (0.7-3.3 km) and arm C brings it close in two of four (ev20231218 9 of 14 within 100 m, ev20230702).
