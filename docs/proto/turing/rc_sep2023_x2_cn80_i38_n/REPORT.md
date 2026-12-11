# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i38_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 174.6 |
| Segments with closure probability >= 50% | 82 (60.9 km) |
| Further segments that may close (stream reaches the road crest) | 146 (96.0 km) |
| Culverts overtopped / surcharged | 172 / 7 of 10736 |
| Road segments cut off from hospitals | 685 |
| Worst added trip time to a hospital | 18.4 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 434 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 64% of them, vs 13% of random points (any day).
- Segments flagged impassable are 21.15x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.46 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 10.53 m vs road crest 2.74 m, 44.0 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.13 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 12 | Leominster | 0.76 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 117 | Leominster | 0.83 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 5 | 1.00 | Route 117 | Leominster | 0.83 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 6 | 1.00 | Litchfield Street | Leominster | 1.12 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 6.5 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 7 | 1.00 | Route 70 | Lancaster | 0.96 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 9.5 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Litchfield Street | Leominster | 0.74 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 6.0 h into the storm; worst hour 73 mm (44% of the storm) |
| 9 | 1.00 | Kingman Drive | Leominster | 0.97 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.70); a culvert within 100 m is overtopped |
| 10 | 1.00 | Lovell Street | Shirley | 0.87 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 15.5 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Adams Street | Leominster | 0.99 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.23 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 1.00 | Hospital Road | Shirley | 0.85 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 18.5 h into the storm; worst hour 39 mm (49% of the storm) |
| 13 | 1.00 | (unnamed) | Harvard | 0.70 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 39 mm (48% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Ash Street | Clinton | 1.39 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 25.5 h into the storm; worst hour 7 mm (30% of the storm); water beside the road 1.18 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 1.00 | Commercial Road | Leominster | 1.02 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.5 h into the storm; worst hour 76 mm (44% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
