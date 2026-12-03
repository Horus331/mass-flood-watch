# Road-closure prototype: jul2023f_transfer_jul2023f_wswrevere_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-16T10:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 29,921 |
| Expected closures (sum of probabilities) | 48.3 |
| Segments with closure probability >= 50% | 2 (0.3 km) |
| Further segments that may close (stream reaches the road crest) | 11 (2.8 km) |
| Culverts overtopped / surcharged | 8 / 1 of 663 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 22.5 mm |
| Flood model run time | 1422 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Highland Avenue | Winchester | 1.09 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 16 mm (30% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.65 | Rutledge Road | Peabody | 0.34 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 10.0 h into the storm; worst hour 19 mm (28% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 18 mm; catchment 8.2 ha) (P 0.67) |
| 3 | 0.28 | Russell Street | Peabody | 0.24 m of water at peak; worst hour 21 mm (35% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.61); a culvert within 100 m is overtopped |
| 4 | 0.19 | America Drive | Peabody | 0.21 m of water at peak; worst hour 20 mm (29% of the storm); water beside the road 0.09 m above its crest (design freeboard 0.30 m; P 0.99); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 14.1 ha) (P 0.24) |
| 5 | 0.18 | Skinner Lane | Lynnfield | 0.21 m of water at peak; worst hour 17 mm (28% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.12 | Roosevelt Avenue | Peabody | 0.18 m of water at peak; worst hour 20 mm (34% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99) |
| 7 | 0.12 | Conant Road | Winchester | 0.18 m of water at peak; worst hour 20 mm (36% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 0.12 | Harrison Avenue | Peabody | 0.18 m of water at peak; worst hour 20 mm (32% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.10 | Central Street | Saugus | 0.17 m of water at peak; worst hour 13 mm (29% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 13 mm (29% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 13 mm (29% of the storm) |
| 12 | 0.08 | Boston Street | Peabody | 0.16 m of water at peak; worst hour 18 mm (25% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.08 | Boston Street | Peabody | 0.16 m of water at peak; worst hour 18 mm (25% of the storm) |
| 14 | 0.07 | Bourque Road | Lynnfield | 0.15 m of water at peak; worst hour 16 mm (27% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.07 | Chestnut Street | Lynnfield | 0.15 m of water at peak; worst hour 15 mm (24% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
