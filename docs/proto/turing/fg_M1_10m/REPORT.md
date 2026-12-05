# Road-closure prototype: aug2023b_proto_fg_M1_10m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 10 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 0.5 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 0 / 0 of 18 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 4.4 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 19 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.04 | Route 85 | Marlborough | 0.13 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.41 m below its crest (design freeboard 0.30 m; P 0.23) |
| 2 | 0.04 | Route 20 | Marlborough | 0.13 m of water at peak; worst hour 42 mm (75% of the storm) |
| 3 | 0.04 | Phelps Street | Marlborough | 0.12 m of water at peak; worst hour 41 mm (73% of the storm) |
| 4 | 0.04 | Royce Road | Marlborough | 0.12 m of water at peak; worst hour 41 mm (74% of the storm) |
| 5 | 0.02 | Route 20 | Marlborough | 0.10 m of water at peak; worst hour 43 mm (76% of the storm) |
| 6 | 0.02 | Farm Road | Marlborough | 0.09 m of water at peak; worst hour 42 mm (74% of the storm) |
| 7 | 0.01 | (unnamed) | Marlborough | 0.06 m of water at peak; worst hour 37 mm (70% of the storm) |
| 8 | 0.01 | Valley Street | Marlborough | 0.04 m of water at peak; worst hour 37 mm (70% of the storm) |
| 9 | 0.00 | Route 20 | Marlborough | 0.03 m of water at peak; worst hour 38 mm (72% of the storm) |
| 10 | 0.00 | Cook Lane | Marlborough | 0.03 m of water at peak; worst hour 40 mm (73% of the storm) |
| 11 | 0.00 | Harvard Street | Marlborough | 0.02 m of water at peak; worst hour 38 mm (70% of the storm) |
| 12 | 0.00 | Route 85 | Marlborough | 0.02 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.29) |
| 13 | 0.00 | Oleary Road | Marlborough | 0.01 m of water at peak; worst hour 39 mm (71% of the storm) |
| 14 | 0.00 | Route 85 | Marlborough | 0.01 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.64) |
| 15 | 0.00 | Ogrady Road | Marlborough | 0.01 m of water at peak; worst hour 39 mm (72% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
