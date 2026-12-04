# Road-closure prototype: jul2019h_transfer_jul2019h_lynn_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2019-07-31T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 33,334 |
| Expected closures (sum of probabilities) | 47.9 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 3 (0.1 km) |
| Culverts overtopped / surcharged | 1 / 0 of 300 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 42.0 mm |
| Flood model run time | 1688 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.10 | Central Street | Saugus | 0.17 m of water at peak; worst hour 18 mm (97% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 18 mm (97% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.10 | Elm Street | Saugus | 0.17 m of water at peak; worst hour 18 mm (97% of the storm) |
| 4 | 0.06 | Highland Avenue | Winchester | 0.14 m of water at peak; worst hour 4 mm (89% of the storm) |
| 5 | 0.03 | Washington Street | Lynn | 0.11 m of water at peak; worst hour 26 mm (94% of the storm); water beside the road -0.00 m below its crest (design freeboard 0.30 m; P 0.98) |
| 6 | 0.02 | Bryant Street | Malden | 0.10 m of water at peak; worst hour 17 mm (76% of the storm) |
| 7 | 0.02 | Brookline Street | Lynn | 0.10 m of water at peak; worst hour 25 mm (93% of the storm) |
| 8 | 0.02 | Herschel Street | Lynn | 0.10 m of water at peak; worst hour 25 mm (94% of the storm) |
| 9 | 0.02 | Normandy Road | Lynn | 0.09 m of water at peak; worst hour 25 mm (94% of the storm) |
| 10 | 0.02 | Suffolk Street | Malden | 0.09 m of water at peak; worst hour 17 mm (77% of the storm) |
| 11 | 0.02 | Winthrop Street | Boston | 0.09 m of water at peak; worst hour 18 mm (86% of the storm) |
| 12 | 0.02 | Memorial Park Avenue | Lynn | 0.09 m of water at peak; worst hour 30 mm (96% of the storm) |
| 13 | 0.01 | Woodcliff Street | Boston | 0.08 m of water at peak; worst hour 22 mm (86% of the storm) |
| 14 | 0.01 | Curwin Circle | Lynn | 0.08 m of water at peak; worst hour 26 mm (94% of the storm) |
| 15 | 0.01 | Washington Circle | Woburn | 0.08 m of water at peak; worst hour 4 mm (83% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
