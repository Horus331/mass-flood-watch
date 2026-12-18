# DEPTH1: model water level vs USGS gauges (proto/depth_eval.py; rules in PREREG_DEPTH1.md)

Tier A, deployed model, 23 catalogue storms, 40 gauge-storm pairs (gap-flagged pairs and the sep2023 tuning gauges apart). Decides nothing.

| quantity | n | bias (m) | MAE (m) | RMSE (m) | R² | NSE | KGE |
|---|---|---|---|---|---|---|---|
| peak stage rise (primary) | 40 | -0.33 | 0.36 | 0.48 | 0.64 | 0.34 | 0.46 |
| open storms, peak stage rise (tier B, 57 storms) | 76 | -0.13 | 0.25 | 0.41 | 0.15 | -0.02 | 0.22 |
| peak water-surface elevation (inflated, see prereg) | 40 | 0.49 | 2.68 | 4.95 | 0.99 | 0.99 | 0.96 |
| Texas State poster, Hurricane Ike depths (context only) | | | 0.48 | 0.64 | 0.65 | 0.57 | 0.76 |

- Mean observed rise 0.7 m, mean modelled rise 0.38 m.
- Gauges where the river rose at least 0.3 m but the model shows no rise: 7 of 40.
- sep2023 tuning gauges, apart: {'n': 1}.
- Gap-flagged pairs, apart: 1.
- Moriasi et al. (2015) rating words are not used until quoted from the paper itself.

| storm | gauges | bias (m) | MAE (m) |
|---|---|---|---|
| aug2018b | 4 | -0.29 | 0.33 |
| aug2019 | 1 | None | None |
| aug2020b | 2 | -0.27 | 0.27 |
| aug2021 | 3 | -0.24 | 0.42 |
| aug2023 | 2 | -0.16 | 0.16 |
| aug2023b | 2 | -0.43 | 0.43 |
| aug2026 | 2 | -0.21 | 0.21 |
| jul2019 | 1 | None | None |
| jul2021 | 1 | None | None |
| jul2021b | 2 | -0.44 | 0.45 |
| jul2023 | 1 | None | None |
| jul2023b | 2 | -0.53 | 0.53 |
| jul2023c | 2 | -0.35 | 0.35 |
| jul2023d | 2 | 0.08 | 0.08 |
| jun2020 | 2 | -0.16 | 0.17 |
| jun2020b | 1 | None | None |
| may2018 | 2 | -0.27 | 0.27 |
| sep2018b | 1 | None | None |
| sep2018m | 1 | None | None |
| sep2018w | 1 | None | None |
| sep2019 | 2 | 0.05 | 0.14 |
| sep2021 | 2 | -1.08 | 1.08 |
| sep2022 | 1 | None | None |

