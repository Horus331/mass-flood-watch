# Road-closure prototype: sep2023_proto_fg_L2_2m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 2 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 21 |
| Expected closures (sum of probabilities) | 2.1 |
| Segments with closure probability >= 50% | 2 (1.9 km) |
| Further segments that may close (stream reaches the road crest) | 11 (8.5 km) |
| Culverts overtopped / surcharged | 0 / 1 of 3 |
| Road segments cut off from hospitals | 10 |
| Worst added trip time to a hospital | 1.8 min |
| Heaviest hour of rain | 85.8 mm |
| Flood model run time | 28502 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Wachusett Street | Leominster | 0.75 m of water at peak; over 30 cm for 26.5 h; 30 cm reached 9.5 h into the storm; worst hour 59 mm (38% of the storm); water beside the road 2.88 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.60 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 2 | 1.00 | Wachusett Street | Leominster | 1.08 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 5.0 h into the storm; worst hour 74 mm (43% of the storm); water beside the road 1.97 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.49); culvert (Fall Brook): headwater 39.94 m vs road crest 1.83 m, 11.4 m3/s |
| 3 | 0.01 | Wachusett Street | Leominster | 0.07 m of water at peak; worst hour 76 mm (44% of the storm); water beside the road 2.17 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.53) |
| 4 | 0.01 | May Street | Leominster | 0.07 m of water at peak; worst hour 72 mm (44% of the storm); water beside the road 1.67 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12) |
| 5 | 0.01 | Hill Street | Leominster | 0.05 m of water at peak; worst hour 86 mm (45% of the storm); water beside the road 4.74 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.79) |
| 6 | 0.01 | Wachusett Street | Leominster | 0.04 m of water at peak; worst hour 65 mm (40% of the storm); water beside the road 1.73 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); cut off from hospitals |
| 7 | 0.00 | Peterson Street | Leominster | 0.04 m of water at peak; worst hour 66 mm (41% of the storm); water beside the road 1.12 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.31); cut off from hospitals |
| 8 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 67 mm (41% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 9 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 1.18 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); cut off from hospitals |
| 10 | 0.00 | Elm Street | Leominster | 0.02 m of water at peak; worst hour 61 mm (40% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.00 | May Street | Leominster | 0.02 m of water at peak; worst hour 63 mm (42% of the storm); water beside the road 1.54 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.15) |
| 12 | 0.00 | Sawmill Road | Leominster | 0.01 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 0.09 m below its crest (design freeboard 0.30 m; P 0.92); cut off from hospitals |
| 13 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 61 mm (39% of the storm); cut off from hospitals |
| 14 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 60 mm (39% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.30); cut off from hospitals |
| 15 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 64 mm (41% of the storm); water beside the road 0.66 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); cut off from hospitals |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
