# Road-closure prototype: sep2023_proto_dm_sep2023_xv2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 261.8 |
| Segments with closure probability >= 50% | 133 (94.6 km) |
| Further segments that may close (stream reaches the road crest) | 264 (177.7 km) |
| Culverts overtopped / surcharged | 305 / 13 of 10736 |
| Road segments cut off from hospitals | 1145 |
| Worst added trip time to a hospital | 25.1 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 498 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 15% of random points (any day).
- Segments flagged impassable are 13.91x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 0.76 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 0.76 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Lancaster | 1.69 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); culvert (Trib to Still River): headwater 19.14 m vs road crest 2.74 m, 61.9 m3/s |
| 4 | 1.00 | (unnamed) | Leominster | 1.33 m of water at peak; over 30 cm for 22.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 5 | 1.00 | Depot Street | Fitchburg | 0.90 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 12 | Leominster | 0.94 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 7 | 1.00 | Litchfield Street | Leominster | 1.39 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 117 | Leominster | 1.00 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 9 | 1.00 | Route 117 | Leominster | 1.00 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.29); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 70 | Lancaster | 1.47 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Merriam Avenue | Leominster | 0.73 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.48); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 12 | 1.00 | Route 140 | Princeton | 0.73 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 7.0 h into the storm; worst hour 42 mm (30% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 13 | 1.00 | Kingman Drive | Leominster | 1.15 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); a culvert within 100 m is overtopped |
| 14 | 1.00 | James Brook Way | Ayer | 1.16 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | (unnamed) | Groton | 0.87 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 16.0 h into the storm; worst hour 71 mm (44% of the storm); water beside the road 0.14 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 71 mm; catchment 6.2 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
