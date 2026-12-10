# Road-closure prototype: aug2023b_proto_fg_M1_2m_bic_cpu

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 2 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 1.4 |
| Segments with closure probability >= 50% | 1 (0.9 km) |
| Further segments that may close (stream reaches the road crest) | 24 (11.1 km) |
| Culverts overtopped / surcharged | 4 / 0 of 18 |
| Road segments cut off from hospitals | 12 |
| Worst added trip time to a hospital | 6.2 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 2390 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.51 | Route 85 | Marlborough | 0.30 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 11.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 0.72 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.22 | Route 20 | Marlborough | 0.22 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.11 | Phelps Street | Marlborough | 0.18 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 4 | 0.10 | Royce Road | Marlborough | 0.17 m of water at peak; worst hour 41 mm (74% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.04 | Farm Road | Marlborough | 0.13 m of water at peak; worst hour 42 mm (74% of the storm) |
| 6 | 0.03 | Greenwood Street | Marlborough | 0.11 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.61 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.03 | Route 20 | Marlborough | 0.11 m of water at peak; worst hour 43 mm (76% of the storm) |
| 8 | 0.02 | (unnamed) | Marlborough | 0.10 m of water at peak; worst hour 37 mm (70% of the storm) |
| 9 | 0.02 | Valley Street | Marlborough | 0.09 m of water at peak; worst hour 37 mm (70% of the storm) |
| 10 | 0.01 | Cook Lane | Marlborough | 0.08 m of water at peak; worst hour 40 mm (73% of the storm) |
| 11 | 0.00 | Framingham Road | Marlborough | 0.03 m of water at peak; worst hour 38 mm (70% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.00 | Victoria Lane | Marlborough | 0.02 m of water at peak; worst hour 42 mm (75% of the storm) |
| 13 | 0.00 | Route 85 | Marlborough | 0.02 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.00 | Shawmut Avenue | Marlborough | 0.02 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.30 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.00 | Church Street | Marlborough | 0.02 m of water at peak; worst hour 38 mm (70% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
