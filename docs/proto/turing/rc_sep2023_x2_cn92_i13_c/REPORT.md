# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn92_i13_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 376.2 |
| Segments with closure probability >= 50% | 219 (160.2 km) |
| Further segments that may close (stream reaches the road crest) | 426 (271.9 km) |
| Culverts overtopped / surcharged | 465 / 11 of 10736 |
| Road segments cut off from hospitals | 1840 |
| Worst added trip time to a hospital | 41.7 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 324 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 91% of them, vs 22% of random points (any day).
- Segments flagged impassable are 11.21x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 4 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.5%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 1.01 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 1.01 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | (unnamed) | Leominster | 1.33 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 117 | Lancaster | 1.77 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.29); culvert (Trib to Still River): headwater 22.95 m vs road crest 2.74 m, 68.4 m3/s |
| 5 | 1.00 | Depot Street | Fitchburg | 1.23 m of water at peak; over 30 cm for 34.5 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); water beside the road 1.09 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.51); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 2 | Leominster | 0.67 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 5.5 h into the storm; worst hour 79 mm (47% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.66); road sag 3.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 75 mm; catchment 39.6 ha) (P 1.00) |
| 7 | 1.00 | Route 12 | Leominster | 0.89 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20); a culvert within 100 m is overtopped |
| 8 | 1.00 | Litchfield Street | Leominster | 1.44 m of water at peak; over 30 cm for 22.0 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Route 117 | Leominster | 1.04 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 6.0 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 10 | 1.00 | Route 117 | Leominster | 1.04 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 6.0 h into the storm; worst hour 60 mm (41% of the storm); water beside the road 0.09 m below its crest (design freeboard 0.30 m; P 0.92); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30); a culvert within 100 m is overtopped |
| 11 | 1.00 | Meadow Road | Spencer | 1.26 m of water at peak; over 30 cm for 28.5 h; 30 cm reached 8.0 h into the storm; worst hour 40 mm (49% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.38); a culvert within 100 m is overtopped |
| 12 | 1.00 | Route 70 | Lancaster | 1.61 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (38% of the storm); overtopping at 2.6 m/s at a stream crossing (grass-covered fill erodes from ~1.5 m/s); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.54); a culvert within 100 m is overtopped |
| 13 | 1.00 | West Main Street | Ayer | 0.86 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 24.0 h into the storm; worst hour 23 mm (30% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Merriam Avenue | Leominster | 0.80 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.61 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.27 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.68); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 15 | 1.00 | Route 12 | Leominster | 0.65 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
