# Road-closure prototype: sep2026f_transfer_sep2026f_newbedford_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2026-09-26T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 11,883 |
| Expected closures (sum of probabilities) | 24.7 |
| Segments with closure probability >= 50% | 1 (0.2 km) |
| Further segments that may close (stream reaches the road crest) | 27 (3.6 km) |
| Culverts overtopped / surcharged | 7 / 0 of 476 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 31.8 mm |
| Flood model run time | 1532 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.51 | Reed Road | Westport | 0.30 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 29 mm (45% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.46 | Pleasant Street | Fall River | 0.29 m of water at peak; worst hour 15 mm (29% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 28.9 ha) (P 0.55) |
| 3 | 0.46 | County Street | Fall River | 0.29 m of water at peak; worst hour 15 mm (29% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 28.9 ha) (P 0.55) |
| 4 | 0.46 | Pleasant Street | Fall River | 0.29 m of water at peak; worst hour 15 mm (29% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 28.9 ha) (P 0.55) |
| 5 | 0.27 | Carlisa Drive | Fall River | 0.24 m of water at peak; worst hour 14 mm (27% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00) |
| 6 | 0.23 | Bedford Street | Fall River | 0.23 m of water at peak; worst hour 14 mm (27% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.22 | Union Avenue | Westport | 0.22 m of water at peak; worst hour 29 mm (45% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.13 | Healy Street | Fall River | 0.19 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99) |
| 9 | 0.10 | Plymouth Avenue | Fall River | 0.17 m of water at peak; worst hour 15 mm (29% of the storm); water beside the road 0.14 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 91.4 ha) (P 0.20) |
| 10 | 0.09 | (unnamed) | Fall River | 0.17 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.13 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.07 | Route 6 | Dartmouth | 0.16 m of water at peak; worst hour 31 mm (47% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.07 | County Street | Fall River | 0.16 m of water at peak; worst hour 15 mm (28% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 28.9 ha) (P 0.97) |
| 13 | 0.07 | Route 6 | Dartmouth | 0.15 m of water at peak; worst hour 31 mm (47% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.07 | Route 177 | Westport | 0.15 m of water at peak; worst hour 29 mm (45% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.07 | Drift Road | Westport | 0.15 m of water at peak; worst hour 27 mm (44% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
