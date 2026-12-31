# Open storms: baseline at the deployed settings (proto/events_open_report.py)

Red-line = P >= 0.5. Official = NWS, NOAA Storm Events, news or town record, curated; crowd = SeeClickFix 311 or MassDOT wet-road crash.
Nothing is tuned on these numbers. Changes under 5 points are possible noise.

## base_v1: first runs (Amendment 1: 69 storms from Oct 2014)

- 62 storms with a score (collected 2026-12-21T03:07Z).
- Official: 40 sites; red-line 2/40 = 5.0%; 3 % rate 11/40 = 27.5%.
- Crowd: 195 sites; red-line 0/195 = 0.0%; 3 % rate 17/195 = 8.5%.
- Red-line flags 130 of 291105 segments in the boxes (0.04%).
- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median 2.1 cm over 62 storms (under 5 cm in 58); 33% of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road 4 of 11; official sites with under 1 cm on their road 27 of 40.

| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |
|---|---|---|---|
| ev20150531 | 5 | 4 / 1 / 2 | 0 / 0 / 0 |
| ev20150929 | 89 | 2 / 1 / 1 | 3 / 0 / 0 |
| ev20151112 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20151215 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20160729 | 0 | 1 / 0 / 1 | 1 / 0 / 0 |
| ev20161027 | 1 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20170627 | 0 | 4 / 0 / 1 | 0 / 0 / 0 |
| ev20170712 | 0 | 1 / 0 / 0 | 0 / 0 / 0 |
| ev20170821 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20170905 | 0 | 0 / 0 / 0 | 2 / 0 / 0 |
| ev20180123 | 9 | 0 / 0 / 0 | 2 / 0 / 1 |
| ev20180302 | 5 | 5 / 0 / 0 | 1 / 0 / 0 |
| ev20180814 | 0 | 3 / 0 / 1 | 0 / 0 / 0 |
| ev20190606 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20200412 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20200430 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20201201 | 0 | 0 / 0 / 0 | 2 / 0 / 1 |
| ev20210429 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20210504 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20210527 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20220805 | 3 | 2 / 0 / 1 | 1 / 0 / 0 |
| ev20221017 | 1 | 0 / 0 / 0 | 3 / 0 / 2 |
| ev20221222 | 0 | 1 / 0 / 0 | 2 / 0 / 0 |
| ev20230125 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20230314 | 0 | 3 / 0 / 0 | 2 / 0 / 0 |
| ev20230501 | 0 | 0 / 0 / 0 | 11 / 0 / 1 |
| ev20230520 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20230702 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20230706 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231007 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231021 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231218 | 0 | 0 / 0 / 0 | 15 / 0 / 1 |
| ev20240109 | 1 | 3 / 0 / 1 | 4 / 0 / 0 |
| ev20240124 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240306 | 0 | 0 / 0 / 0 | 6 / 0 / 0 |
| ev20240327 | 0 | 0 / 0 / 0 | 5 / 0 / 0 |
| ev20240411 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240501 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20240523 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20240622 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240625 | 0 | 2 / 0 / 1 | 2 / 0 / 0 |
| ev20240716 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250216 | 0 | 0 / 0 / 0 | 5 / 0 / 0 |
| ev20250306 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250314 | 0 | 0 / 0 / 0 | 6 / 0 / 0 |
| ev20250428 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250504 | 0 | 0 / 0 / 0 | 4 / 0 / 1 |
| ev20250510 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250515 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20250517 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20251020 | 2 | 0 / 0 / 0 | 4 / 0 / 2 |
| ev20251023 | 0 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20251219 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260303 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20260415 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260514 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260618 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20260707 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20260729 | 14 | 1 / 0 / 0 | 5 / 0 / 1 |
| ev20260806 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20261130 | 0 | 4 / 0 / 2 | 0 / 0 / 0 |
| ev20261207 | 0 | 4 / 0 / 0 | 0 / 0 / 0 |

## a2_v1: Amendment 2 reruns (re-set windows)