| storm | gauge | observed rise (m) | modelled rise (m) |
|---|---|---|---|
| aug2018b | 01095220 STILLWATER RIVER NEAR STERLING, MA | 0.3 | 0.17 |
| aug2018b | 01095375 QUINAPOXET RIVER AT CANADA MILLS NEAR HOLDEN, MA | 0.38 | 0.12 |
| aug2018b | 01095434 GATES BROOK NEAR WEST BOYLSTON, MA | 0.85 | 0.0 |
| aug2018b | 01095503 NASHUA RIVER, WATER STREET BRIDGE, AT CLINTON, MA | 0.12 | 0.21 |
| aug2019 | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 1.11 | 0.37 |
| aug2020b | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 0.65 | 0.17 |
| aug2020b | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.05 | 0.0 |
| aug2021 | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 1.64 | 1.0 |
| aug2021 | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.36 | 0.02 |
| aug2021 | 01110500 BLACKSTONE RIVER AT NORTHBRIDGE, MA | 1.42 | 1.69 |
| aug2023 | 01098500 COCHITUATE BK BL LAKE COCHITUATE AT FRAMINGHAM, MA | 0.27 | 0.08 |
| aug2023 | 01098530 SUDBURY RIVER AT SAXONVILLE, MA | 1.1 | 0.98 |
| aug2023b | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 0.93 | 0.29 |
| aug2023b | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.21 | 0.0 |
| aug2026 | 01094400 NORTH NASHUA RIVER AT FITCHBURG, MA | 1.03 | 0.96 |
| aug2026 | 01094500 NORTH NASHUA RIVER NEAR LEOMINSTER, MA | 2.2 | 1.85 |
| jul2019 | 01175670 SEVENMILE RIVER NEAR SPENCER, MA | 0.3 | 0.03 |
| jul2021 | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 1.68 | 0.41 |
| jul2021b | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 1.17 | 0.43 |
| jul2021b | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.15 | 0.0 |
| jul2023 | 01175670 SEVENMILE RIVER NEAR SPENCER, MA | 0.24 | 0.0 |
| jul2023b | 01095375 QUINAPOXET RIVER AT CANADA MILLS NEAR HOLDEN, MA | 0.61 | 0.23 |
| jul2023b | 01095434 GATES BROOK NEAR WEST BOYLSTON, MA | 0.68 | 0.0 |
| jul2023c | 01094400 NORTH NASHUA RIVER AT FITCHBURG, MA | 0.88 | 0.64 |
| jul2023c | 01094500 NORTH NASHUA RIVER NEAR LEOMINSTER, MA | 2.12 | 1.66 |
| jul2023d | 01172500 WARE RIVER NEAR BARRE, MA | 0.0 | 0.0 |
| jul2023d | 01173000 WARE RIVER AT INTAKE WORKS NEAR BARRE, MA | 0.24 | 0.41 |
| jun2020 | 01103280 CHARLES RIVER AT MEDWAY, MA | 0.45 | 0.39 |
| jun2020 | 01111212 BLACKSTONE RIVER, RT 122 BRIDGE NEAR UXBRIDGE, MA | 0.77 | 0.5 |
| jun2020b | 01163200 OTTER RIVER AT OTTER RIVER, MA | 0.31 | 0.0 |
| may2018 | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 0.62 | 0.17 |
| may2018 | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.1 | 0.0 |
| sep2018b | 01163200 OTTER RIVER AT OTTER RIVER, MA | 0.36 | 0.0 |
| sep2018m | 01111212 BLACKSTONE RIVER, RT 122 BRIDGE NEAR UXBRIDGE, MA | 0.74 | 0.63 |
| sep2018w | 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA | 0.19 | 0.0 |
| sep2019 | 01110500 BLACKSTONE RIVER AT NORTHBRIDGE, MA | 0.45 | 0.36 |
| sep2019 | 01111212 BLACKSTONE RIVER, RT 122 BRIDGE NEAR UXBRIDGE, MA | 0.31 | 0.5 |
| sep2021 | 01095434 GATES BROOK NEAR WEST BOYLSTON, MA | 0.77 | 0.0 |
| sep2021 | 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBURY, MA | 2.14 | 0.74 |
| sep2022 | 01123600 QUINEBAUG R BL WESTVILLE DAM NR SOUTHBRIDGE, MA | 0.14 | 0.0 |

Tier B (open storms, written down before any number): mean observed rise 0.34 m, modelled 0.22 m; river rose at least 0.3 m but the model shows no rise at 1 of 76 pairs; gap-flagged pairs apart: 0.

## Split by drainage area (added 18 Dec 2026, descriptive; from the 15:45Z autopilot backlog item)

Tier A pairs (40 gauge-storm pairs, deployed runs), peak stage rise, grouped by the gauge's drainage area:

| drainage area | pairs | observed rise | model rise | mean error | model rise under 5 cm |
|---|---|---|---|---|---|
| under 100 km² | 15 | 0.34 m | 0.02 m | -0.32 m | 13 of 15 |
| 100-300 km² | 20 | 0.96 m | 0.55 m | -0.41 m | 2 of 20 |
| 300-1000 km² | 5 | 0.74 m | 0.74 m | 0.00 m | 0 of 5 |

The low bias is not uniform: on the big rivers the model's rise matches, while at small-stream gauges it barely rises at all. That points to
runoff or channel conveyance in small catchments (or a 20 m grid that cannot hold a narrow channel), not to missing inflow at the box edge.
Nothing is changed from this; any fix gets its own pre-registration. Script: inline readout of DEPTH1.json pairs_list.
