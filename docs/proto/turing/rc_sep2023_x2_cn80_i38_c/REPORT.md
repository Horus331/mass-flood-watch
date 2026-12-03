# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 211.1 |
| Segments with closure probability >= 50% | 106 (75.7 km) |
| Further segments that may close (stream reaches the road crest) | 217 (142.3 km) |
| Culverts overtopped / surcharged | 222 / 8 of 10736 |
| Road segments cut off from hospitals | 861 |
| Worst added trip time to a hospital | 19.2 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 345 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 14% of random points (any day).
- Segments flagged impassable are 16.34x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.46 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 10.53 m vs road crest 2.74 m, 44.0 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.06 m of water at peak; over 30 cm for 25.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 12 | Leominster | 0.64 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 6.5 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 117 | Leominster | 0.80 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 5 | 1.00 | Route 117 | Leominster | 0.80 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); runoff beside / along the road at 0.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 6 | 1.00 | Litchfield Street | Leominster | 1.06 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 6.5 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 7 | 1.00 | Route 70 | Lancaster | 0.98 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Meadow Road | Spencer | 0.83 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 17.5 h into the storm; worst hour 40 mm (49% of the storm); runoff beside / along the road at 0.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); a culvert within 100 m is overtopped |
| 9 | 1.00 | (unnamed) | Spencer | 1.05 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 6.0 h into the storm; worst hour 38 mm (49% of the storm) |
| 10 | 1.00 | Adams Street | Leominster | 0.87 m of water at peak; over 30 cm for 27.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.28 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Kingman Drive | Leominster | 0.81 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.37 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.48); a culvert within 100 m is overtopped |
| 12 | 1.00 | James Brook Way | Ayer | 0.78 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 17.0 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |
| 13 | 1.00 | Lovell Street | Shirley | 1.00 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 17.0 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Hospital Road | Shirley | 0.98 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 18.5 h into the storm; worst hour 39 mm (49% of the storm) |
| 15 | 1.00 | (unnamed) | Harvard | 0.83 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 20.5 h into the storm; worst hour 39 mm (48% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
