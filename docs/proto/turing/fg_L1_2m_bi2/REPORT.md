# Road-closure prototype: sep2023_proto_fg_L1_2m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 2 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 29.2 |
| Segments with closure probability >= 50% | 28 (12.5 km) |
| Further segments that may close (stream reaches the road crest) | 102 (39.6 km) |
| Culverts overtopped / surcharged | 14 / 2 of 24 |
| Road segments cut off from hospitals | 74 |
| Worst added trip time to a hospital | 17.9 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 33463 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 100% of them, vs 100% of random points (any day).
- Segments flagged impassable are 1.14x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 12.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 3.51 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 2.07 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 0.99 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 2.97 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.61); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 3.45 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 3.92 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 4 | 1.00 | Granite Street | Leominster | 1.34 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (48% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Pleasant Street | Leominster | 0.86 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 1.26 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.48 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.69); a culvert within 100 m is overtopped |
| 6 | 1.00 | Kingman Drive | Leominster | 1.88 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 2.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.95); a culvert within 100 m is overtopped |
| 7 | 1.00 | Cotton Street | Leominster | 0.79 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 4.02 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.74 m2/s (small cars unstable from 0.3); runoff beside / along the road at 4.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 8 | 1.00 | Adams Street | Leominster | 1.13 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 1.37 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.02 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 9 | 1.00 | Depot Square | Leominster | 3.23 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 1.00 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 1.00 | Summer Street | Leominster | 2.86 m of water at peak; over 30 cm for 30.0 h; 30 cm reached 6.5 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 1.22 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.32); a culvert within 100 m is overtopped |
| 11 | 1.00 | (unnamed) | Leominster | 2.36 m of water at peak; over 30 cm for 30.5 h; 30 cm reached 6.0 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.93 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.49 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.73); a culvert within 100 m is overtopped |
| 12 | 1.00 | Union Street | Leominster | 0.91 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 1.00 | Manchester Street | Leominster | 1.52 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 1.26 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 1.00 | Pleasant Street | Leominster | 0.95 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 2.57 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); a culvert within 100 m is overtopped |
| 15 | 1.00 | Exchange Street | Leominster | 2.04 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 0.92 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); culvert (Unknown): headwater 5.21 m vs road crest 2.96 m, 51.6 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