- 6 storms with a score (collected 2026-12-21T04:05Z).
- Official: 0 sites; red-line 0/0 = 0.0%; 3 % rate 0/0 = 0.0%.
- Crowd: 16 sites; red-line 0/16 = 0.0%; 3 % rate 0/16 = 0.0%.
- Red-line flags 4 of 21337 segments in the boxes (0.02%).
- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median 3.4 cm over 6 storms (under 5 cm in 5); 56% of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road 0 of 0; official sites with under 1 cm on their road 0 of 0.

| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |
|---|---|---|---|
| ev20200607w2 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20210731w2 | 0 | 0 / 0 / 0 | 2 / 0 / 0 |
| ev20230920w2 | 1 | 0 / 0 / 0 | 6 / 0 / 0 |
| ev20240111w2 | 3 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20241219w2 | 0 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20260809w2 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |

## rcpeak_v1: base_v1 re-posted with PROTO_RC_PEAK=after_onset (PRERAIN_PEAK1, shadow; not the scoring default)

- 62 storms with a score (collected 2026-12-30T04:42Z).
- Official: 40 sites; red-line 2/40 = 5.0%; 3 % rate 9/40 = 22.5%.
- Crowd: 195 sites; red-line 0/195 = 0.0%; 3 % rate 15/195 = 7.9%.
- Red-line flags 102 of 291105 segments in the boxes (0.04%).
- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median 1.0 cm over 62 storms (under 5 cm in 58); 20% of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road 3 of 9; official sites with under 1 cm on their road 29 of 40.

| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |
|---|---|---|---|
| ev20150531 | 5 | 4 / 1 / 2 | 0 / 0 / 0 |
| ev20150929 | 76 | 2 / 1 / 1 | 3 / 0 / 0 |
| ev20151112 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20151215 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20160729 | 0 | 1 / 0 / 1 | 1 / 0 / 0 |
| ev20161027 | 0 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20170627 | 0 | 4 / 0 / 1 | 0 / 0 / 0 |
| ev20170712 | 0 | 1 / 0 / 0 | 0 / 0 / 0 |
| ev20170821 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20170905 | 0 | 0 / 0 / 0 | 2 / 0 / 0 |
| ev20180123 | 0 | 0 / 0 / 0 | 2 / 0 / 0 |
| ev20180302 | 5 | 5 / 0 / 0 | 1 / 0 / 0 |
| ev20180814 | 0 | 3 / 0 / 1 | 0 / 0 / 0 |
| ev20190606 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20200412 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20200430 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20201201 | 0 | 0 / 0 / 0 | 2 / 0 / 1 |
| ev20210429 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20210504 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20210527 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20220805 | 0 | 2 / 0 / 1 | 1 / 0 / 0 |
| ev20221017 | 0 | 0 / 0 / 0 | 3 / 0 / 2 |
| ev20221222 | 0 | 1 / 0 / 0 | 2 / 0 / 0 |
| ev20230125 | 0 | 0 / 0 / 0 | 4 / 0 / 1 |
| ev20230314 | 0 | 3 / 0 / 0 | 2 / 0 / 0 |
| ev20230501 | 0 | 0 / 0 / 0 | 11 / 0 / 1 |
| ev20230520 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20230702 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20230706 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231007 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231021 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231218 | 0 | 0 / 0 / 0 | 15 / 0 / 1 |
| ev20240109 | 1 | 3 / 0 / 1 | 4 / 0 / 0 |
| ev20240124 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240306 | 0 | 0 / 0 / 0 | 6 / 0 / 0 |
| ev20240327 | 0 | 0 / 0 / 0 | 5 / 0 / 0 |
| ev20240411 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240501 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20240523 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20240622 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20240625 | 0 | 2 / 0 / 1 | 2 / 0 / 0 |
| ev20240716 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250216 | 0 | 0 / 0 / 0 | 5 / 0 / 0 |
| ev20250306 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250314 | 0 | 0 / 0 / 0 | 6 / 0 / 0 |
| ev20250428 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250504 | 0 | 0 / 0 / 0 | 4 / 0 / 1 |
| ev20250510 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250515 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20250517 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20251020 | 1 | 0 / 0 / 0 | 4 / 0 / 2 |
| ev20251023 | 0 | 0 / 0 / 0 | 1 / 0 / 0 |
| ev20251219 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260303 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20260415 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260514 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20260618 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20260707 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20260729 | 14 | 1 / 0 / 0 | 5 / 0 / 1 |
| ev20260806 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20261130 | 0 | 4 / 0 / 0 | 0 / 0 / 0 |
| ev20261207 | 0 | 4 / 0 / 0 | 0 / 0 / 0 |

