# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i13_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 221.0 |
| Segments with closure probability >= 50% | 103 (78.9 km) |
| Further segments that may close (stream reaches the road crest) | 218 (143.3 km) |
| Culverts overtopped / surcharged | 243 / 9 of 10736 |
| Road segments cut off from hospitals | 910 |
| Worst added trip time to a hospital | 23.0 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 334 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 16% of random points (any day).
- Segments flagged impassable are 16.7x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.43 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 10.05 m vs road crest 2.74 m, 42.8 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.10 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Litchfield Street | Leominster | 1.01 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 117 | Leominster | 0.76 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 5 | 1.00 | Route 117 | Leominster | 0.76 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | (unnamed) | Southbridge | 0.75 m of water at peak; over 30 cm for 33.5 h; 30 cm reached 3.0 h into the storm; worst hour 10 mm (42% of the storm); a culvert within 100 m is overtopped |
| 7 | 1.00 | Route 70 | Lancaster | 0.87 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.0 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Merriam Avenue | Leominster | 0.64 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.50); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 9 | 1.00 | (unnamed) | Southbridge | 0.82 m of water at peak; over 30 cm for 33.0 h; 30 cm reached 3.5 h into the storm; worst hour 10 mm (43% of the storm); culvert (Unnamed tributary): headwater 4.47 m vs road crest 0.49 m, 0.3 m3/s |
| 10 | 1.00 | (unnamed) | Spencer | 0.68 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 5.5 h into the storm; worst hour 38 mm (49% of the storm) |
| 11 | 1.00 | Kingman Drive | Leominster | 0.89 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.51); a culvert within 100 m is overtopped |
| 12 | 1.00 | Adams Street | Leominster | 0.92 m of water at peak; over 30 cm for 21.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 1.00 | Lovell Street | Shirley | 0.90 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 15.5 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | (unnamed) | Oxford | 1.05 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 16.0 h into the storm; worst hour 4 mm (30% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 4 mm; catchment 475.3 ha) (P 1.00); a culvert within 100 m is overtopped |
| 15 | 1.00 | James Brook Way | Ayer | 0.68 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
