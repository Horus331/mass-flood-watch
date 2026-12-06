# Road-closure prototype: sep2023_proto_fg_L1_0p5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 0 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 29.8 |
| Segments with closure probability >= 50% | 26 (13.7 km) |
| Further segments that may close (stream reaches the road crest) | 155 (50.3 km) |
| Culverts overtopped / surcharged | 13 / 4 of 24 |
| Road segments cut off from hospitals | 99 |
| Worst added trip time to a hospital | 15.0 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 25773 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 0.92x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 11.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 1.05 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 6.40 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 0.92 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 1.54 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 1.05 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 4.12 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.25 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.75); a culvert within 100 m is overtopped |
| 4 | 1.00 | Kingman Drive | Leominster | 1.09 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 2.71 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.63); a culvert within 100 m is overtopped |
| 5 | 1.00 | Granite Street | Leominster | 1.08 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 81 mm (48% of the storm); water beside the road 3.85 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 6 | 1.00 | Pleasant Street | Leominster | 1.19 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 0.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.55 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 7 | 1.00 | Depot Square | Leominster | 1.05 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 1.00 | Summer Street | Leominster | 1.05 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 2.47 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | (unnamed) | Leominster | 1.31 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 1.56 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.37); a culvert within 100 m is overtopped |
| 10 | 1.00 | Manchester Street | Leominster | 1.64 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.23 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Campbell Avenue | Leominster | 1.48 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 82 mm (46% of the storm); water beside the road 0.00 m below its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 12 | 1.00 | Exchange Street | Leominster | 1.87 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 0.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 5.23 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.90); culvert (Unknown): headwater 3.72 m vs road crest 2.96 m, 38.2 m3/s |
| 13 | 1.00 | (unnamed) | Leominster | 1.21 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 0.5 h into the storm; worst hour 84 mm (47% of the storm); water beside the road 1.02 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Unknown): headwater 3.20 m vs road crest 3.05 m, 37.6 m3/s |
| 14 | 1.00 | Colburn Street | Leominster | 1.07 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 0.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 1.34 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 1.00 | Revolution Drive | Leominster | 1.73 m of water at peak; over 30 cm for 21.5 h; 30 cm reached 0.5 h into the storm; worst hour 84 mm (47% of the storm); water beside the road 6.24 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); culvert (Unknown): headwater 6.96 m vs road crest 3.05 m, 39.0 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
