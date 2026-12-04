# Road-closure prototype: jul2023g_transfer_jul2023g_stoughton_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-16T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 16,556 |
| Expected closures (sum of probabilities) | 35.9 |
| Segments with closure probability >= 50% | 4 (0.5 km) |
| Further segments that may close (stream reaches the road crest) | 8 (1.7 km) |
| Culverts overtopped / surcharged | 24 / 0 of 694 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 41.2 mm |
| Flood model run time | 1018 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Route 1A | Westwood | 0.51 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 12 mm (26% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.73 | Bolivar Street | Canton | 0.36 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 30 mm (45% of the storm) |
| 3 | 0.61 | Mechanic Street | Canton | 0.33 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 13.5 h into the storm; worst hour 30 mm (45% of the storm) |
| 4 | 0.61 | Mechanic Street | Canton | 0.33 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 13.5 h into the storm; worst hour 30 mm (45% of the storm) |
| 5 | 0.46 | Mill Street | Stoughton | 0.29 m of water at peak; worst hour 33 mm (48% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.46 | Mill Street | Stoughton | 0.29 m of water at peak; worst hour 33 mm (47% of the storm) |
| 7 | 0.44 | Ramp | Randolph | 0.29 m of water at peak; worst hour 36 mm (48% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.38 | Ramp | Randolph | 0.27 m of water at peak; worst hour 36 mm (49% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.37 | Route 28 | Quincy | 0.27 m of water at peak; worst hour 35 mm (48% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.37 | Route 28 | Randolph | 0.27 m of water at peak; worst hour 35 mm (48% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.37 | Route 28 | Randolph | 0.27 m of water at peak; worst hour 35 mm (48% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.36 | Revolution Way | Canton | 0.27 m of water at peak; worst hour 28 mm (43% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 8.4 ha) (P 1.00) |
| 13 | 0.35 | Ramp | Quincy | 0.26 m of water at peak; worst hour 34 mm (47% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.35 | I-93 | Quincy | 0.26 m of water at peak; worst hour 34 mm (48% of the storm) |
| 15 | 0.30 | South Street | Walpole | 0.25 m of water at peak; worst hour 12 mm (28% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
