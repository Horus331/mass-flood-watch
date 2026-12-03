# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn96_i13_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 572.5 |
| Segments with closure probability >= 50% | 399 (288.4 km) |
| Further segments that may close (stream reaches the road crest) | 659 (434.1 km) |
| Culverts overtopped / surcharged | 653 / 16 of 10736 |
| Road segments cut off from hospitals | 3338 |
| Worst added trip time to a hospital | 46.1 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 493 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 100% of them, vs 28% of random points (any day).
- Segments flagged impassable are 7.9x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 6 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.06 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 19.5 h into the storm; worst hour 4 mm (25% of the storm); water beside the road 0.79 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 4 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Route 2 | Harvard | 1.16 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 29 mm (30% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 2 | Harvard | 1.16 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 33 mm (32% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | (unnamed) | Leominster | 1.64 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (38% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 117 | Lancaster | 1.85 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (42% of the storm); water beside the road 0.31 m below its crest (design freeboard 0.30 m; P 0.47); culvert (Trib to Still River): headwater 26.76 m vs road crest 2.74 m, 74.2 m3/s |
| 6 | 1.00 | Route 12 | West Boylston | 0.68 m of water at peak; over 30 cm for 23.5 h; 30 cm reached 13.0 h into the storm; worst hour 11 mm (35% of the storm); water beside the road 0.70 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3) |
| 7 | 1.00 | Depot Street | Fitchburg | 1.45 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (22% of the storm); water beside the road 1.48 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 2 | Leominster | 0.77 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 79 mm (40% of the storm); water beside the road 0.69 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 75 mm; catchment 39.6 ha) (P 1.00) |
| 9 | 1.00 | Route 2 | Leominster | 0.63 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 6.0 h into the storm; worst hour 74 mm (41% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 74 mm; catchment 39.6 ha) (P 1.00) |
| 10 | 1.00 | Route 12 | Leominster | 1.08 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (37% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); a culvert within 100 m is overtopped |
| 11 | 1.00 | John Fitch Highway | Fitchburg | 0.72 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 7.0 h into the storm; worst hour 26 mm (25% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.14) |
| 12 | 1.00 | Route 117 | Leominster | 1.13 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (32% of the storm); cut off from hospitals |
| 13 | 1.00 | Route 117 | Leominster | 1.13 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (33% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.43); a culvert within 100 m is overtopped |
| 14 | 1.00 | Litchfield Street | Leominster | 1.61 m of water at peak; over 30 cm for 18.5 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (34% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 70 | Lancaster | 1.84 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (31% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
