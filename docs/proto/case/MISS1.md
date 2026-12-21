# MISS1: why the model misses reported sites (dev + open storms; held-out and locked storms excluded)

Pre-registration: PREREG_MISS1.md. 64 storm runs, 376 sites, 70 caught at 3 %, 306 missed.

**Biggest cause: street** (218 of 306 misses; share across storms 58%-84%).

| cause | misses | share (95 % over storms) | static H x V x C catches |
|---|---|---|---|
| the model had water on the road, but other roads ranked higher (just outside the 3 % budget) | 20 | 6% (0%-13%) | 4 |
| the model had water within 60 m but not on the road itself | 3 | 1% (0%-2%) | 1 |
| dry in the model; a small stream or culvert is next to the site (the 20 m grid barely raises small streams, see DEPTH1) | 37 | 12% (5%-20%) | 1 |
| dry in the model; a larger stream is next to the site, but the model kept it in its banks | 28 | 9% (5%-14%) | 11 |
| dry in the model; no stream or culvert nearby, so street drainage (pipes, catch basins) is the likely cause, and the model has no pipes | 218 | 72% (58%-84%) | 19 |

## Amendment 1 views (decision rule): verdict **street** (provisional: 19 Amendment 3 reruns not in yet)

| view | runs | sites | missed | ranked | beside | small_stream | stream_low | street | misses in box-dry runs | street outside box-dry |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 64 | 376 | 306 | 20 | 3 | 37 | 28 | 218 | 186 | 64 |
| rain_ok | 45 | 319 | 252 | 20 | 3 | 34 | 21 | 174 | 132 | 64 |
| rain_ok_plus_reruns | 45 | 319 | 252 | 20 | 3 | 34 | 21 | 174 | 132 | 64 |

| storm | sites | caught | ranked | beside | small_stream | stream_low | street |
|---|---|---|---|---|---|---|---|
| sep2023 | 86 | 33 | 14 | 3 | 18 | 1 | 17 |
| aug2021 | 55 | 11 | 6 | 0 | 0 | 8 | 30 |
| ev20150531 | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| ev20150929 | 5 | 1 | 0 | 0 | 0 | 1 | 3 |
| ev20151112 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20151215 | 3 | 0 | 0 | 0 | 0 | 1 | 2 |
| ev20160729 | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| ev20161027 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| ev20170627 | 4 | 1 | 0 | 0 | 0 | 0 | 3 |
| ev20170712 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| ev20170821 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20170905 | 2 | 0 | 0 | 0 | 0 | 1 | 1 |
| ev20180123 | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| ev20180302 | 6 | 0 | 0 | 0 | 1 | 0 | 5 |
| ev20180814 | 3 | 1 | 0 | 0 | 0 | 1 | 1 |
| ev20190606 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20200412 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20200430 | 3 | 0 | 0 | 0 | 1 | 1 | 1 |
| ev20201201 | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| ev20210429 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20210504 | 3 | 1 | 0 | 0 | 1 | 0 | 1 |
| ev20210527 | 4 | 0 | 0 | 0 | 1 | 2 | 1 |
| ev20220805 | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| ev20221017 | 3 | 2 | 0 | 0 | 0 | 0 | 1 |
| ev20221222 | 3 | 0 | 0 | 0 | 0 | 1 | 2 |
| ev20230125 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| ev20230314 | 5 | 0 | 0 | 0 | 0 | 1 | 4 |
| ev20230501 | 11 | 1 | 0 | 0 | 0 | 0 | 10 |
| ev20230520 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20230702 | 3 | 0 | 0 | 0 | 0 | 1 | 2 |
| ev20230706 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20231007 | 3 | 0 | 0 | 0 | 1 | 1 | 1 |
| ev20231021 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20231218 | 15 | 1 | 0 | 0 | 2 | 2 | 10 |
| ev20240109 | 7 | 1 | 0 | 0 | 0 | 1 | 5 |
| ev20240124 | 4 | 0 | 0 | 0 | 0 | 1 | 3 |
| ev20240306 | 6 | 0 | 0 | 0 | 0 | 0 | 6 |
| ev20240327 | 5 | 0 | 0 | 0 | 1 | 0 | 4 |
| ev20240411 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| ev20240501 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20240523 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20240622 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| ev20240625 | 4 | 1 | 0 | 0 | 0 | 1 | 2 |
| ev20240716 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| ev20250216 | 5 | 0 | 0 | 0 | 0 | 0 | 5 |
| ev20250306 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| ev20250314 | 6 | 0 | 0 | 0 | 1 | 0 | 5 |
| ev20250428 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20250504 | 4 | 1 | 0 | 0 | 0 | 0 | 3 |
| ev20250510 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20250515 | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| ev20250517 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20251020 | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| ev20251023 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| ev20251219 | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| ev20260303 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20260415 | 3 | 1 | 0 | 0 | 1 | 1 | 0 |
| ev20260514 | 3 | 1 | 0 | 0 | 1 | 0 | 1 |
| ev20260618 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| ev20260707 | 4 | 0 | 0 | 0 | 1 | 0 | 3 |
| ev20260729 | 6 | 1 | 0 | 0 | 1 | 2 | 2 |
| ev20260806 | 3 | 0 | 0 | 0 | 1 | 0 | 2 |
| ev20261130 | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| ev20261207 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
