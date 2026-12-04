# Road-closure prototype: jul2021k_transfer_jul2021k_salemmaritimenhs_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2021-07-12T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 20,064 |
| Expected closures (sum of probabilities) | 29.9 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 2 (0.1 km) |
| Culverts overtopped / surcharged | 3 / 1 of 669 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 25.9 mm |
| Flood model run time | 1303 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.20 | Longham Road | Beverly | 0.22 m of water at peak; worst hour 22 mm (55% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.10 | Central Street | Saugus | 0.17 m of water at peak; worst hour 10 mm (32% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 10 mm (32% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 10 mm (32% of the storm) |
| 5 | 0.10 | Larch Row | Wenham | 0.17 m of water at peak; worst hour 22 mm (54% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.06 | Boston Street | Peabody | 0.14 m of water at peak; worst hour 10 mm (34% of the storm) |
| 7 | 0.06 | Boston Street | Peabody | 0.14 m of water at peak; worst hour 10 mm (34% of the storm) |
| 8 | 0.05 | Russell Street | Peabody | 0.14 m of water at peak; worst hour 14 mm (41% of the storm); water beside the road 0.36 m below its crest (design freeboard 0.30 m; P 0.34) |
| 9 | 0.04 | Howley Street | Peabody | 0.13 m of water at peak; worst hour 11 mm (34% of the storm) |
| 10 | 0.04 | Goodwin Road | Beverly | 0.12 m of water at peak; worst hour 23 mm (60% of the storm); water beside the road 0.41 m below its crest (design freeboard 0.30 m; P 0.24) |
| 11 | 0.04 | Greenwood Avenue | Beverly | 0.12 m of water at peak; worst hour 23 mm (60% of the storm) |
| 12 | 0.03 | Holly Lane | Beverly | 0.12 m of water at peak; worst hour 26 mm (57% of the storm) |
| 13 | 0.03 | Holly Lane | Beverly | 0.12 m of water at peak; worst hour 26 mm (57% of the storm) |
| 14 | 0.03 | Foster Street | Peabody | 0.11 m of water at peak; worst hour 12 mm (36% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98) |
| 15 | 0.03 | Route 22 | Beverly | 0.11 m of water at peak; worst hour 26 mm (58% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
