# Road-closure prototype: aug2021_proto_fg_W1_2m_bldg

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 2 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 8.4 |
| Segments with closure probability >= 50% | 6 (3.9 km) |
| Further segments that may close (stream reaches the road crest) | 126 (47.8 km) |
| Culverts overtopped / surcharged | 1 / 0 of 27 |
| Road segments cut off from hospitals | 150 |
| Worst added trip time to a hospital | 2.8 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 175 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Cambridge Street | Worcester | 1.15 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 3.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 2 | 0.83 | Gardner Street | Worcester | 0.40 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 2.33 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 0.80 | Southgate Street | Worcester | 0.38 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.73 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 13.3 ha) (P 0.94) |
| 4 | 0.79 | Kansas Street | Worcester | 0.38 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.48 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 5 | 0.70 | Scott Street | Worcester | 0.35 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 0.5 ha) (P 1.00) |
| 6 | 0.70 | Ellsworth Street | Worcester | 0.35 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 6.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 49.8 ha) (P 0.81) |
| 7 | 0.42 | Lamartine Street | Worcester | 0.28 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 8.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 1.91 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 49.8 ha) (P 0.57) |
| 8 | 0.35 | (unnamed) | Worcester | 0.26 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 9 | 0.32 | Saint Johns Road | Worcester | 0.25 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 6.5 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 29 mm; catchment 3.6 ha) (P 1.00) |
| 10 | 0.20 | Bigelow Street | Worcester | 0.22 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 6.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 49.8 ha) (P 0.60) |
| 11 | 0.17 | Grand Street | Worcester | 0.20 m of water at peak; worst hour 28 mm (48% of the storm); water beside the road 0.86 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.16 | Tainter Street | Worcester | 0.20 m of water at peak; worst hour 28 mm (47% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.12 | Canterbury Street | Worcester | 0.18 m of water at peak; worst hour 29 mm (48% of the storm); water beside the road 1.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 6.1 ha) (P 0.99) |
| 14 | 0.12 | Route 146 | Worcester | 0.18 m of water at peak; worst hour 29 mm (47% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.3 ha) (P 0.48) |
| 15 | 0.10 | Quinsigamond Avenue | Worcester | 0.17 m of water at peak; worst hour 27 mm (47% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
