# Road-closure prototype: sep2023_loss_RAIN_HI

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,542 |
| Expected closures (sum of probabilities) | 149.3 |
| Segments with closure probability >= 50% | 117 (79.9 km) |
| Further segments that may close (stream reaches the road crest) | 202 (128.9 km) |
| Culverts overtopped / surcharged | 141 / 3 of 616 |
| Road segments cut off from hospitals | 737 |
| Worst added trip time to a hospital | 25.8 min |
| Heaviest hour of rain | 107.1 mm |
| Flood model run time | 2803 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 100% of them, vs 73% of random points (any day).
- Segments flagged impassable are 2.81x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 4; 3 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 2.6%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 1.55 m of water at peak; over 30 cm for 23.7 h; 30 cm reached 5.4 h into the storm; worst hour 101 mm (45% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 2 | 1.00 | Depot Street | Fitchburg | 1.38 m of water at peak; over 30 cm for 34.4 h; 30 cm reached 0.1 h into the storm; worst hour 37 mm (31% of the storm); water beside the road 1.08 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.82); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 1.54 m of water at peak; over 30 cm for 23.8 h; 30 cm reached 5.4 h into the storm; worst hour 102 mm (45% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 12 | Leominster | 0.97 m of water at peak; over 30 cm for 8.8 h; 30 cm reached 5.7 h into the storm; worst hour 93 mm (45% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 5 | 1.00 | Litchfield Street | Leominster | 1.83 m of water at peak; over 30 cm for 13.2 h; 30 cm reached 5.8 h into the storm; worst hour 79 mm (43% of the storm); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.18); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 117 | Leominster | 1.21 m of water at peak; over 30 cm for 9.7 h; 30 cm reached 6.1 h into the storm; worst hour 70 mm (41% of the storm); cut off from hospitals |
| 7 | 1.00 | Route 117 | Leominster | 1.21 m of water at peak; over 30 cm for 9.7 h; 30 cm reached 6.1 h into the storm; worst hour 73 mm (42% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.53); a culvert within 100 m is overtopped |
| 8 | 1.00 | Merriam Avenue | Leominster | 0.86 m of water at peak; over 30 cm for 5.2 h; 30 cm reached 5.3 h into the storm; worst hour 100 mm (46% of the storm); water beside the road 0.67 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.65); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 98 mm; catchment 13.0 ha) (P 1.00) |
| 9 | 1.00 | Route 12 | Leominster | 0.67 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.8 h into the storm; worst hour 102 mm (45% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 140 | Princeton | 0.92 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.5 h into the storm; worst hour 50 mm (30% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.62); a culvert within 100 m is overtopped |
| 11 | 1.00 | Kingman Drive | Leominster | 1.33 m of water at peak; over 30 cm for 15.7 h; 30 cm reached 5.3 h into the storm; worst hour 102 mm (46% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.84); a culvert within 100 m is overtopped |
| 12 | 1.00 | Adams Street | Leominster | 1.48 m of water at peak; over 30 cm for 28.1 h; 30 cm reached 5.2 h into the storm; worst hour 104 mm (45% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.15); a culvert within 100 m is overtopped |
| 13 | 1.00 | Depot Square | Leominster | 1.54 m of water at peak; over 30 cm for 23.8 h; 30 cm reached 5.4 h into the storm; worst hour 102 mm (45% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 14 | 1.00 | Litchfield Street | Leominster | 1.08 m of water at peak; over 30 cm for 9.1 h; 30 cm reached 5.5 h into the storm; worst hour 88 mm (45% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.63); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.59) |
| 15 | 1.00 | Commercial Road | Leominster | 1.63 m of water at peak; over 30 cm for 13.1 h; 30 cm reached 5.9 h into the storm; worst hour 92 mm (44% of the storm); water beside the road 0.22 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
