# Road-closure prototype: sep2023_proto_fg_L1_5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 5 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 23.5 |
| Segments with closure probability >= 50% | 23 (11.7 km) |
| Further segments that may close (stream reaches the road crest) | 73 (30.4 km) |
| Culverts overtopped / surcharged | 11 / 2 of 24 |
| Road segments cut off from hospitals | 76 |
| Worst added trip time to a hospital | 18.2 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 55 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 1.13x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 9.8%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 12 | Leominster | 2.10 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (45% of the storm) |
| 2 | 1.00 | (unnamed) | Leominster | 1.90 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 1.89 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 3.59 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.72); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 12 | Leominster | 0.83 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Granite Street | Leominster | 1.12 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (47% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Kingman Drive | Leominster | 1.43 m of water at peak; over 30 cm for 27.0 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 2.29 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); a culvert within 100 m is overtopped |
| 7 | 1.00 | Adams Street | Leominster | 2.06 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 1.00 | Depot Square | Leominster | 1.89 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.00 m below its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 9 | 1.00 | Summer Street | Leominster | 1.89 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road -0.00 m below its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 10 | 1.00 | Manchester Street | Leominster | 0.86 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Union Street | Leominster | 0.76 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm) |
| 12 | 1.00 | Exchange Street | Leominster | 1.58 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.69); culvert (Unknown): headwater 3.60 m vs road crest 2.96 m, 36.9 m3/s |
| 13 | 1.00 | Pleasant Street | Leominster | 0.68 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 1.21 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); a culvert within 100 m is overtopped |
| 14 | 1.00 | Constitution Drive | Leominster | 1.76 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (47% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Revolution Drive | Leominster | 1.75 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 1.14 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Unknown): headwater 6.72 m vs road crest 3.05 m, 38.2 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
