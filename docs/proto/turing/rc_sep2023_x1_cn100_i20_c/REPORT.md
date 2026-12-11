# Road-closure prototype: sep2023_proto_rc_sep2023_x1_cn100_i20_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 426.3 |
| Segments with closure probability >= 50% | 276 (208.7 km) |
| Further segments that may close (stream reaches the road crest) | 506 (313.0 km) |
| Culverts overtopped / surcharged | 473 / 12 of 10736 |
| Road segments cut off from hospitals | 1980 |
| Worst added trip time to a hospital | 44.1 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 441 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 91% of them, vs 25% of random points (any day).
- Segments flagged impassable are 11.38x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 5 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.6%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 1.13 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 1.13 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Lancaster | 1.86 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.31 m below its crest (design freeboard 0.30 m; P 0.48); culvert (Trib to Still River): headwater 26.72 m vs road crest 2.74 m, 74.2 m3/s |
| 4 | 1.00 | (unnamed) | Leominster | 1.43 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 12 | West Boylston | 0.69 m of water at peak; over 30 cm for 23.5 h; 30 cm reached 13.0 h into the storm; worst hour 11 mm (37% of the storm); water beside the road 0.72 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3) |
| 6 | 1.00 | Depot Street | Fitchburg | 1.50 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); water beside the road 1.09 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.44); a culvert within 100 m is overtopped |
| 7 | 1.00 | Route 2 | Leominster | 0.75 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 5.5 h into the storm; worst hour 79 mm (47% of the storm); water beside the road 0.67 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 75 mm; catchment 39.6 ha) (P 1.00) |
| 8 | 1.00 | Water Street | Leominster | 1.43 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (45% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | West Main Street | Ayer | 0.89 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 23.0 h into the storm; worst hour 23 mm (30% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 12 | Leominster | 0.98 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.51 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 70 | Lancaster | 1.79 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 8.5 h into the storm; worst hour 24 mm (37% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Route 70 | Lancaster | 1.80 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 13 | 1.00 | Litchfield Street | Leominster | 1.71 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 14 | 1.00 | Route 117 | Leominster | 1.12 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.0 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 15 | 1.00 | Route 117 | Leominster | 1.12 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.0 h into the storm; worst hour 60 mm (41% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
