# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 226.7 |
| Segments with closure probability >= 50% | 120 (87.4 km) |
| Further segments that may close (stream reaches the road crest) | 221 (148.1 km) |
| Culverts overtopped / surcharged | 245 / 11 of 10736 |
| Road segments cut off from hospitals | 896 |
| Worst added trip time to a hospital | 21.9 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 347 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 15% of random points (any day).
- Segments flagged impassable are 16.91x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.42 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 11.90 m vs road crest 2.74 m, 47.3 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.28 m of water at peak; over 30 cm for 21.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 12 | West Boylston | 0.68 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 12.5 h into the storm; worst hour 11 mm (37% of the storm); water beside the road 0.70 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3) |
| 4 | 1.00 | Route 12 | Leominster | 0.85 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Litchfield Street | Leominster | 1.25 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 117 | Leominster | 0.92 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 7 | 1.00 | Route 117 | Leominster | 0.92 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.19); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 140 | Princeton | 0.65 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 5.5 h into the storm; worst hour 42 mm (30% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | Route 70 | Lancaster | 1.08 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 9.0 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Merriam Avenue | Leominster | 0.68 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.19 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.42); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 11 | 1.00 | Kingman Drive | Leominster | 1.12 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.78); a culvert within 100 m is overtopped |
| 12 | 1.00 | James Brook Way | Ayer | 0.86 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 6.0 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |
| 13 | 1.00 | (unnamed) | Spencer | 0.63 m of water at peak; over 30 cm for 29.0 h; 30 cm reached 5.0 h into the storm; worst hour 38 mm (49% of the storm) |
| 14 | 1.00 | Lovell Street | Shirley | 1.00 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 9.5 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Adams Street | Leominster | 1.21 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
