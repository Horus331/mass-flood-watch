# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn100_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 341.0 |
| Segments with closure probability >= 50% | 191 (132.2 km) |
| Further segments that may close (stream reaches the road crest) | 431 (275.6 km) |
| Culverts overtopped / surcharged | 378 / 13 of 10736 |
| Road segments cut off from hospitals | 1578 |
| Worst added trip time to a hospital | 32.6 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 451 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 91% of them, vs 21% of random points (any day).
- Segments flagged impassable are 12.67x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 0.91 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 0.91 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Lancaster | 1.77 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.29); culvert (Trib to Still River): headwater 23.39 m vs road crest 2.74 m, 69.1 m3/s |
| 4 | 1.00 | (unnamed) | Leominster | 1.42 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Depot Street | Fitchburg | 1.19 m of water at peak; over 30 cm for 34.5 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); water beside the road 1.09 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.46); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 2 | Leominster | 0.73 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 5.5 h into the storm; worst hour 79 mm (47% of the storm); water beside the road 0.66 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 75 mm; catchment 39.6 ha) (P 1.00) |
| 7 | 1.00 | Route 12 | Leominster | 0.94 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.09 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 117 | Leominster | 1.09 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 9 | 1.00 | Route 117 | Leominster | 1.09 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 60 mm (41% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 10 | 1.00 | Litchfield Street | Leominster | 1.53 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 70 | Lancaster | 1.67 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (38% of the storm); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57); a culvert within 100 m is overtopped |
| 12 | 1.00 | Merriam Avenue | Leominster | 0.86 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.67 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.29 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.72); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 13 | 1.00 | Shirley Street | Pepperell | 0.73 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 8.5 h into the storm; worst hour 37 mm (34% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 1.00 | Route 12 | Leominster | 0.69 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 140 | Princeton | 0.83 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 42 mm (30% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
