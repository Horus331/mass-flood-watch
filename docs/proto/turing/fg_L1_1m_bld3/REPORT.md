# Road-closure prototype: sep2023_proto_fg_L1_1m_bld3

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 1 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 28.6 |
| Segments with closure probability >= 50% | 26 (13.5 km) |
| Further segments that may close (stream reaches the road crest) | 128 (46.8 km) |
| Culverts overtopped / surcharged | 13 / 4 of 24 |
| Road segments cut off from hospitals | 122 |
| Worst added trip time to a hospital | 14.5 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 1940 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 0.81x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 11.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 2.19 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 3.12 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 1.25 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.76 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 2.19 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 3.99 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.78); a culvert within 100 m is overtopped |
| 4 | 1.00 | Kingman Drive | Leominster | 1.33 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 2.35 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.29); a culvert within 100 m is overtopped |
| 5 | 1.00 | Granite Street | Leominster | 1.08 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 81 mm (48% of the storm); water beside the road 3.88 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | Union Street | Leominster | 1.14 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.21 m below its crest (design freeboard 0.30 m; P 0.72) |
| 7 | 1.00 | (unnamed) | Leominster | 1.71 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.73 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22); a culvert within 100 m is overtopped |
| 8 | 1.00 | Manchester Street | Leominster | 1.71 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.01 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | Pleasant Street | Leominster | 1.09 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.59 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); a culvert within 100 m is overtopped |
| 10 | 1.00 | Depot Square | Leominster | 2.19 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 1.00 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Summer Street | Leominster | 2.19 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 1.21 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 1.00 | Exchange Street | Leominster | 1.94 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 5.0 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 5.07 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.91); culvert (Unknown): headwater 3.71 m vs road crest 2.96 m, 38.1 m3/s |
| 13 | 1.00 | (unnamed) | Leominster | 1.30 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (47% of the storm); water beside the road 0.81 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Unknown): headwater 3.17 m vs road crest 3.05 m, 37.3 m3/s |
| 14 | 1.00 | Revolution Drive | Leominster | 1.75 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (47% of the storm); water beside the road 6.34 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Unknown): headwater 6.93 m vs road crest 3.05 m, 38.9 m3/s |
| 15 | 1.00 | (unnamed) | Leominster | 1.14 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 5.0 h into the storm; worst hour 85 mm (45% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
