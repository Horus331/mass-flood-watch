# Road-closure prototype: aug2021_proto_fg_W1_5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 5 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 3.1 |
| Segments with closure probability >= 50% | 2 (1.3 km) |
| Further segments that may close (stream reaches the road crest) | 37 (20.3 km) |
| Culverts overtopped / surcharged | 4 / 0 of 27 |
| Road segments cut off from hospitals | 162 |
| Worst added trip time to a hospital | 3.4 min |
| Heaviest hour of rain | 26.4 mm |
| Flood model run time | 21 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 84% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.99 | Southbridge Street | Worcester | 0.53 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 23 mm (76% of the storm); water beside the road 4.00 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 15.1 ha) (P 0.17); a culvert within 100 m is overtopped |
| 2 | 0.70 | Scott Street | Worcester | 0.35 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 24 mm (77% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 0.09 | Southgate Street | Worcester | 0.16 m of water at peak; worst hour 24 mm (75% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 3.1 ha) (P 0.20) |
| 4 | 0.08 | Canterbury Street | Worcester | 0.16 m of water at peak; worst hour 24 mm (75% of the storm); water beside the road 0.96 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 8.8 ha) (P 0.45) |
| 5 | 0.03 | Ellsworth Street | Worcester | 0.12 m of water at peak; worst hour 24 mm (77% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00) |
| 6 | 0.03 | Dorrance Street | Worcester | 0.11 m of water at peak; worst hour 23 mm (75% of the storm); cut off from hospitals |
| 7 | 0.03 | Maywood Street | Worcester | 0.11 m of water at peak; worst hour 25 mm (76% of the storm); water beside the road 1.13 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 0.02 | Cambridge Street | Worcester | 0.10 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 24 mm (75% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 59.8 ha) (P 0.78) |
| 9 | 0.02 | South Cambridge Street | Worcester | 0.09 m of water at peak; worst hour 23 mm (75% of the storm) |
| 10 | 0.02 | South Cambridge Street | Worcester | 0.09 m of water at peak; worst hour 23 mm (75% of the storm) |
| 11 | 0.01 | Bigelow Street | Worcester | 0.08 m of water at peak; worst hour 23 mm (76% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.01 | South Cambridge Street | Worcester | 0.07 m of water at peak; worst hour 23 mm (75% of the storm); water beside the road 0.47 m below its crest (design freeboard 0.30 m; P 0.13) |
| 13 | 0.01 | Birch Street | Worcester | 0.07 m of water at peak; worst hour 25 mm (76% of the storm); water beside the road 1.21 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.01 | Gardner Street | Worcester | 0.07 m of water at peak; worst hour 24 mm (77% of the storm); water beside the road 0.82 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.01 | Lamartine Street | Worcester | 0.06 m of water at peak; worst hour 24 mm (77% of the storm); water beside the road 1.46 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 59.8 ha) (P 0.34); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
