# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i20_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 106.5 |
| Segments with closure probability >= 50% | 23 (17.0 km) |
| Further segments that may close (stream reaches the road crest) | 112 (77.8 km) |
| Culverts overtopped / surcharged | 70 / 6 of 10736 |
| Road segments cut off from hospitals | 317 |
| Worst added trip time to a hospital | 20.8 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 340 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 73% of them, vs 12% of random points (any day).
- Segments flagged impassable are 41.07x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.37 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (32% of the storm); culvert (Trib to Still River): headwater 5.31 m vs road crest 2.74 m, 28.0 m3/s |
| 2 | 1.00 | Ash Street | Clinton | 1.32 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 24.0 h into the storm; worst hour 7 mm (26% of the storm); water beside the road 1.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 1.00 | Ash Street | Clinton | 0.99 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 28.5 h into the storm; worst hour 7 mm (26% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 0.99 | (unnamed) | Leominster | 0.54 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 3.0 h into the storm; worst hour 84 mm (44% of the storm); water beside the road 0.15 m below its crest (design freeboard 0.30 m; P 0.84); a culvert within 100 m is overtopped |
| 5 | 0.99 | Hospital Road | Shirley | 0.53 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 39 mm (40% of the storm) |
| 6 | 0.99 | Litchfield Street | Leominster | 0.52 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 4.0 h into the storm; worst hour 65 mm (40% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.98 | Lovell Street | Shirley | 0.50 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 40 mm (41% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.89 | Kingman Drive | Leominster | 0.42 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 3.0 h into the storm; worst hour 86 mm (44% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); a culvert within 100 m is overtopped |
| 9 | 0.88 | Route 117 | Leominster | 0.42 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 4.5 h into the storm; worst hour 58 mm (38% of the storm); cut off from hospitals |
| 10 | 0.88 | Route 117 | Leominster | 0.42 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 4.5 h into the storm; worst hour 60 mm (39% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.81 | (unnamed) | Harvard | 0.39 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 24.0 h into the storm; worst hour 39 mm (40% of the storm) |
| 12 | 0.80 | Commercial Road | Leominster | 0.38 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 4.5 h into the storm; worst hour 76 mm (43% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 0.77 | Route 9 | Framingham | 0.37 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 2.0 h into the storm; worst hour 4 mm (28% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.77 | Route 9 | Framingham | 0.37 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 2.0 h into the storm; worst hour 4 mm (28% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.76 | Smith Street | Leominster | 0.37 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 7.0 h into the storm; worst hour 80 mm (46% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
