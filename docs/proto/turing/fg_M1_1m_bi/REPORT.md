# Road-closure prototype: aug2023b_proto_fg_M1_1m_bi

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 7.7 |
| Segments with closure probability >= 50% | 7 (6.6 km) |
| Further segments that may close (stream reaches the road crest) | 75 (26.9 km) |
| Culverts overtopped / surcharged | 11 / 0 of 18 |
| Road segments cut off from hospitals | 55 |
| Worst added trip time to a hospital | 10.9 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 9137 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Royce Road | Marlborough | 0.66 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 41 mm (53% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Farm Road | Marlborough | 0.60 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 10.5 h into the storm; worst hour 42 mm (53% of the storm); water beside the road 5.75 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 0.98 | Route 20 | Marlborough | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.0 h into the storm; worst hour 43 mm (55% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 0.91 | Route 20 | Marlborough | 0.43 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.0 h into the storm; worst hour 42 mm (53% of the storm); water beside the road 2.16 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 0.91 | Phelps Street | Marlborough | 0.43 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.0 h into the storm; worst hour 41 mm (52% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 0.73 | Route 85 | Marlborough | 0.36 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 9.5 h into the storm; worst hour 37 mm (50% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 0.56 | Cook Lane | Marlborough | 0.32 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.5 h into the storm; worst hour 40 mm (51% of the storm); water beside the road 0.44 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.33 | (unnamed) | Marlborough | 0.26 m of water at peak; worst hour 37 mm (50% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.28 | Greenwood Street | Marlborough | 0.24 m of water at peak; worst hour 38 mm (50% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.25 | Valley Street | Marlborough | 0.23 m of water at peak; worst hour 37 mm (50% of the storm); water beside the road 1.12 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.05 | Francis Street | Marlborough | 0.14 m of water at peak; worst hour 37 mm (51% of the storm); water beside the road 0.23 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.05 | Framingham Road | Marlborough | 0.14 m of water at peak; worst hour 38 mm (50% of the storm); water beside the road 1.79 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 0.05 | Crystal Brook Way | Marlborough | 0.13 m of water at peak; worst hour 38 mm (51% of the storm); water beside the road 2.20 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.03 | Ogrady Road | Marlborough | 0.11 m of water at peak; worst hour 39 mm (51% of the storm); water beside the road 0.31 m below its crest (design freeboard 0.30 m; P 0.47); cut off from hospitals |
| 15 | 0.03 | Oleary Road | Marlborough | 0.11 m of water at peak; worst hour 39 mm (50% of the storm); cut off from hospitals |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
