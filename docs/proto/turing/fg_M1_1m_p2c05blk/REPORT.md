# Road-closure prototype: aug2023b_proto_fg_M1_1m_p2c05blk

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 2.3 |
| Segments with closure probability >= 50% | 2 (1.7 km) |
| Further segments that may close (stream reaches the road crest) | 47 (22.3 km) |
| Culverts overtopped / surcharged | 7 / 0 of 18 |
| Road segments cut off from hospitals | 32 |
| Worst added trip time to a hospital | 10.2 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 64445 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.61 | Route 85 | Marlborough | 0.33 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 0.86 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.55 | Greenwood Street | Marlborough | 0.31 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 38 mm (71% of the storm); water beside the road 0.90 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 0.17 | Phelps Street | Marlborough | 0.21 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 0.17 | Route 20 | Marlborough | 0.20 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.07 m below its crest (design freeboard 0.30 m; P 0.94); a culvert within 100 m is overtopped |
| 5 | 0.14 | (unnamed) | Marlborough | 0.19 m of water at peak; worst hour 37 mm (70% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.09 | Route 20 | Marlborough | 0.17 m of water at peak; worst hour 43 mm (76% of the storm); water beside the road 0.43 m below its crest (design freeboard 0.30 m; P 0.19); a culvert within 100 m is overtopped |
| 7 | 0.07 | Route 85 | Marlborough | 0.16 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 0.8 ha) (P 1.00) |
| 8 | 0.07 | Farm Road | Marlborough | 0.15 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 2.0 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 1.73 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 0.05 | Valley Street | Marlborough | 0.14 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.02 | Ames Place | Marlborough | 0.10 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.44 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.02 | Cook Lane | Marlborough | 0.09 m of water at peak; worst hour 40 mm (73% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.01 | Crystal Brook Way | Marlborough | 0.06 m of water at peak; worst hour 38 mm (72% of the storm); water beside the road 0.73 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.01 | Sawin Street | Marlborough | 0.06 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.01 | Framingham Road | Marlborough | 0.06 m of water at peak; worst hour 38 mm (70% of the storm); water beside the road 0.76 m above its crest (design freeboard 0.30 m; P 1.00); +5 min to the nearest hospital |
| 15 | 0.01 | Victoria Lane | Marlborough | 0.06 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
