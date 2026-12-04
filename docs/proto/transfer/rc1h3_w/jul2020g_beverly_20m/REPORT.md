# Road-closure prototype: jul2020g_transfer_jul2020g_beverly_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-07-23T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,742 |
| Expected closures (sum of probabilities) | 15.0 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 11 (0.8 km) |
| Culverts overtopped / surcharged | 11 / 0 of 475 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 56.1 mm |
| Flood model run time | 2187 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.26 | Mansfield Street | Gloucester | 0.24 m of water at peak; worst hour 53 mm (74% of the storm); water beside the road 0.23 m above its crest (design freeboard 0.30 m; P 1.00) |
| 2 | 0.25 | School Street | Manchester-By-The-Sea | 0.23 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.23 | Magnolia Avenue | Gloucester | 0.23 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.16 | Lewis Court | Gloucester | 0.20 m of water at peak; worst hour 54 mm (74% of the storm); water beside the road 0.16 m above its crest (design freeboard 0.30 m; P 1.00) |
| 5 | 0.15 | Gould Court | Gloucester | 0.20 m of water at peak; worst hour 53 mm (75% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 6 | 0.14 | Route 127 | Manchester-By-The-Sea | 0.19 m of water at peak; worst hour 43 mm (75% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.13 | Beach Street | Manchester-By-The-Sea | 0.19 m of water at peak; worst hour 44 mm (73% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.09 | Longham Road | Beverly | 0.17 m of water at peak; worst hour 17 mm (73% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.09 | Route 127 | Manchester-By-The-Sea | 0.17 m of water at peak; worst hour 44 mm (74% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.09 | Mill Street | Manchester-By-The-Sea | 0.16 m of water at peak; worst hour 42 mm (78% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.08 | University Lane | Manchester-By-The-Sea | 0.16 m of water at peak; worst hour 43 mm (72% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.07 | Poplar Park | Gloucester | 0.15 m of water at peak; worst hour 41 mm (75% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.06 | Gaffney Street | Gloucester | 0.14 m of water at peak; worst hour 53 mm (75% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.06 | Route 127 | Manchester-By-The-Sea | 0.14 m of water at peak; worst hour 43 mm (71% of the storm) |
| 15 | 0.06 | Raymond Street | Manchester-By-The-Sea | 0.14 m of water at peak; worst hour 40 mm (66% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
