# Road-closure prototype: aug2021_proto_fg_W1_mg1m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 1 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 13.3 |
| Segments with closure probability >= 50% | 9 (6.4 km) |
| Further segments that may close (stream reaches the road crest) | 171 (53.8 km) |
| Culverts overtopped / surcharged | 1 / 0 of 27 |
| Road segments cut off from hospitals | 160 |
| Worst added trip time to a hospital | 5.4 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 1459 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.64 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.64 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 46.6 ha) (P 1.00) |
| 2 | 1.00 | Cambridge Street | Worcester | 0.86 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.76 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 46.6 ha) (P 1.00) |
| 3 | 1.00 | Kansas Street | Worcester | 0.79 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 2.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.79 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 46.6 ha) (P 1.00) |
| 4 | 0.92 | Southgate Street | Worcester | 0.44 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 1.1 ha) (P 1.00) |
| 5 | 0.89 | Gardner Street | Worcester | 0.42 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.43 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 1.0 ha) (P 0.98) |
| 6 | 0.85 | Quinsigamond Avenue | Worcester | 0.40 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 27 mm (47% of the storm) |
| 7 | 0.82 | Southbridge Street | Worcester | 0.39 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 5.37 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 11.9 ha) (P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.74 | Saint Johns Road | Worcester | 0.36 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 1.01 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 29 mm; catchment 2.9 ha) (P 1.00) |
| 9 | 0.55 | Scott Street | Worcester | 0.31 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.85 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 0.3 ha) (P 1.00) |
| 10 | 0.48 | Lamartine Street | Worcester | 0.30 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 8.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 2.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 46.6 ha) (P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.43 | Cambridge Place | Worcester | 0.28 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 2.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.28 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 46.6 ha) (P 1.00) |
| 12 | 0.38 | Route 146 | Worcester | 0.27 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (47% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.3 ha) (P 0.63) |
| 13 | 0.35 | Grand Street | Worcester | 0.26 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.26 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.28 | Sargent Street | Worcester | 0.24 m of water at peak; worst hour 27 mm (47% of the storm); water beside the road 0.94 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 46.6 ha) (P 1.00); a culvert within 100 m is overtopped |
| 15 | 0.28 | Quinsigamond Avenue | Worcester | 0.24 m of water at peak; worst hour 27 mm (47% of the storm); water beside the road 1.28 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 46.6 ha) (P 0.79); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
