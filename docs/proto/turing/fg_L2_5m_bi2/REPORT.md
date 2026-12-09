# Road-closure prototype: sep2023_proto_fg_L2_5m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 5 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 21 |
| Expected closures (sum of probabilities) | 1.0 |
| Segments with closure probability >= 50% | 1 (1.0 km) |
| Further segments that may close (stream reaches the road crest) | 9 (7.4 km) |
| Culverts overtopped / surcharged | 0 / 0 of 3 |
| Road segments cut off from hospitals | 6 |
| Worst added trip time to a hospital | 4.5 min |
| Heaviest hour of rain | 85.8 mm |
| Flood model run time | 1465 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Wachusett Street | Leominster | 0.73 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 5.5 h into the storm; worst hour 74 mm (43% of the storm); water beside the road 0.48 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); culvert (Fall Brook): headwater 42.09 m vs road crest 1.83 m, 11.7 m3/s |
| 2 | 0.01 | Hill Street | Leominster | 0.05 m of water at peak; worst hour 86 mm (45% of the storm); runoff beside / along the road at 2.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.83) |
| 3 | 0.00 | Wachusett Street | Leominster | 0.04 m of water at peak; worst hour 76 mm (44% of the storm); water beside the road 0.48 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30) |
| 4 | 0.00 | (unnamed) | Leominster | 0.03 m of water at peak; worst hour 67 mm (41% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); cut off from hospitals |
| 5 | 0.00 | May Street | Leominster | 0.03 m of water at peak; worst hour 62 mm (42% of the storm); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27) |
| 6 | 0.00 | Wachusett Street | Leominster | 0.02 m of water at peak; worst hour 65 mm (40% of the storm); water beside the road 0.74 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22) |
| 7 | 0.00 | (unnamed) | Leominster | 0.02 m of water at peak; worst hour 64 mm (41% of the storm); cut off from hospitals |
| 8 | 0.00 | May Street | Leominster | 0.02 m of water at peak; worst hour 72 mm (44% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.00 | Elm Street | Leominster | 0.02 m of water at peak; worst hour 61 mm (40% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.00 | (unnamed) | Leominster | 0.02 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 1.13 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.47); cut off from hospitals |
| 11 | 0.00 | Peterson Street | Leominster | 0.02 m of water at peak; worst hour 66 mm (41% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); cut off from hospitals |
| 12 | 0.00 | Sawmill Road | Leominster | 0.01 m of water at peak; worst hour 59 mm (40% of the storm); water beside the road 0.11 m below its crest (design freeboard 0.30 m; P 0.90); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.37); cut off from hospitals |
| 13 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 61 mm (39% of the storm) |
| 14 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 58 mm (39% of the storm); cut off from hospitals |
| 15 | 0.00 | (unnamed) | Leominster | 0.01 m of water at peak; worst hour 60 mm (39% of the storm); water beside the road 0.38 m below its crest (design freeboard 0.30 m; P 0.31); runoff beside / along the road at 1.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.59) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
