# Road-closure prototype: sep2023_proto_fg_L2_0p5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 0 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 21 |
| Expected closures (sum of probabilities) | 7.1 |
| Segments with closure probability >= 50% | 7 (5.3 km) |
| Further segments that may close (stream reaches the road crest) | 12 (6.8 km) |
| Culverts overtopped / surcharged | 1 / 0 of 3 |
| Road segments cut off from hospitals | 21 |
| Worst added trip time to a hospital | 3.2 min |
| Heaviest hour of rain | 85.8 mm |
| Flood model run time | 27613 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Wachusett Street | Leominster | 6.31 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 0.5 h into the storm; worst hour 74 mm (43% of the storm); water beside the road 8.13 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 8.82 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); culvert (Fall Brook): headwater 833760.85 m vs road crest 1.83 m, 1657.9 m3/s |
| 2 | 1.00 | Wachusett Street | Leominster | 3.04 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 0.5 h into the storm; worst hour 76 mm (44% of the storm); water beside the road 6.67 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 13.29 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 3 | 1.00 | May Street | Leominster | 2.27 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 0.5 h into the storm; worst hour 63 mm (42% of the storm); water beside the road 2.53 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.93 m2/s (small cars unstable from 0.3); runoff beside / along the road at 4.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 4 | 1.00 | May Street | Leominster | 1.51 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 0.5 h into the storm; worst hour 72 mm (44% of the storm); water beside the road 3.24 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.66 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.86) |
| 5 | 1.00 | (unnamed) | Leominster | 1.30 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 0.5 h into the storm; worst hour 76 mm (44% of the storm); water beside the road 2.26 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.36 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13) |
| 6 | 1.00 | (unnamed) | Leominster | 1.11 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 0.5 h into the storm; worst hour 76 mm (44% of the storm); water beside the road 1.24 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 2.32 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 7 | 1.00 | Hill Street | Leominster | 0.78 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 5.5 h into the storm; worst hour 86 mm (45% of the storm); water beside the road 5.86 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.63 m2/s (small cars unstable from 0.3); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.94) |
| 8 | 0.06 | Wachusett Street | Leominster | 0.14 m of water at peak; worst hour 59 mm (38% of the storm); water beside the road 1.24 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12) |
| 9 | 0.01 | Peterson Street | Leominster | 0.08 m of water at peak; worst hour 66 mm (41% of the storm); water beside the road 2.68 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 10 | 0.01 | (unnamed) | Leominster | 0.06 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 5.5 h into the storm; worst hour 59 mm (40% of the storm); water beside the road 2.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 57 mm; catchment 0.0 ha) (P 1.00) |
| 11 | 0.01 | Elm Street | Leominster | 0.05 m of water at peak; worst hour 61 mm (40% of the storm); water beside the road 1.81 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.01 | Wachusett Street | Leominster | 0.05 m of water at peak; worst hour 65 mm (40% of the storm); water beside the road 2.95 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 13 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 67 mm (41% of the storm); water beside the road 1.12 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 14 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 60 mm (39% of the storm); water beside the road 2.61 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 15 | 0.00 | Elm Street | Leominster | 0.03 m of water at peak; worst hour 58 mm (38% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
