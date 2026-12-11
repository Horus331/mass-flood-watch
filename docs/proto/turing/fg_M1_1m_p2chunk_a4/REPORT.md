# Road-closure prototype: aug2023b_proto_fg_M1_1m_p2chunk_a4

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 2.9 |
| Segments with closure probability >= 50% | 1 (0.9 km) |
| Further segments that may close (stream reaches the road crest) | 29 (14.9 km) |
| Culverts overtopped / surcharged | 6 / 0 of 18 |
| Road segments cut off from hospitals | 27 |
| Worst added trip time to a hospital | 10.6 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 16255 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.60 | Route 85 | Marlborough | 0.33 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 0.80 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.47 | Route 20 | Marlborough | 0.29 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.46 | Royce Road | Marlborough | 0.29 m of water at peak; worst hour 41 mm (74% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.30 | Farm Road | Marlborough | 0.25 m of water at peak; worst hour 42 mm (74% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.29 | Route 20 | Marlborough | 0.25 m of water at peak; worst hour 43 mm (76% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.29 | Phelps Street | Marlborough | 0.24 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 0.08 | Route 85 | Marlborough | 0.16 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.44 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 0.8 ha) (P 0.17) |
| 8 | 0.03 | Greenwood Street | Marlborough | 0.11 m of water at peak; worst hour 38 mm (71% of the storm) |
| 9 | 0.01 | Valley Street | Marlborough | 0.08 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99) |
| 10 | 0.01 | (unnamed) | Marlborough | 0.08 m of water at peak; worst hour 37 mm (70% of the storm) |
| 11 | 0.01 | Francis Street | Marlborough | 0.07 m of water at peak; worst hour 37 mm (71% of the storm); water beside the road 0.13 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.01 | Route 85 | Marlborough | 0.06 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.37 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 0.8 ha) (P 0.17) |
| 13 | 0.01 | Cook Lane | Marlborough | 0.06 m of water at peak; worst hour 40 mm (73% of the storm) |
| 14 | 0.00 | Curtis Avenue | Marlborough | 0.03 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.00 | Church Street | Marlborough | 0.03 m of water at peak; worst hour 38 mm (70% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
