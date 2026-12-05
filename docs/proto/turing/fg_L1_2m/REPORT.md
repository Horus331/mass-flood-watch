# Road-closure prototype: sep2023_proto_fg_L1_2m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 2 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 25.0 |
| Segments with closure probability >= 50% | 22 (12.6 km) |
| Further segments that may close (stream reaches the road crest) | 105 (41.4 km) |
| Culverts overtopped / surcharged | 13 / 4 of 24 |
| Road segments cut off from hospitals | 98 |
| Worst added trip time to a hospital | 20.8 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 256 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 0.96x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 9.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 2.10 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 2.26 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 1.09 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 2.10 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 3.59 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.62); a culvert within 100 m is overtopped |
| 4 | 1.00 | Granite Street | Leominster | 1.13 m of water at peak; over 30 cm for 32.5 h; 30 cm reached 1.5 h into the storm; worst hour 81 mm (48% of the storm); water beside the road 2.49 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Kingman Drive | Leominster | 1.42 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 2.38 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 6 | 1.00 | Manchester Street | Leominster | 1.53 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 1.42 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Depot Square | Leominster | 2.10 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.03 m below its crest (design freeboard 0.30 m; P 0.96); a culvert within 100 m is overtopped |
| 8 | 1.00 | Summer Street | Leominster | 2.10 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.14 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | (unnamed) | Leominster | 1.91 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.57 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.20 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22); a culvert within 100 m is overtopped |
| 10 | 1.00 | Union Street | Leominster | 0.99 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.62) |
| 11 | 1.00 | Pleasant Street | Leominster | 1.01 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 5.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.59 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); a culvert within 100 m is overtopped |
| 12 | 1.00 | Exchange Street | Leominster | 1.62 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 4.77 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.93); culvert (Unknown): headwater 3.67 m vs road crest 2.96 m, 37.7 m3/s |
| 13 | 1.00 | Revolution Drive | Leominster | 1.86 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (47% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); culvert (Unknown): headwater 6.86 m vs road crest 3.05 m, 38.7 m3/s |
| 14 | 1.00 | (unnamed) | Leominster | 1.31 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (47% of the storm); culvert (Unknown): headwater 3.12 m vs road crest 3.05 m, 36.8 m3/s |
| 15 | 1.00 | (unnamed) | Leominster | 0.99 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (45% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
