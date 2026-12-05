# Road-closure prototype: aug2021_proto_fg_W1_10m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 10 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 7.1 |
| Segments with closure probability >= 50% | 6 (2.8 km) |
| Further segments that may close (stream reaches the road crest) | 16 (9.0 km) |
| Culverts overtopped / surcharged | 9 / 0 of 27 |
| Road segments cut off from hospitals | 20 |
| Worst added trip time to a hospital | 5.1 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 19 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 74% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Cambridge Street | Worcester | 1.68 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 3.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 68.0 ha) (P 0.87); a culvert within 100 m is overtopped |
| 2 | 1.00 | Southbridge Street | Worcester | 1.69 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.09 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Dorrance Street | Worcester | 1.68 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 3.0 h into the storm; worst hour 28 mm (48% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | D Street | Worcester | 1.68 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 3.5 h into the storm; worst hour 28 mm (48% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | D Street | Worcester | 1.69 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 4.0 h into the storm; worst hour 28 mm (48% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Riley Street | Worcester | 1.68 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 4.0 h into the storm; worst hour 28 mm (48% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.02 | Canterbury Street | Worcester | 0.09 m of water at peak; worst hour 29 mm (48% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 7.8 ha) (P 0.74) |
| 8 | 0.01 | Lafayette Street | Worcester | 0.08 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 27 mm (47% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.01 | Sargent Street | Worcester | 0.07 m of water at peak; worst hour 27 mm (47% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.01 | Hollis Street | Worcester | 0.06 m of water at peak; worst hour 28 mm (47% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.01 | Lamartine Street | Worcester | 0.05 m of water at peak; worst hour 27 mm (47% of the storm); water beside the road 0.56 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 0.01 | Quinsigamond Avenue | Worcester | 0.05 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.14 m below its crest (design freeboard 0.30 m; P 0.85); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 68.0 ha) (P 0.32); a culvert within 100 m is overtopped |
| 13 | 0.01 | South Cambridge Street | Worcester | 0.05 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 2.5 h into the storm; worst hour 29 mm (48% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.01 | South Cambridge Street | Worcester | 0.05 m of water at peak; worst hour 29 mm (48% of the storm) |
| 15 | 0.01 | South Cambridge Street | Worcester | 0.05 m of water at peak; worst hour 29 mm (48% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
