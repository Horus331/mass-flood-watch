# Road-closure prototype: aug2021_proto_fg_W1_1m_bi2_cfl35

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 12.6 |
| Segments with closure probability >= 50% | 11 (6.8 km) |
| Further segments that may close (stream reaches the road crest) | 156 (53.1 km) |
| Culverts overtopped / surcharged | 0 / 0 of 27 |
| Road segments cut off from hospitals | 160 |
| Worst added trip time to a hospital | 4.6 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 31167 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Cambridge Street | Worcester | 1.61 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 3.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.61 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 2 | 1.00 | Kansas Street | Worcester | 0.64 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.69 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 3 | 0.99 | (unnamed) | Worcester | 0.53 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 4 | 0.97 | Southgate Street | Worcester | 0.49 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.93 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 1.0 ha) (P 1.00) |
| 5 | 0.94 | Ellsworth Street | Worcester | 0.45 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 0.98) |
| 6 | 0.89 | Gardner Street | Worcester | 0.42 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.89 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.80 | Saint Johns Road | Worcester | 0.38 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 1.02 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 29 mm; catchment 2.8 ha) (P 1.00) |
| 8 | 0.59 | Scott Street | Worcester | 0.32 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 0.3 ha) (P 1.00) |
| 9 | 0.56 | Fern Street | Worcester | 0.32 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (46% of the storm); water beside the road 1.98 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.4 ha) (P 1.00) |
| 10 | 0.56 | Lamartine Street | Worcester | 0.31 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 2.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 0.87) |
| 11 | 0.56 | Bigelow Street | Worcester | 0.31 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 6.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 0.98) |
| 12 | 0.49 | Quinsigamond Avenue | Worcester | 0.30 m of water at peak; worst hour 27 mm (47% of the storm) |
| 13 | 0.46 | Grand Street | Worcester | 0.29 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.89 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.34 | Southbridge Street | Worcester | 0.26 m of water at peak; worst hour 28 mm (48% of the storm); water beside the road 4.06 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 11.2 ha) (P 0.96) |
| 15 | 0.21 | Tainter Street | Worcester | 0.22 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.74 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
