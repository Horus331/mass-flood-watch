# Road-closure prototype: jun2020e_transfer_jun2020e_holbrook_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-06-21T13:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 18,227 |
| Expected closures (sum of probabilities) | 32.3 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 10 (1.9 km) |
| Culverts overtopped / surcharged | 14 / 0 of 979 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 43.1 mm |
| Flood model run time | 1004 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.40 | Condlin Drive | Randolph | 0.27 m of water at peak; worst hour 24 mm (78% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 17.2 ha) (P 0.44) |
| 2 | 0.26 | Lori Lane | Randolph | 0.24 m of water at peak; worst hour 38 mm (79% of the storm); water beside the road 0.04 m below its crest (design freeboard 0.30 m; P 0.96); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 38 mm; catchment 8.8 ha) (P 0.50) |
| 3 | 0.23 | South Shore Road | Holbrook | 0.23 m of water at peak; worst hour 39 mm (73% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.20 | Ramp | Braintree | 0.22 m of water at peak; worst hour 6 mm (78% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.20 | Ramp | Braintree | 0.22 m of water at peak; worst hour 6 mm (80% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.20 | Ramp | Braintree | 0.22 m of water at peak; worst hour 6 mm (78% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.17 | Middle Street | Braintree | 0.20 m of water at peak; worst hour 11 mm (87% of the storm) |
| 8 | 0.17 | Middle Street | Braintree | 0.20 m of water at peak; worst hour 10 mm (87% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.15 | Kingsley Street | Holbrook | 0.20 m of water at peak; worst hour 30 mm (70% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 30 mm; catchment 5.6 ha) (P 0.15) |
| 10 | 0.14 | Cain Avenue | Braintree | 0.19 m of water at peak; worst hour 27 mm (78% of the storm); water beside the road 0.06 m below its crest (design freeboard 0.30 m; P 0.95); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.14); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 25 mm; catchment 43.9 ha) (P 0.52) |
| 11 | 0.13 | Cain Avenue | Braintree | 0.19 m of water at peak; worst hour 25 mm (78% of the storm); water beside the road 0.03 m below its crest (design freeboard 0.30 m; P 0.96); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 43.9 ha) (P 0.91) |
| 12 | 0.11 | Lancaster Road | Randolph | 0.18 m of water at peak; worst hour 34 mm (77% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.11 | Adams Street | Braintree | 0.18 m of water at peak; worst hour 11 mm (89% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.11 | Adams Street | Braintree | 0.18 m of water at peak; worst hour 11 mm (90% of the storm) |
| 15 | 0.10 | Lancaster Road | Randolph | 0.17 m of water at peak; worst hour 34 mm (77% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
