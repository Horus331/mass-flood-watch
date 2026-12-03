# Road-closure prototype: jun2019e_transfer_jun2019e_eastboston_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2019-06-29T13:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 37,689 |
| Expected closures (sum of probabilities) | 53.2 |
| Segments with closure probability >= 50% | 1 (0.1 km) |
| Further segments that may close (stream reaches the road crest) | 3 (0.7 km) |
| Culverts overtopped / surcharged | 1 / 0 of 315 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 32.4 mm |
| Flood model run time | 1005 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Highland Avenue | Winchester | 0.52 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 16 mm (85% of the storm) |
| 2 | 0.06 | Central Street | Saugus | 0.14 m of water at peak; worst hour 10 mm (89% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.06 | Elm Street | Saugus | 0.14 m of water at peak; worst hour 10 mm (89% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.06 | Elm Street | Saugus | 0.14 m of water at peak; worst hour 10 mm (89% of the storm) |
| 5 | 0.02 | South Street | Boston | 0.09 m of water at peak; worst hour 4 mm (78% of the storm) |
| 6 | 0.02 | Sunset Road | Winchester | 0.09 m of water at peak; worst hour 16 mm (84% of the storm) |
| 7 | 0.02 | Zito Drive | Saugus | 0.09 m of water at peak; worst hour 10 mm (92% of the storm) |
| 8 | 0.01 | Washington Street | Winchester | 0.08 m of water at peak; worst hour 16 mm (84% of the storm) |
| 9 | 0.01 | Washington Street | Winchester | 0.08 m of water at peak; worst hour 16 mm (84% of the storm) |
| 10 | 0.01 | Washington Street | Winchester | 0.08 m of water at peak; worst hour 16 mm (84% of the storm) |
| 11 | 0.01 | Washington Street | Winchester | 0.08 m of water at peak; worst hour 16 mm (84% of the storm) |
| 12 | 0.01 | Route 28 | Somerville | 0.08 m of water at peak; worst hour 15 mm (77% of the storm) |
| 13 | 0.01 | Route 28 | Somerville | 0.08 m of water at peak; worst hour 16 mm (79% of the storm) |
| 14 | 0.01 | Charles Street | Malden | 0.08 m of water at peak; worst hour 16 mm (100% of the storm) |
| 15 | 0.01 | Whitby Street | Boston | 0.07 m of water at peak; worst hour 24 mm (96% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
