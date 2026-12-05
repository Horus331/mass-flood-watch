# Road-closure prototype: sep2023_proto_fg_L2_2m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 2 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 21 |
| Expected closures (sum of probabilities) | 1.1 |
| Segments with closure probability >= 50% | 1 (1.0 km) |
| Further segments that may close (stream reaches the road crest) | 12 (9.4 km) |
| Culverts overtopped / surcharged | 0 / 1 of 3 |
| Road segments cut off from hospitals | 6 |
| Worst added trip time to a hospital | 6.5 min |
| Heaviest hour of rain | 85.8 mm |
| Flood model run time | 389 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Wachusett Street | Leominster | 1.08 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 5.0 h into the storm; worst hour 74 mm (43% of the storm); water beside the road 1.97 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); culvert (Fall Brook): headwater 39.92 m vs road crest 1.83 m, 11.4 m3/s |
| 2 | 0.01 | Wachusett Street | Leominster | 0.07 m of water at peak; worst hour 76 mm (44% of the storm); water beside the road 2.17 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 0.01 | May Street | Leominster | 0.07 m of water at peak; worst hour 72 mm (44% of the storm); water beside the road 1.67 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 0.01 | Wachusett Street | Leominster | 0.06 m of water at peak; worst hour 65 mm (40% of the storm); water beside the road 1.73 m above its crest (design freeboard 0.30 m; P 1.00); +6 min to the nearest hospital |
| 5 | 0.01 | Hill Street | Leominster | 0.05 m of water at peak; worst hour 86 mm (45% of the storm); water beside the road 4.75 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20) |
| 6 | 0.01 | Peterson Street | Leominster | 0.04 m of water at peak; worst hour 66 mm (41% of the storm); water beside the road 1.12 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 7 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 67 mm (41% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 8 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 1.18 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 9 | 0.00 | Elm Street | Leominster | 0.02 m of water at peak; worst hour 61 mm (40% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.00 | May Street | Leominster | 0.02 m of water at peak; worst hour 63 mm (42% of the storm); water beside the road 1.54 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.00 | Sawmill Road | Leominster | 0.01 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 0.08 m below its crest (design freeboard 0.30 m; P 0.93); cut off from hospitals |
| 12 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 61 mm (39% of the storm) |
| 13 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 60 mm (39% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.30) |
| 14 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 64 mm (41% of the storm); water beside the road 0.66 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 15 | 0.00 | Wachusett Street | Leominster | 0.01 m of water at peak; worst hour 59 mm (38% of the storm); water beside the road 0.72 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
