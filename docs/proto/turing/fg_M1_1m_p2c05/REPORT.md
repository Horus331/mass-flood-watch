# Road-closure prototype: aug2023b_proto_fg_M1_1m_p2c05

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 12.6 |
| Segments with closure probability >= 50% | 13 (7.8 km) |
| Further segments that may close (stream reaches the road crest) | 36 (15.7 km) |
| Culverts overtopped / surcharged | 10 / 0 of 18 |
| Road segments cut off from hospitals | 32 |
| Worst added trip time to a hospital | 10.5 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 16847 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Farm Road | Marlborough | 0.66 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 43 mm (75% of the storm); water beside the road 1.51 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | Phelps Street | Marlborough | 4.10 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 15.0 h into the storm; worst hour 41 mm (73% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Farm Road | Marlborough | 3.61 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 15.0 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 1.26 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Royce Road | Marlborough | 9.34 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 41 mm (74% of the storm); water beside the road 11.75 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 41 mm; catchment 6.0 ha) (P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Country Lane | Marlborough | 0.86 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 1.43 m above its crest (design freeboard 0.30 m; P 1.00) |
| 6 | 1.00 | (unnamed) | Marlborough | 0.60 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 43 mm (76% of the storm); water beside the road 7.93 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.95 | Helen Drive | Marlborough | 0.46 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 42 mm (75% of the storm); water beside the road 1.29 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 0.94 | (unnamed) | Marlborough | 0.46 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 37 mm (70% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.93 | Farmington Circle | Marlborough | 0.45 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 41 mm (74% of the storm); water beside the road 1.25 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.87 | Valley Street | Marlborough | 0.41 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 37 mm (70% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.84 | Ruth Drive | Marlborough | 0.40 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 42 mm (75% of the storm); water beside the road 0.79 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.63 | Greenwood Street | Marlborough | 0.33 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 38 mm (71% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 0.61 | Route 85 | Marlborough | 0.33 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 10.0 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 0.17 | Clarke Drive | Marlborough | 0.20 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 2.01 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.15 | Route 20 | Marlborough | 0.20 m of water at peak; worst hour 42 mm (75% of the storm); water beside the road 0.16 m below its crest (design freeboard 0.30 m; P 0.83); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
