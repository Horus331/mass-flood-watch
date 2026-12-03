# Road-closure prototype: jun2020g_transfer_jun2020g_norwood_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-06-28T13:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 16,053 |
| Expected closures (sum of probabilities) | 45.8 |
| Segments with closure probability >= 50% | 3 (0.6 km) |
| Further segments that may close (stream reaches the road crest) | 33 (5.0 km) |
| Culverts overtopped / surcharged | 51 / 0 of 824 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 47.7 mm |
| Flood model run time | 1404 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 1A | Norwood | 0.61 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 46 mm (59% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 2 | 0.98 | Nahatan Street | Norwood | 0.51 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 8.5 h into the storm; worst hour 45 mm (60% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.31 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 45 mm; catchment 11.2 ha) (P 1.00) |
| 3 | 0.86 | Allen Road | Norwood | 0.41 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.5 h into the storm; worst hour 41 mm (62% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 0.46 | Ellsworth Street | Brockton | 0.29 m of water at peak; worst hour 26 mm (69% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.46 | Ellsworth Street | Brockton | 0.29 m of water at peak; worst hour 26 mm (69% of the storm) |
| 6 | 0.46 | Ellsworth Street | Brockton | 0.29 m of water at peak; worst hour 26 mm (69% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.46 | Carleton Street | Brockton | 0.29 m of water at peak; worst hour 26 mm (69% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.46 | Carleton Street | Brockton | 0.29 m of water at peak; worst hour 26 mm (69% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.42 | Route 1 | Norwood | 0.28 m of water at peak; worst hour 46 mm (59% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.42 | Jacobsen Drive | Norwood | 0.28 m of water at peak; worst hour 38 mm (61% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 38 mm; catchment 7.5 ha) (P 0.54) |
| 11 | 0.34 | Arnold Road | Norwood | 0.26 m of water at peak; worst hour 40 mm (62% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 40 mm; catchment 41.1 ha) (P 0.35) |
| 12 | 0.34 | Pleasant Street | Norwood | 0.26 m of water at peak; worst hour 40 mm (62% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.34 | Saint James Avenue | Norwood | 0.26 m of water at peak; worst hour 37 mm (61% of the storm); water beside the road 0.21 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.32 | Route 123 | Brockton | 0.25 m of water at peak; worst hour 28 mm (63% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.32 | Route 123 | Brockton | 0.25 m of water at peak; worst hour 28 mm (63% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
