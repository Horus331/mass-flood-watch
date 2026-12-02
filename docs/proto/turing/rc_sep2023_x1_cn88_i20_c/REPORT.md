# Road-closure prototype: sep2023_proto_rc_sep2023_x1_cn88_i20_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 148.7 |
| Segments with closure probability >= 50% | 48 (39.0 km) |
| Further segments that may close (stream reaches the road crest) | 135 (96.0 km) |
| Culverts overtopped / surcharged | 163 / 3 of 10736 |
| Road segments cut off from hospitals | 585 |
| Worst added trip time to a hospital | 20.0 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 483 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 73% of them, vs 13% of random points (any day).
- Segments flagged impassable are 19.99x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.10 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); culvert (Trib to Still River): headwater 4.50 m vs road crest 2.74 m, 24.6 m3/s |
| 2 | 1.00 | Ash Street | Clinton | 1.44 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 24.5 h into the storm; worst hour 7 mm (30% of the storm); water beside the road 1.23 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 1.00 | Ash Street | Clinton | 1.11 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 28.0 h into the storm; worst hour 7 mm (30% of the storm); water beside the road 1.04 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 1.00 | Houghton Road | Princeton | 0.72 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.0 h into the storm; worst hour 48 mm (50% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.56); a culvert within 100 m is overtopped |
| 5 | 1.00 | Bullard Road | Princeton | 0.65 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.5 h into the storm; worst hour 45 mm (54% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.37); a culvert within 100 m is overtopped |
| 6 | 1.00 | (unnamed) | Spencer | 0.58 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 6.0 h into the storm; worst hour 38 mm (49% of the storm) |
| 7 | 0.99 | Litchfield Street | Leominster | 0.56 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 7.0 h into the storm; worst hour 65 mm (43% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.99 | Hobbs Road | Princeton | 0.55 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 8.0 h into the storm; worst hour 43 mm (31% of the storm); water beside the road 0.23 m below its crest (design freeboard 0.30 m; P 0.69); a culvert within 100 m is overtopped |
| 9 | 0.98 | Lovell Street | Shirley | 0.51 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 40 mm (50% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.98 | Route 140 | Princeton | 0.51 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 8.5 h into the storm; worst hour 42 mm (30% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.97 | Mirick Road | Princeton | 0.49 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 7.5 h into the storm; worst hour 43 mm (28% of the storm); runoff beside / along the road at 0.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); a culvert within 100 m is overtopped |
| 12 | 0.93 | Ball Hill Road | Princeton | 0.45 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 9.5 h into the storm; worst hour 20 mm (42% of the storm) |
| 13 | 0.92 | Gleason Road | Princeton | 0.44 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.5 h into the storm; worst hour 46 mm (35% of the storm); water beside the road 0.92 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.96); a culvert within 100 m is overtopped |
| 14 | 0.89 | Brookline Street | Pepperell | 0.42 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 8.0 h into the storm; worst hour 81 mm (60% of the storm); water beside the road 0.32 m below its crest (design freeboard 0.30 m; P 0.46); culvert (Sucker Brook): headwater 2.29 m vs road crest 1.71 m, 9.1 m3/s |
| 15 | 0.89 | Lawrence Street | Pepperell | 0.42 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 7.5 h into the storm; worst hour 76 mm (61% of the storm); water beside the road 0.45 m below its crest (design freeboard 0.30 m; P 0.16); culvert (Gulf Brook): headwater 3.46 m vs road crest 1.13 m, 9.5 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
