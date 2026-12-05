# Road-closure prototype: aug2023b_proto_fg_M1_5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 5 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 0.9 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 6 (3.7 km) |
| Culverts overtopped / surcharged | 4 / 0 of 18 |
| Road segments cut off from hospitals | 12 |
| Worst added trip time to a hospital | 5.4 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 20 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.14 | Route 85 | Marlborough | 0.19 m of water at peak; worst hour 37 mm (70% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.12 | Royce Road | Marlborough | 0.18 m of water at peak; worst hour 41 mm (74% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.11 | Route 20 | Marlborough | 0.17 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.09 | Phelps Street | Marlborough | 0.17 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.45 m below its crest (design freeboard 0.30 m; P 0.15); a culvert within 100 m is overtopped |
| 5 | 0.07 | Route 20 | Marlborough | 0.15 m of water at peak; worst hour 43 mm (76% of the storm) |
| 6 | 0.04 | Farm Road | Marlborough | 0.12 m of water at peak; worst hour 42 mm (74% of the storm) |
| 7 | 0.01 | Greenwood Street | Marlborough | 0.08 m of water at peak; worst hour 38 mm (71% of the storm) |
| 8 | 0.01 | (unnamed) | Marlborough | 0.07 m of water at peak; worst hour 37 mm (70% of the storm) |
| 9 | 0.01 | (unnamed) | Marlborough | 0.07 m of water at peak; worst hour 37 mm (70% of the storm); cut off from hospitals |
| 10 | 0.01 | Valley Street | Marlborough | 0.06 m of water at peak; worst hour 37 mm (70% of the storm) |
| 11 | 0.01 | Helen Drive | Marlborough | 0.05 m of water at peak; worst hour 43 mm (76% of the storm) |
| 12 | 0.01 | Cook Lane | Marlborough | 0.05 m of water at peak; worst hour 40 mm (73% of the storm) |
| 13 | 0.00 | Route 85 | Marlborough | 0.04 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.00 | Framingham Road | Marlborough | 0.04 m of water at peak; worst hour 38 mm (70% of the storm) |
| 15 | 0.00 | Route 20 | Marlborough | 0.02 m of water at peak; worst hour 38 mm (72% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