## bw0_v1: SCORE_START0: the 15 storms that start in rain, re-run with LF_BASEFLOW_WATER=0 (pin 45adfa29; only these 15)

- 15 storms with a score (collected 2026-12-31T00:15Z).
- Official: 13 sites; red-line 0/13 = 0.0%; 3 % rate 4/13 = 30.8%.
- Crowd: 56 sites; red-line 0/56 = 0.0%; 3 % rate 5/56 = 8.2%.
- Red-line flags 1 of 61656 segments in the boxes (0.00%).
- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median 1.0 cm over 15 storms (under 5 cm in 14); 24% of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road 1 of 4; official sites with under 1 cm on their road 10 of 13.

| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |
|---|---|---|---|
| ev20150531 | 0 | 4 / 0 / 2 | 0 / 0 / 0 |
| ev20160729 | 0 | 1 / 0 / 1 | 1 / 0 / 0 |
| ev20180302 | 0 | 5 / 0 / 0 | 1 / 0 / 0 |
| ev20180814 | 0 | 3 / 0 / 1 | 0 / 0 / 0 |
| ev20190606 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20201201 | 0 | 0 / 0 / 0 | 2 / 0 / 1 |
| ev20210527 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20230501 | 0 | 0 / 0 / 0 | 11 / 0 / 1 |
| ev20230702 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231218 | 1 | 0 / 0 / 0 | 15 / 0 / 1 |
| ev20240501 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250306 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250510 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250515 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260415 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |

## aq1_d_v1: AQUEDUCT1 step d: the same 15 with channels30_v3 (no buried aqueducts), LF_BASEFLOW_WATER=0 (pin 9f506ce3)

- 15 storms with a score (collected 2026-12-31T09:51Z).
- Official: 13 sites; red-line 0/13 = 0.0%; 3 % rate 4/13 = 30.8%.
- Crowd: 56 sites; red-line 0/56 = 0.0%; 3 % rate 5/56 = 9.3%.
- Red-line flags 1 of 61656 segments in the boxes (0.00%).
- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median 1.0 cm over 15 storms (under 5 cm in 14); 23% of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road 1 of 4; official sites with under 1 cm on their road 10 of 13.

| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |
|---|---|---|---|
| ev20150531 | 0 | 4 / 0 / 2 | 0 / 0 / 0 |
| ev20160729 | 0 | 1 / 0 / 1 | 1 / 0 / 0 |
| ev20180302 | 0 | 5 / 0 / 0 | 1 / 0 / 1 |
| ev20180814 | 0 | 3 / 0 / 1 | 0 / 0 / 0 |
| ev20190606 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20201201 | 0 | 0 / 0 / 0 | 2 / 0 / 1 |
| ev20210527 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20230501 | 0 | 0 / 0 / 0 | 11 / 0 / 1 |
| ev20230702 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20231218 | 1 | 0 / 0 / 0 | 15 / 0 / 1 |
| ev20240501 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250306 | 0 | 0 / 0 / 0 | 4 / 0 / 0 |
| ev20250510 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |
| ev20250515 | 0 | 0 / 0 / 0 | 3 / 0 / 1 |
| ev20260415 | 0 | 0 / 0 / 0 | 3 / 0 / 0 |

## aq1_d2_v1: not collected yet

