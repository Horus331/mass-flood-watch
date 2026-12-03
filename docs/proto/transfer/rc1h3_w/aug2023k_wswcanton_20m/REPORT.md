# Road-closure prototype: aug2023k_transfer_aug2023k_wswcanton_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-18T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 24,180 |
| Expected closures (sum of probabilities) | 43.8 |
| Segments with closure probability >= 50% | 4 (1.4 km) |
| Further segments that may close (stream reaches the road crest) | 12 (3.6 km) |
| Culverts overtopped / surcharged | 13 / 0 of 710 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 36.1 mm |
| Flood model run time | 1118 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 1A | Westwood | 0.70 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 22 mm (67% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Ramp | Braintree | 1.00 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 31 mm (68% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Ramp | Braintree | 1.00 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 31 mm (68% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Ramp | Braintree | 1.00 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 31 mm (68% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.29 | Condlin Drive | Randolph | 0.24 m of water at peak; worst hour 33 mm (84% of the storm); water beside the road 0.15 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 33 mm; catchment 17.2 ha) (P 0.34) |
| 6 | 0.15 | Blue Hills Parkway | Milton | 0.20 m of water at peak; worst hour 28 mm (78% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.15 | Blue Hills Parkway | Milton | 0.20 m of water at peak; worst hour 28 mm (77% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.15 | Route 203 | Boston | 0.20 m of water at peak; worst hour 34 mm (76% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 34 mm; catchment 13.2 ha) (P 0.15) |
| 9 | 0.14 | Mill Street | Stoughton | 0.19 m of water at peak; worst hour 33 mm (92% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.14 | Mill Street | Stoughton | 0.19 m of water at peak; worst hour 33 mm (92% of the storm) |
| 11 | 0.13 | Revolution Way | Canton | 0.19 m of water at peak; worst hour 26 mm (81% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 8.4 ha) (P 0.13) |
| 12 | 0.11 | Bolivar Street | Canton | 0.18 m of water at peak; worst hour 29 mm (82% of the storm) |
| 13 | 0.10 | Otis Street | Milton | 0.17 m of water at peak; worst hour 31 mm (78% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.09 | Pond Street | Braintree | 0.17 m of water at peak; worst hour 32 mm (72% of the storm) |
| 15 | 0.09 | West Street | Braintree | 0.16 m of water at peak; worst hour 28 mm (67% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
