# Road-closure prototype: sep2023_proto_fg_L1_2m_bi

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 2 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 23.5 |
| Segments with closure probability >= 50% | 24 (11.2 km) |
| Further segments that may close (stream reaches the road crest) | 18 (5.9 km) |
| Culverts overtopped / surcharged | 15 / 0 of 24 |
| Road segments cut off from hospitals | 39 |
| Worst added trip time to a hospital | 15.2 min |
| Heaviest hour of rain | 56.1 mm |
| Flood model run time | 19508 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 50% of them, vs 58% of random points (any day).
- Segments flagged impassable are 1.45x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 10.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 3.50 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 7.0 h into the storm; worst hour 48 mm (64% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.14); runoff beside / along the road at 4.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | Water Street | Leominster | 3.45 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 7.0 h into the storm; worst hour 48 mm (64% of the storm); water beside the road 3.92 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Granite Street | Leominster | 1.33 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 41 mm (60% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Kingman Drive | Leominster | 1.93 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 48 mm (63% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.98); a culvert within 100 m is overtopped |
| 5 | 1.00 | Pleasant Street | Leominster | 0.80 m of water at peak; over 30 cm for 25.0 h; 30 cm reached 6.5 h into the storm; worst hour 50 mm (64% of the storm); water beside the road 1.16 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.35 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.58); a culvert within 100 m is overtopped |
| 6 | 1.00 | Depot Square | Leominster | 3.22 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 7.0 h into the storm; worst hour 48 mm (64% of the storm); a culvert within 100 m is overtopped |
| 7 | 1.00 | Summer Street | Leominster | 2.88 m of water at peak; over 30 cm for 29.5 h; 30 cm reached 7.0 h into the storm; worst hour 48 mm (64% of the storm); water beside the road 0.24 m below its crest (design freeboard 0.30 m; P 0.66); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.31); a culvert within 100 m is overtopped |
| 8 | 1.00 | Adams Street | Leominster | 0.91 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 6.5 h into the storm; worst hour 52 mm (66% of the storm); water beside the road 1.10 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.68 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.97); a culvert within 100 m is overtopped |
| 9 | 1.00 | (unnamed) | Leominster | 2.25 m of water at peak; over 30 cm for 25.0 h; 30 cm reached 6.5 h into the storm; worst hour 50 mm (64% of the storm); water beside the road 0.81 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.38 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.37); a culvert within 100 m is overtopped |
| 10 | 1.00 | Manchester Street | Leominster | 1.50 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 6.0 h into the storm; worst hour 52 mm (63% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Exchange Street | Leominster | 2.18 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.5 h into the storm; worst hour 48 mm (63% of the storm); water beside the road 1.21 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); culvert (Unknown): headwater 5.45 m vs road crest 3.05 m, 59.4 m3/s |
| 12 | 1.00 | Revolution Drive | Leominster | 2.39 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.5 h into the storm; worst hour 46 mm (60% of the storm); water beside the road 0.23 m below its crest (design freeboard 0.30 m; P 0.67); culvert (Unknown): headwater 11.23 m vs road crest 3.05 m, 51.1 m3/s |
| 13 | 1.00 | (unnamed) | Leominster | 1.66 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 6.0 h into the storm; worst hour 46 mm (61% of the storm); culvert (Unknown): headwater 5.45 m vs road crest 3.05 m, 59.4 m3/s |
| 14 | 1.00 | Kendall Place | Leominster | 0.63 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 7.0 h into the storm; worst hour 50 mm (65% of the storm); water beside the road 0.65 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 1.00 | Route 12 | Leominster | 0.60 m of water at peak; over 30 cm for 23.0 h; 30 cm reached 6.5 h into the storm; worst hour 49 mm (65% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
