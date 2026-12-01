# Road-closure prototype: sep2023_loss_NFP_LO

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,542 |
| Expected closures (sum of probabilities) | 92.0 |
| Segments with closure probability >= 50% | 62 (47.0 km) |
| Further segments that may close (stream reaches the road crest) | 102 (60.5 km) |
| Culverts overtopped / surcharged | 107 / 3 of 616 |
| Road segments cut off from hospitals | 617 |
| Worst added trip time to a hospital | 22.1 min |
| Heaviest hour of rain | 89.3 mm |
| Flood model run time | 2259 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 80% of them, vs 64% of random points (any day).
- Segments flagged impassable are 2.89x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 4; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 1.19 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 5.6 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.00 m below its crest (design freeboard 0.30 m; P 0.98); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); a culvert within 100 m is overtopped |
| 2 | 1.00 | Depot Street | Fitchburg | 0.97 m of water at peak; over 30 cm for 33.6 h; 30 cm reached 0.1 h into the storm; worst hour 31 mm (31% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.67); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 12 | Leominster | 0.77 m of water at peak; over 30 cm for 8.1 h; 30 cm reached 5.8 h into the storm; worst hour 78 mm (45% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 4 | 1.00 | Litchfield Street | Leominster | 1.45 m of water at peak; over 30 cm for 12.2 h; 30 cm reached 5.9 h into the storm; worst hour 66 mm (43% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Water Street | Leominster | 1.20 m of water at peak; over 30 cm for 18.1 h; 30 cm reached 5.6 h into the storm; worst hour 85 mm (45% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 117 | Leominster | 0.96 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.2 h into the storm; worst hour 58 mm (41% of the storm); cut off from hospitals |
| 7 | 1.00 | Route 117 | Leominster | 0.96 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 6.2 h into the storm; worst hour 61 mm (42% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.65); a culvert within 100 m is overtopped |
| 8 | 1.00 | Merriam Avenue | Leominster | 0.74 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (46% of the storm); water beside the road 0.55 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.62); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 81 mm; catchment 13.0 ha) (P 1.00) |
| 9 | 1.00 | Route 140 | Princeton | 0.78 m of water at peak; over 30 cm for 7.8 h; 30 cm reached 6.7 h into the storm; worst hour 42 mm (30% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.58); a culvert within 100 m is overtopped |
| 10 | 1.00 | Kingman Drive | Leominster | 1.10 m of water at peak; over 30 cm for 12.7 h; 30 cm reached 5.4 h into the storm; worst hour 85 mm (46% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.94); a culvert within 100 m is overtopped |
| 11 | 1.00 | Adams Street | Leominster | 1.20 m of water at peak; over 30 cm for 23.8 h; 30 cm reached 5.3 h into the storm; worst hour 87 mm (45% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.38); a culvert within 100 m is overtopped |
| 12 | 1.00 | Litchfield Street | Leominster | 0.81 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 5.6 h into the storm; worst hour 73 mm (45% of the storm); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.66) |
| 13 | 1.00 | Depot Square | Leominster | 1.19 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 5.6 h into the storm; worst hour 85 mm (45% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Commercial Road | Leominster | 1.36 m of water at peak; over 30 cm for 9.8 h; 30 cm reached 6.0 h into the storm; worst hour 77 mm (44% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 1.00 | Exchange Street | Leominster | 0.93 m of water at peak; over 30 cm for 6.1 h; 30 cm reached 5.3 h into the storm; worst hour 86 mm (46% of the storm); water beside the road 0.80 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.03 m2/s (small cars unstable from 0.3); runoff beside / along the road at 4.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); culvert (Unknown): headwater 5.21 m vs road crest 2.96 m, 51.6 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
