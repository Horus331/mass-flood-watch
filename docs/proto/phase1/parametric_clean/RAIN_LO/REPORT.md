# Road-closure prototype: sep2023_loss_RAIN_LO

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,542 |
| Expected closures (sum of probabilities) | 64.9 |
| Segments with closure probability >= 50% | 46 (33.7 km) |
| Further segments that may close (stream reaches the road crest) | 69 (39.9 km) |
| Culverts overtopped / surcharged | 66 / 0 of 616 |
| Road segments cut off from hospitals | 379 |
| Worst added trip time to a hospital | 18.7 min |
| Heaviest hour of rain | 71.4 mm |
| Flood model run time | 2724 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 70% of them, vs 59% of random points (any day).
- Segments flagged impassable are 3.27x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 4; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Leominster | 1.01 m of water at peak; over 30 cm for 16.3 h; 30 cm reached 5.8 h into the storm; worst hour 68 mm (45% of the storm); water beside the road 0.01 m below its crest (design freeboard 0.30 m; P 0.97); a culvert within 100 m is overtopped |
| 2 | 1.00 | Litchfield Street | Leominster | 1.12 m of water at peak; over 30 cm for 12.1 h; 30 cm reached 6.2 h into the storm; worst hour 53 mm (43% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 117 | Leominster | 0.81 m of water at peak; over 30 cm for 8.3 h; 30 cm reached 6.7 h into the storm; worst hour 47 mm (41% of the storm); cut off from hospitals |
| 4 | 1.00 | Route 117 | Leominster | 0.81 m of water at peak; over 30 cm for 8.3 h; 30 cm reached 6.7 h into the storm; worst hour 49 mm (42% of the storm); runoff beside / along the road at 0.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 5 | 1.00 | Water Street | Leominster | 1.01 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 5.8 h into the storm; worst hour 68 mm (45% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Kingman Drive | Leominster | 0.90 m of water at peak; over 30 cm for 9.3 h; 30 cm reached 5.7 h into the storm; worst hour 68 mm (46% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.68); a culvert within 100 m is overtopped |
| 7 | 1.00 | Litchfield Street | Leominster | 0.66 m of water at peak; over 30 cm for 7.9 h; 30 cm reached 6.0 h into the storm; worst hour 59 mm (45% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11) |
| 8 | 1.00 | Adams Street | Leominster | 0.90 m of water at peak; over 30 cm for 20.2 h; 30 cm reached 5.6 h into the storm; worst hour 69 mm (45% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | Depot Square | Leominster | 1.01 m of water at peak; over 30 cm for 16.4 h; 30 cm reached 5.8 h into the storm; worst hour 68 mm (45% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Commercial Road | Leominster | 0.91 m of water at peak; over 30 cm for 6.2 h; 30 cm reached 6.7 h into the storm; worst hour 62 mm (44% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Exchange Street | Leominster | 0.77 m of water at peak; over 30 cm for 5.7 h; 30 cm reached 5.5 h into the storm; worst hour 68 mm (46% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.48 m2/s (small cars unstable from 0.3); runoff beside / along the road at 2.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.98); culvert (Unknown): headwater 2.85 m vs road crest 2.96 m, 30.5 m3/s |
| 12 | 1.00 | Constitution Drive | Leominster | 0.72 m of water at peak; over 30 cm for 5.2 h; 30 cm reached 5.6 h into the storm; worst hour 65 mm (47% of the storm) |
| 13 | 1.00 | (unnamed) | Leominster | 0.68 m of water at peak; over 30 cm for 4.7 h; 30 cm reached 5.7 h into the storm; worst hour 67 mm (47% of the storm); culvert (Unknown): headwater 2.74 m vs road crest 3.05 m, 31.1 m3/s |
| 14 | 1.00 | Houghton Road | Princeton | 0.65 m of water at peak; over 30 cm for 4.4 h; 30 cm reached 7.8 h into the storm; worst hour 39 mm (49% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.49); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 12 | Leominster | 0.62 m of water at peak; over 30 cm for 7.7 h; 30 cm reached 6.2 h into the storm; worst hour 62 mm (45% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
