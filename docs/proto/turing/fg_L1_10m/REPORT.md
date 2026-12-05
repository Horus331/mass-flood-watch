# Road-closure prototype: sep2023_proto_fg_L1_10m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 10 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 23.6 |
| Segments with closure probability >= 50% | 23 (10.7 km) |
| Further segments that may close (stream reaches the road crest) | 36 (16.7 km) |
| Culverts overtopped / surcharged | 10 / 2 of 24 |
| Road segments cut off from hospitals | 32 |
| Worst added trip time to a hospital | 7.9 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 36 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 1.01x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 9.8%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 12 | Leominster | 1.74 m of water at peak; over 30 cm for 29.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.57); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 1.73 m of water at peak; over 30 cm for 28.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (45% of the storm) |
| 3 | 1.00 | (unnamed) | Leominster | 1.38 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 4 | 1.00 | Water Street | Leominster | 1.37 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 4.14 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.63); a culvert within 100 m is overtopped |
| 5 | 1.00 | Granite Street | Leominster | 0.89 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (47% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Pleasant Street | Leominster | 1.58 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.24 m below its crest (design freeboard 0.30 m; P 0.65); a culvert within 100 m is overtopped |
| 7 | 1.00 | Kingman Drive | Leominster | 1.26 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 1.77 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 8 | 1.00 | Campbell Avenue | Leominster | 0.88 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 82 mm (46% of the storm); water beside the road 0.39 m below its crest (design freeboard 0.30 m; P 0.26); culvert (unnamed): headwater 2.19 m vs road crest 2.13 m, 2.2 m3/s |
| 9 | 1.00 | Adams Street | Leominster | 1.64 m of water at peak; over 30 cm for 28.0 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 10 | 1.00 | (unnamed) | Leominster | 1.57 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.12 m below its crest (design freeboard 0.30 m; P 0.89); a culvert within 100 m is overtopped |
| 11 | 1.00 | Depot Square | Leominster | 1.37 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.37); a culvert within 100 m is overtopped |
| 12 | 1.00 | Summer Street | Leominster | 1.37 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.63); a culvert within 100 m is overtopped |
| 13 | 1.00 | Union Street | Leominster | 0.68 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm) |
| 14 | 1.00 | Constitution Drive | Leominster | 1.31 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (47% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Exchange Street | Leominster | 1.29 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.62); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.23); culvert (Unknown): headwater 3.67 m vs road crest 2.96 m, 37.7 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
