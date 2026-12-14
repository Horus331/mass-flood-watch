# Road-closure prototype: aug2023b_proto_fg_M1_1m_curb

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 4.0 |
| Segments with closure probability >= 50% | 3 (2.8 km) |
| Further segments that may close (stream reaches the road crest) | 36 (18.3 km) |
| Culverts overtopped / surcharged | 9 / 0 of 18 |
| Road segments cut off from hospitals | 28 |
| Worst added trip time to a hospital | 13.0 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 1110 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.93 | Farm Road | Marlborough | 0.45 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 0.5 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.67 | Route 85 | Marlborough | 0.34 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 1.72 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 0.56 | Phelps Street | Marlborough | 0.31 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 10.0 h into the storm; worst hour 41 mm (73% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 4 | 0.49 | Route 20 | Marlborough | 0.30 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 5 | 0.41 | Route 20 | Marlborough | 0.28 m of water at peak; worst hour 43 mm (76% of the storm); water beside the road 0.45 m below its crest (design freeboard 0.30 m; P 0.16); a culvert within 100 m is overtopped |
| 6 | 0.25 | Royce Road | Marlborough | 0.23 m of water at peak; worst hour 41 mm (74% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.10 | Route 85 | Marlborough | 0.17 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 0.8 ha) (P 0.21) |
| 8 | 0.06 | Cook Lane | Marlborough | 0.15 m of water at peak; worst hour 40 mm (73% of the storm) |
| 9 | 0.04 | Omalley Road | Marlborough | 0.13 m of water at peak; worst hour 40 mm (72% of the storm); water beside the road 1.30 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.04 | Route 20 | Marlborough | 0.13 m of water at peak; worst hour 38 mm (72% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.04 | Greenwood Street | Marlborough | 0.12 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.65 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 0.03 | Ogrady Road | Marlborough | 0.11 m of water at peak; worst hour 39 mm (72% of the storm); +5 min to the nearest hospital |
| 13 | 0.03 | Farm Road | Marlborough | 0.10 m of water at peak; worst hour 40 mm (72% of the storm); water beside the road 2.02 m above its crest (design freeboard 0.30 m; P 1.00); +6 min to the nearest hospital |
| 14 | 0.02 | (unnamed) | Marlborough | 0.10 m of water at peak; worst hour 43 mm (76% of the storm); water beside the road 1.06 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 15 | 0.01 | Valley Street | Marlborough | 0.07 m of water at peak; worst hour 37 mm (70% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
