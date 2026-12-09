# Road-closure prototype: aug2023b_proto_fg_M1_1m_p2c10

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 1.4 |
| Segments with closure probability >= 50% | 1 (0.9 km) |
| Further segments that may close (stream reaches the road crest) | 6 (3.8 km) |
| Culverts overtopped / surcharged | 5 / 0 of 18 |
| Road segments cut off from hospitals | 15 |
| Worst added trip time to a hospital | 5.4 min |
| Heaviest hour of rain | 11.8 mm |
| Flood model run time | 13739 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 50% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.59 | Route 85 | Marlborough | 0.32 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 11 mm (68% of the storm); water beside the road 0.79 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 0.20 | Route 20 | Marlborough | 0.21 m of water at peak; worst hour 10 mm (67% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.14 | Royce Road | Marlborough | 0.19 m of water at peak; worst hour 10 mm (66% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.10 | Farm Road | Marlborough | 0.17 m of water at peak; worst hour 10 mm (67% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.08 | Phelps Street | Marlborough | 0.16 m of water at peak; worst hour 10 mm (66% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 0.02 | Route 20 | Marlborough | 0.09 m of water at peak; worst hour 9 mm (66% of the storm) |
| 7 | 0.00 | Route 20 | Marlborough | 0.01 m of water at peak; worst hour 10 mm (69% of the storm) |
| 8 | 0.00 | Boivin Drive | Marlborough | 0.01 m of water at peak; worst hour 11 mm (67% of the storm); water beside the road 3.22 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.00 | Omalley Road | Marlborough | 0.01 m of water at peak; worst hour 10 mm (67% of the storm); water beside the road 1.08 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.00 | Greenwood Street | Marlborough | 0.00 m of water at peak; worst hour 11 mm (68% of the storm) |
| 11 | 0.00 | Route 85 | Marlborough | 0.00 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 12 mm (69% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.00 | (unnamed) | Marlborough | 0.00 m of water at peak; worst hour 11 mm (69% of the storm) |
| 13 | 0.00 | Valley Street | Marlborough | 0.00 m of water at peak; worst hour 11 mm (69% of the storm) |
| 14 | 0.00 | (unnamed) | Marlborough | 0.00 m of water at peak; worst hour 9 mm (66% of the storm) |
| 15 | 0.00 | Oleary Road | Marlborough | 0.00 m of water at peak; worst hour 11 mm (67% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
