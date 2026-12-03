# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn92_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 304.6 |
| Segments with closure probability >= 50% | 176 (120.1 km) |
| Further segments that may close (stream reaches the road crest) | 311 (211.0 km) |
| Culverts overtopped / surcharged | 352 / 14 of 10736 |
| Road segments cut off from hospitals | 1392 |
| Worst added trip time to a hospital | 28.2 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 322 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 82% of them, vs 16% of random points (any day).
- Segments flagged impassable are 11.86x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 2 | Harvard | 0.90 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 29 mm (48% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 2 | Harvard | 0.90 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 20.0 h into the storm; worst hour 33 mm (51% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Lancaster | 1.75 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (58% of the storm); water beside the road 0.41 m below its crest (design freeboard 0.30 m; P 0.23); culvert (Trib to Still River): headwater 22.19 m vs road crest 2.74 m, 67.1 m3/s |
| 4 | 1.00 | (unnamed) | Leominster | 1.40 m of water at peak; over 30 cm for 23.5 h; 30 cm reached 5.5 h into the storm; worst hour 48 mm (46% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 5 | 1.00 | Depot Street | Fitchburg | 1.07 m of water at peak; over 30 cm for 34.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (33% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.15); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 12 | Leominster | 1.00 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.0 h into the storm; worst hour 39 mm (41% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Litchfield Street | Leominster | 1.49 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.0 h into the storm; worst hour 39 mm (45% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 70 | Lancaster | 1.59 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (46% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); a culvert within 100 m is overtopped |
| 9 | 1.00 | Route 117 | Leominster | 1.06 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 43 mm (50% of the storm); cut off from hospitals |
| 10 | 1.00 | Route 117 | Leominster | 1.06 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 6.5 h into the storm; worst hour 43 mm (50% of the storm); water beside the road 0.07 m below its crest (design freeboard 0.30 m; P 0.93); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.35); a culvert within 100 m is overtopped |
| 11 | 1.00 | Merriam Avenue | Leominster | 0.78 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 5.5 h into the storm; worst hour 46 mm (48% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.25 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.54); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 42 mm; catchment 13.0 ha) (P 1.00) |
| 12 | 1.00 | Shirley Street | Pepperell | 0.74 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 8.5 h into the storm; worst hour 35 mm (49% of the storm) |
| 13 | 1.00 | Route 140 | Princeton | 0.78 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 7.0 h into the storm; worst hour 42 mm (40% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 1.00 | Kingman Drive | Leominster | 1.22 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 5.5 h into the storm; worst hour 48 mm (49% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.80); a culvert within 100 m is overtopped |
| 15 | 1.00 | James Brook Way | Ayer | 1.33 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 43 mm (54% of the storm); water beside the road 0.48 m below its crest (design freeboard 0.30 m; P 0.12); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
