# Road-closure prototype: aug2023b_proto_fg_M1_1m_p2c0

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 11.6 |
| Segments with closure probability >= 50% | 11 (5.6 km) |
| Further segments that may close (stream reaches the road crest) | 43 (19.7 km) |
| Culverts overtopped / surcharged | 6 / 0 of 18 |
| Road segments cut off from hospitals | 18 |
| Worst added trip time to a hospital | 5.8 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 21745 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 85 | Marlborough | 0.88 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 37 mm (72% of the storm); water beside the road 1.76 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | Royce Road | Marlborough | 0.65 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 41 mm (76% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | (unnamed) | Marlborough | 0.81 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 14.0 h into the storm; worst hour 37 mm (72% of the storm); water beside the road 1.71 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 1.00 | Valley Street | Marlborough | 1.80 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 37 mm (72% of the storm); water beside the road 1.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Greenwood Street | Marlborough | 0.89 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 38 mm (73% of the storm); water beside the road 1.66 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | (unnamed) | Marlborough | 5.22 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 37 mm (72% of the storm); water beside the road 4.69 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | (unnamed) | Marlborough | 0.86 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 14.0 h into the storm; worst hour 37 mm (72% of the storm); water beside the road 4.87 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.99 | Farm Road | Marlborough | 0.56 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 42 mm (76% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.94 | Shawmut Avenue | Marlborough | 0.46 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 13.0 h into the storm; worst hour 38 mm (73% of the storm); water beside the road 2.49 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.87 | Phelps Street | Marlborough | 0.41 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 14.0 h into the storm; worst hour 41 mm (75% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.70 | Essex Street | Marlborough | 0.35 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 13.0 h into the storm; worst hour 38 mm (73% of the storm); water beside the road 1.86 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.42 | Framingham Road | Marlborough | 0.28 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 14.0 h into the storm; worst hour 38 mm (72% of the storm); water beside the road 1.42 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.14 | Greendale Avenue | Marlborough | 0.19 m of water at peak; worst hour 38 mm (72% of the storm); water beside the road 3.42 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 0.04 | Ames Place | Marlborough | 0.12 m of water at peak; worst hour 37 mm (73% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.04 | Route 85 | Marlborough | 0.12 m of water at peak; worst hour 37 mm (72% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 0.8 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
