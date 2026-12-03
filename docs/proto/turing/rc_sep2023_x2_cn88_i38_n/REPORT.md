# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn88_i38_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 219.2 |
| Segments with closure probability >= 50% | 105 (77.5 km) |
| Further segments that may close (stream reaches the road crest) | 219 (146.6 km) |
| Culverts overtopped / surcharged | 235 / 11 of 10736 |
| Road segments cut off from hospitals | 976 |
| Worst added trip time to a hospital | 21.2 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 317 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 14% of random points (any day).
- Segments flagged impassable are 17.77x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.59 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 15.04 m vs road crest 2.74 m, 54.1 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.29 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Depot Street | Fitchburg | 0.63 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 12 | Leominster | 0.89 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 117 | Leominster | 0.96 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 6 | 1.00 | Route 117 | Leominster | 0.96 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); a culvert within 100 m is overtopped |
| 7 | 1.00 | Litchfield Street | Leominster | 1.32 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 6.5 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 70 | Lancaster | 1.31 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 25 mm (38% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); a culvert within 100 m is overtopped |
| 9 | 1.00 | Merriam Avenue | Leominster | 0.71 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.45); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 10 | 1.00 | Route 140 | Princeton | 0.67 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 7.5 h into the storm; worst hour 42 mm (30% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.43); a culvert within 100 m is overtopped |
| 11 | 1.00 | James Brook Way | Ayer | 0.89 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 6.5 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Kingman Drive | Leominster | 1.12 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.76); a culvert within 100 m is overtopped |
| 13 | 1.00 | Lovell Street | Shirley | 1.12 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 9.5 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Adams Street | Leominster | 1.18 m of water at peak; over 30 cm for 23.0 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.37 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 1.00 | Litchfield Street | Leominster | 0.87 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 6.0 h into the storm; worst hour 73 mm (44% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
