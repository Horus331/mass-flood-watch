# Road-closure prototype: sep2023_loss_RES40

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 40 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,542 |
| Expected closures (sum of probabilities) | 129.7 |
| Segments with closure probability >= 50% | 102 (61.1 km) |
| Further segments that may close (stream reaches the road crest) | 56 (41.6 km) |
| Culverts overtopped / surcharged | 75 / 2 of 616 |
| Road segments cut off from hospitals | 489 |
| Worst added trip time to a hospital | 27.2 min |
| Heaviest hour of rain | 89.3 mm |
| Flood model run time | 522 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 80% of them, vs 67% of random points (any day).
- Segments flagged impassable are 3.26x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 4; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 2.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Mechanic Street | Leominster | 0.79 m of water at peak; over 30 cm for 9.7 h; 30 cm reached 6.4 h into the storm; worst hour 85 mm (45% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 12 | Leominster | 0.79 m of water at peak; over 30 cm for 6.1 h; 30 cm reached 6.3 h into the storm; worst hour 82 mm (45% of the storm); water beside the road 0.02 m below its crest (design freeboard 0.30 m; P 0.97); a culvert within 100 m is overtopped |
| 3 | 1.00 | Litchfield Street | Leominster | 1.22 m of water at peak; over 30 cm for 10.6 h; 30 cm reached 6.7 h into the storm; worst hour 66 mm (43% of the storm) |
| 4 | 1.00 | Route 117 | Leominster | 0.65 m of water at peak; over 30 cm for 6.3 h; 30 cm reached 7.1 h into the storm; worst hour 61 mm (42% of the storm); water beside the road 0.34 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.58); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 140 | Sterling | 0.88 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 8.0 h into the storm; worst hour 34 mm (47% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.15); a culvert within 100 m is overtopped |
| 6 | 1.00 | Whitney Street | Leominster | 0.86 m of water at peak; over 30 cm for 8.8 h; 30 cm reached 6.6 h into the storm; worst hour 84 mm (45% of the storm) |
| 7 | 1.00 | Pleasant Street | Leominster | 0.78 m of water at peak; over 30 cm for 11.9 h; 30 cm reached 6.1 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |
| 8 | 1.00 | Water Street | Leominster | 0.65 m of water at peak; over 30 cm for 5.7 h; 30 cm reached 6.4 h into the storm; worst hour 85 mm (45% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.36); a culvert within 100 m is overtopped |
| 9 | 1.00 | Route 31 | Princeton | 0.79 m of water at peak; over 30 cm for 4.4 h; 30 cm reached 6.8 h into the storm; worst hour 47 mm (36% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.09 m2/s (small cars unstable from 0.3); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.90); a culvert within 100 m is overtopped |
| 10 | 1.00 | Litchfield Street | Leominster | 0.69 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 6.2 h into the storm; worst hour 73 mm (45% of the storm) |
| 11 | 1.00 | Cotton Street | Leominster | 0.96 m of water at peak; over 30 cm for 13.7 h; 30 cm reached 5.8 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99) |
| 12 | 1.00 | Adams Street | Leominster | 1.03 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.8 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.22 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12) |
| 13 | 1.00 | Cottage Street | Leominster | 1.04 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 5.8 h into the storm; worst hour 87 mm (45% of the storm) |
| 14 | 1.00 | (unnamed) | Leominster | 0.69 m of water at peak; over 30 cm for 11.2 h; 30 cm reached 6.1 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.48 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20); a culvert within 100 m is overtopped |
| 15 | 1.00 | Spruce Street | Leominster | 0.71 m of water at peak; over 30 cm for 9.2 h; 30 cm reached 6.4 h into the storm; worst hour 84 mm (45% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
