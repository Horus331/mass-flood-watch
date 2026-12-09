# Road-closure prototype: aug2023b_proto_fg_M1_1m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 1.9 |
| Segments with closure probability >= 50% | 1 (0.9 km) |
| Further segments that may close (stream reaches the road crest) | 33 (16.0 km) |
| Culverts overtopped / surcharged | 5 / 0 of 18 |
| Road segments cut off from hospitals | 26 |
| Worst added trip time to a hospital | 10.9 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 9287 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.75 | Route 85 | Marlborough | 0.37 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 10.0 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 0.85 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.33 | Route 20 | Marlborough | 0.26 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.32 m below its crest (design freeboard 0.30 m; P 0.44); a culvert within 100 m is overtopped |
| 3 | 0.13 | Royce Road | Marlborough | 0.19 m of water at peak; worst hour 41 mm (74% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.13 | Phelps Street | Marlborough | 0.19 m of water at peak; worst hour 41 mm (73% of the storm); water beside the road 0.36 m below its crest (design freeboard 0.30 m; P 0.34); a culvert within 100 m is overtopped |
| 5 | 0.09 | Route 20 | Marlborough | 0.17 m of water at peak; worst hour 43 mm (76% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.06 | Farm Road | Marlborough | 0.14 m of water at peak; worst hour 42 mm (74% of the storm); water beside the road 0.07 m below its crest (design freeboard 0.30 m; P 0.93) |
| 7 | 0.04 | Greenwood Street | Marlborough | 0.12 m of water at peak; worst hour 38 mm (71% of the storm) |
| 8 | 0.02 | Cook Lane | Marlborough | 0.10 m of water at peak; worst hour 40 mm (73% of the storm) |
| 9 | 0.02 | (unnamed) | Marlborough | 0.09 m of water at peak; worst hour 37 mm (70% of the storm) |
| 10 | 0.02 | Valley Street | Marlborough | 0.09 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99) |
| 11 | 0.01 | Francis Street | Marlborough | 0.07 m of water at peak; worst hour 37 mm (71% of the storm); water beside the road 0.14 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.01 | Route 85 | Marlborough | 0.05 m of water at peak; worst hour 37 mm (70% of the storm); water beside the road 0.44 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.01 | Victoria Lane | Marlborough | 0.04 m of water at peak; worst hour 42 mm (75% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.00 | Framingham Road | Marlborough | 0.04 m of water at peak; worst hour 38 mm (70% of the storm); water beside the road 0.70 m above its crest (design freeboard 0.30 m; P 1.00); +5 min to the nearest hospital |
| 15 | 0.00 | Curtis Avenue | Marlborough | 0.04 m of water at peak; worst hour 38 mm (71% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
