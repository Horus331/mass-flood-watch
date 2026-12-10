# Road-closure prototype: aug2023b_proto_fg_M1_1m_bic_gpu

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 3.2 |
| Segments with closure probability >= 50% | 2 (1.9 km) |
| Further segments that may close (stream reaches the road crest) | 38 (18.7 km) |
| Culverts overtopped / surcharged | 9 / 0 of 18 |
| Road segments cut off from hospitals | 33 |
| Worst added trip time to a hospital | 13.0 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 1202 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.96 | Farm Road | Marlborough | 0.48 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 0.5 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 0.07 m below its crest (design freeboard 0.30 m; P 0.94); a culvert within 100 m is overtopped |
| 2 | 0.75 | Route 85 | Marlborough | 0.37 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 10.0 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 1.68 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 0.33 | Route 20 | Marlborough | 0.26 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.33 m below its crest (design freeboard 0.30 m; P 0.43); a culvert within 100 m is overtopped |
| 4 | 0.32 | Phelps Street | Marlborough | 0.25 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 5 | 0.09 | Route 20 | Marlborough | 0.17 m of water at peak; worst hour 43 mm (76% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.08 | Cook Lane | Marlborough | 0.16 m of water at peak; worst hour 40 mm (73% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.07 | Route 20 | Marlborough | 0.15 m of water at peak; worst hour 38 mm (72% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.04 | Omalley Road | Marlborough | 0.13 m of water at peak; worst hour 40 mm (72% of the storm); water beside the road 1.30 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.04 | Royce Road | Marlborough | 0.13 m of water at peak; worst hour 41 mm (74% of the storm); cut off from hospitals |
| 10 | 0.03 | Greenwood Street | Marlborough | 0.11 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.56 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.03 | Ogrady Road | Marlborough | 0.11 m of water at peak; worst hour 39 mm (72% of the storm) |
| 12 | 0.03 | Farm Road | Marlborough | 0.10 m of water at peak; worst hour 40 mm (72% of the storm); water beside the road 2.02 m above its crest (design freeboard 0.30 m; P 1.00); +7 min to the nearest hospital |
| 13 | 0.02 | (unnamed) | Marlborough | 0.10 m of water at peak; worst hour 43 mm (76% of the storm); water beside the road 1.06 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 14 | 0.01 | (unnamed) | Marlborough | 0.07 m of water at peak; worst hour 37 mm (70% of the storm) |
| 15 | 0.01 | Valley Street | Marlborough | 0.07 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
