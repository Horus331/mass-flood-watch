# Road-closure prototype: sep2023_proto_rc_sep2023_x1_cn80_i20_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 250.0 |
| Segments with closure probability >= 50% | 104 (73.9 km) |
| Further segments that may close (stream reaches the road crest) | 301 (189.3 km) |
| Culverts overtopped / surcharged | 276 / 9 of 10736 |
| Road segments cut off from hospitals | 1304 |
| Worst added trip time to a hospital | 23.0 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 446 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 28% of random points (any day).
- Segments flagged impassable are 12.82x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.55 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 12.84 m vs road crest 2.74 m, 49.4 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 1.03 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 12 | Leominster | 0.69 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (45% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 4 | 1.00 | Litchfield Street | Leominster | 1.21 m of water at peak; over 30 cm for 21.5 h; 30 cm reached 6.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 117 | Leominster | 0.84 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 6.5 h into the storm; worst hour 58 mm (40% of the storm); cut off from hospitals |
| 6 | 1.00 | Route 117 | Leominster | 0.84 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (41% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |
| 7 | 1.00 | Water Street | Leominster | 1.04 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Merriam Avenue | Leominster | 0.65 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.52); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 82 mm; catchment 13.0 ha) (P 1.00) |
| 9 | 1.00 | Route 70 | Lancaster | 1.14 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 24 mm (37% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 70 | Lancaster | 1.15 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 25 mm (38% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Adams Street | Leominster | 0.92 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 1.00 | Litchfield Street | Leominster | 0.68 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 6.0 h into the storm; worst hour 73 mm (44% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.62) |
| 13 | 1.00 | Kingman Drive | Leominster | 0.85 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.51); a culvert within 100 m is overtopped |
| 14 | 1.00 | Depot Square | Leominster | 1.03 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 15 | 1.00 | James Brook Way | Ayer | 0.96 m of water at peak; over 30 cm for 22.0 h; 30 cm reached 8.5 h into the storm; worst hour 63 mm (44% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
