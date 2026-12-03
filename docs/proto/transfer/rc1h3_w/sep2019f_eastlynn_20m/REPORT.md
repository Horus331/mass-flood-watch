# Road-closure prototype: sep2019f_transfer_sep2019f_eastlynn_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2019-09-02T15:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 33,950 |
| Expected closures (sum of probabilities) | 64.3 |
| Segments with closure probability >= 50% | 4 (1.3 km) |
| Further segments that may close (stream reaches the road crest) | 72 (9.6 km) |
| Culverts overtopped / surcharged | 1 / 1 of 557 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 34.4 mm |
| Flood model run time | 1658 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Highland Avenue | Winchester | 0.98 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 21 mm (76% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.98 | Route 99 | Boston | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 20 mm (82% of the storm); road sag 4.3 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 19 mm; catchment 13.2 ha) (P 0.98) |
| 3 | 0.98 | Rutherford Avenue | Boston | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 19 mm (82% of the storm); road sag 4.3 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 19 mm; catchment 13.2 ha) (P 0.98) |
| 4 | 0.57 | I-93 | Medford | 0.32 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 8.5 h into the storm; worst hour 27 mm (85% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); road sag 1.6 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 26 mm; catchment 25.1 ha) (P 0.86) |
| 5 | 0.30 | Pearson Road | Somerville | 0.25 m of water at peak; worst hour 26 mm (84% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 11.0 ha) (P 0.42) |
| 6 | 0.27 | Powder House Boulevard | Somerville | 0.24 m of water at peak; worst hour 27 mm (85% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.25 | Route 38 | Medford | 0.23 m of water at peak; worst hour 24 mm (83% of the storm); water beside the road 0.25 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 130.4 ha) (P 0.45) |
| 8 | 0.19 | Suffolk Street | Malden | 0.21 m of water at peak; worst hour 24 mm (86% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 84.6 ha) (P 0.84) |
| 9 | 0.19 | Metcalf Street | Medford | 0.21 m of water at peak; worst hour 27 mm (85% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 20.1 ha) (P 0.26) |
| 10 | 0.19 | Willis Avenue | Medford | 0.21 m of water at peak; worst hour 23 mm (83% of the storm); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 130.4 ha) (P 0.71) |
| 11 | 0.19 | Route 28 | Somerville | 0.21 m of water at peak; worst hour 21 mm (83% of the storm); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 21 mm; catchment 72.9 ha) (P 0.19) |
| 12 | 0.18 | Bryant Street | Malden | 0.21 m of water at peak; worst hour 24 mm (86% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99) |
| 13 | 0.18 | Bromfield Road | Somerville | 0.21 m of water at peak; worst hour 27 mm (84% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.17 | Boston Avenue | Medford | 0.20 m of water at peak; worst hour 26 mm (84% of the storm); water beside the road 0.15 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 25 mm; catchment 5.9 ha) (P 0.84) |
| 15 | 0.16 | Route 38 | Medford | 0.20 m of water at peak; worst hour 23 mm (83% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 130.4 ha) (P 0.25) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
