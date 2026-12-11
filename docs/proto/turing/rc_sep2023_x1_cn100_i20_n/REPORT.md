# Road-closure prototype: sep2023_proto_rc_sep2023_x1_cn100_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 421.7 |
| Segments with closure probability >= 50% | 287 (212.2 km) |
| Further segments that may close (stream reaches the road crest) | 452 (301.8 km) |
| Culverts overtopped / surcharged | 469 / 12 of 10736 |
| Road segments cut off from hospitals | 1881 |
| Worst added trip time to a hospital | 45.1 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 437 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 91% of them, vs 24% of random points (any day).
- Segments flagged impassable are 10.53x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 5 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.6%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 1.19 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 18.5 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 1.19 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 18.5 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Lancaster | 1.88 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.29 m below its crest (design freeboard 0.30 m; P 0.52); culvert (Trib to Still River): headwater 27.92 m vs road crest 2.74 m, 75.9 m3/s |
| 4 | 1.00 | (unnamed) | Leominster | 1.54 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 12 | West Boylston | 0.70 m of water at peak; over 30 cm for 23.5 h; 30 cm reached 13.0 h into the storm; worst hour 11 mm (37% of the storm); water beside the road 0.73 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.26 m2/s (small cars unstable from 0.3) |
| 6 | 1.00 | Depot Street | Fitchburg | 1.49 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); water beside the road 1.08 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36); a culvert within 100 m is overtopped |
| 7 | 1.00 | Route 31 | Fitchburg | 0.64 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 7.5 h into the storm; worst hour 31 mm (29% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | West Main Street | Ayer | 0.97 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 22.0 h into the storm; worst hour 23 mm (30% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Water Street | Leominster | 1.55 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 12 | Leominster | 1.12 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 70 | Lancaster | 1.84 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 8.5 h into the storm; worst hour 24 mm (37% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Route 70 | Lancaster | 1.84 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (38% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.37); a culvert within 100 m is overtopped |
| 13 | 1.00 | Litchfield Street | Leominster | 1.81 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Route 117 | Leominster | 1.17 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 15 | 1.00 | Route 117 | Leominster | 1.17 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.48); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
