# Road-closure prototype: aug2023b_proto_fg_M1_5m_bi

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 5 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 0.5 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 2 (0.6 km) |
| Culverts overtopped / surcharged | 1 / 0 of 18 |
| Road segments cut off from hospitals | 5 |
| Worst added trip time to a hospital | 5.4 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 108 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.08 | Route 85 | Marlborough | 0.16 m of water at peak; worst hour 37 mm (81% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.03 | Route 20 | Marlborough | 0.12 m of water at peak; worst hour 42 mm (84% of the storm) |
| 3 | 0.01 | Phelps Street | Marlborough | 0.08 m of water at peak; worst hour 41 mm (83% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.36) |
| 4 | 0.01 | Royce Road | Marlborough | 0.06 m of water at peak; worst hour 41 mm (83% of the storm) |
| 5 | 0.01 | Route 20 | Marlborough | 0.06 m of water at peak; worst hour 43 mm (85% of the storm) |
| 6 | 0.01 | Helen Drive | Marlborough | 0.05 m of water at peak; worst hour 43 mm (84% of the storm) |
| 7 | 0.00 | Farm Road | Marlborough | 0.03 m of water at peak; worst hour 42 mm (83% of the storm) |
| 8 | 0.00 | Route 20 | Marlborough | 0.03 m of water at peak; worst hour 38 mm (82% of the storm) |
| 9 | 0.00 | Greenwood Street | Marlborough | 0.03 m of water at peak; worst hour 38 mm (81% of the storm) |
| 10 | 0.00 | Cook Lane | Marlborough | 0.01 m of water at peak; worst hour 40 mm (82% of the storm) |
| 11 | 0.00 | (unnamed) | Marlborough | 0.01 m of water at peak; worst hour 42 mm (85% of the storm) |
| 12 | 0.00 | Valley Street | Marlborough | 0.01 m of water at peak; worst hour 37 mm (81% of the storm) |
| 13 | 0.00 | (unnamed) | Marlborough | 0.01 m of water at peak; worst hour 37 mm (81% of the storm) |
| 14 | 0.00 | Boivin Drive | Marlborough | 0.01 m of water at peak; worst hour 39 mm (82% of the storm) |
| 15 | 0.00 | Ogrady Road | Marlborough | 0.01 m of water at peak; worst hour 39 mm (82% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
