# Road-closure prototype: sep2023_proto_fg_L2_10m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 10 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 21 |
| Expected closures (sum of probabilities) | 1.0 |
| Segments with closure probability >= 50% | 1 (1.0 km) |
| Further segments that may close (stream reaches the road crest) | 4 (3.3 km) |
| Culverts overtopped / surcharged | 0 / 0 of 3 |
| Road segments cut off from hospitals | 6 |
| Worst added trip time to a hospital | 4.5 min |
| Heaviest hour of rain | 85.8 mm |
| Flood model run time | 32 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.97 | Wachusett Street | Leominster | 0.48 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 5.5 h into the storm; worst hour 74 mm (43% of the storm); water beside the road 0.70 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Fall Brook): headwater 43.96 m vs road crest 1.83 m, 12.0 m3/s |
| 2 | 0.01 | (unnamed) | Leominster | 0.05 m of water at peak; worst hour 59 mm (39% of the storm); water beside the road 1.36 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 3 | 0.00 | May Street | Leominster | 0.03 m of water at peak; worst hour 62 mm (42% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.36) |
| 4 | 0.00 | Peterson Street | Leominster | 0.03 m of water at peak; worst hour 66 mm (41% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); cut off from hospitals |
| 5 | 0.00 | Wachusett Street | Leominster | 0.02 m of water at peak; worst hour 76 mm (44% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99) |
| 6 | 0.00 | Hill Street | Leominster | 0.02 m of water at peak; worst hour 86 mm (45% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.42) |
| 7 | 0.00 | May Street | Leominster | 0.02 m of water at peak; worst hour 72 mm (44% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99) |
| 8 | 0.00 | (unnamed) | Leominster | 0.02 m of water at peak; worst hour 64 mm (41% of the storm); cut off from hospitals |
| 9 | 0.00 | Wachusett Street | Leominster | 0.02 m of water at peak; worst hour 65 mm (40% of the storm); water beside the road 0.29 m below its crest (design freeboard 0.30 m; P 0.54) |
| 10 | 0.00 | (unnamed) | Leominster | 0.02 m of water at peak; worst hour 67 mm (41% of the storm); cut off from hospitals |
| 11 | 0.00 | Elm Street | Leominster | 0.02 m of water at peak; worst hour 62 mm (40% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.64) |
| 12 | 0.00 | Sawmill Road | Leominster | 0.01 m of water at peak; worst hour 59 mm (40% of the storm); cut off from hospitals |
| 13 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 58 mm (39% of the storm); cut off from hospitals |
| 14 | 0.00 | Wachusett Street | Leominster | 0.01 m of water at peak; worst hour 59 mm (38% of the storm) |
| 15 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 61 mm (39% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
