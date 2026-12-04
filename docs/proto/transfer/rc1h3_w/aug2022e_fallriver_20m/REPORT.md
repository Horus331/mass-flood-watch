# Road-closure prototype: aug2022e_transfer_aug2022e_fallriver_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2022-08-09T15:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 11,989 |
| Expected closures (sum of probabilities) | 21.1 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 19 (3.0 km) |
| Culverts overtopped / surcharged | 6 / 0 of 504 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 44.0 mm |
| Flood model run time | 1067 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.30 | Reed Road | Westport | 0.25 m of water at peak; worst hour 11 mm (100% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.28 | Purchase Street | New Bedford | 0.24 m of water at peak; worst hour 32 mm (91% of the storm); water beside the road 0.51 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); road sag 0.5 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 30 mm; catchment 4.3 ha) (P 0.98) |
| 3 | 0.21 | Purchase Street | New Bedford | 0.22 m of water at peak; worst hour 38 mm (92% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 0.21 | Deane Street | New Bedford | 0.22 m of water at peak; worst hour 38 mm (92% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00) |
| 5 | 0.18 | Logan Street | New Bedford | 0.21 m of water at peak; worst hour 27 mm (89% of the storm) |
| 6 | 0.18 | Logan Street | New Bedford | 0.21 m of water at peak; worst hour 26 mm (89% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30); road sag 1.8 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 26 mm; catchment 25.2 ha) (P 0.78) |
| 7 | 0.18 | Logan Street | New Bedford | 0.21 m of water at peak; worst hour 26 mm (89% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30); road sag 1.8 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 26 mm; catchment 25.2 ha) (P 0.78) |
| 8 | 0.12 | Union Avenue | Westport | 0.18 m of water at peak; worst hour 15 mm (100% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.09 | Route 6 | Dartmouth | 0.17 m of water at peak; worst hour 18 mm (98% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.09 | Purchase Street | New Bedford | 0.17 m of water at peak; worst hour 35 mm (92% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.09 | Phillips Avenue | New Bedford | 0.17 m of water at peak; worst hour 33 mm (91% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.08 | Wamsutta Street | New Bedford | 0.16 m of water at peak; worst hour 23 mm (87% of the storm); water beside the road 0.16 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.15) |
| 13 | 0.08 | Brook Street | New Bedford | 0.16 m of water at peak; worst hour 40 mm (93% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98) |
| 14 | 0.07 | Route 177 | Westport | 0.15 m of water at peak; worst hour 11 mm (100% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.07 | Nash Road | New Bedford | 0.15 m of water at peak; worst hour 44 mm (92% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
