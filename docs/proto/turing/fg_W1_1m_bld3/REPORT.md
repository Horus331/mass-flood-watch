# Road-closure prototype: aug2021_proto_fg_W1_1m_bld3

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 1 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 15.9 |
| Segments with closure probability >= 50% | 15 (8.8 km) |
| Further segments that may close (stream reaches the road crest) | 171 (55.1 km) |
| Culverts overtopped / surcharged | 1 / 0 of 27 |
| Road segments cut off from hospitals | 159 |
| Worst added trip time to a hospital | 4.8 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 1463 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 2.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.71 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 1.0 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.71 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 2 | 1.00 | Cambridge Street | Worcester | 0.74 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.79 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 3 | 1.00 | Kansas Street | Worcester | 0.74 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.84 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 4 | 0.97 | Southgate Street | Worcester | 0.50 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.93 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 1.0 ha) (P 1.00) |
| 5 | 0.96 | Quinsigamond Avenue | Worcester | 0.48 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 27 mm (47% of the storm) |
| 6 | 0.94 | Ellsworth Street | Worcester | 0.45 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 0.98) |
| 7 | 0.92 | Southbridge Street | Worcester | 0.44 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 5.25 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 11.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.89 | Gardner Street | Worcester | 0.42 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.89 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.79 | Saint Johns Road | Worcester | 0.38 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 1.02 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 29 mm; catchment 2.8 ha) (P 1.00) |
| 10 | 0.64 | Cambridge Place | Worcester | 0.34 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.34 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 11 | 0.57 | Scott Street | Worcester | 0.32 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 0.3 ha) (P 1.00) |
| 12 | 0.56 | Fern Street | Worcester | 0.32 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (46% of the storm); water beside the road 1.98 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.4 ha) (P 1.00) |
| 13 | 0.56 | Bigelow Street | Worcester | 0.32 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 0.98) |
| 14 | 0.54 | Lamartine Street | Worcester | 0.31 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 2.48 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00); a culvert within 100 m is overtopped |
| 15 | 0.52 | Quinsigamond Avenue | Worcester | 0.30 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 14.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.84 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
