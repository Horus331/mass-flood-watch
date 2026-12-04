# Road-closure prototype: aug2018k_transfer_aug2018k_lawrence_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-08-11T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 17,303 |
| Expected closures (sum of probabilities) | 27.2 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 4 (0.7 km) |
| Culverts overtopped / surcharged | 5 / 0 of 781 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 16.0 mm |
| Flood model run time | 1292 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.50 | Bicknell Avenue | Methuen | 0.30 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 2 | 0.49 | Curtis Street | Methuen | 0.30 m of water at peak; worst hour 14 mm (28% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.20 | Logan Street | Lawrence | 0.21 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.04 m below its crest (design freeboard 0.30 m; P 0.96); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 26.0 ha) (P 0.20) |
| 4 | 0.16 | Route 110 | Lawrence | 0.20 m of water at peak; worst hour 14 mm (29% of the storm) |
| 5 | 0.16 | Knox Street | Lawrence | 0.20 m of water at peak; worst hour 14 mm (29% of the storm); water beside the road 0.13 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 26.0 ha) (P 0.22) |
| 6 | 0.14 | Lorenzo Circle | Methuen | 0.19 m of water at peak; worst hour 15 mm (29% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.10 | Route 110 | Methuen | 0.17 m of water at peak; worst hour 14 mm (28% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.07 | Juniper Street | Lawrence | 0.15 m of water at peak; worst hour 15 mm (31% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99) |
| 9 | 0.05 | Custer Street | Lawrence | 0.13 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.05 m below its crest (design freeboard 0.30 m; P 0.95) |
| 10 | 0.04 | Harmony Lane | Methuen | 0.13 m of water at peak; worst hour 13 mm (28% of the storm) |
| 11 | 0.03 | Park Street | Lawrence | 0.12 m of water at peak; worst hour 15 mm (32% of the storm); water beside the road 0.09 m below its crest (design freeboard 0.30 m; P 0.92) |
| 12 | 0.03 | Chippy Lane | Methuen | 0.11 m of water at peak; worst hour 11 mm (27% of the storm) |
| 13 | 0.03 | Alder Street | Lawrence | 0.11 m of water at peak; worst hour 15 mm (32% of the storm); water beside the road 0.11 m below its crest (design freeboard 0.30 m; P 0.90) |
| 14 | 0.03 | Milk Street | Methuen | 0.11 m of water at peak; worst hour 12 mm (27% of the storm) |
| 15 | 0.03 | Knox Street | Lawrence | 0.10 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.28 m below its crest (design freeboard 0.30 m; P 0.55) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
