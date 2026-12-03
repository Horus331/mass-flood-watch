# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn80_i13_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 172.7 |
| Segments with closure probability >= 50% | 72 (56.7 km) |
| Further segments that may close (stream reaches the road crest) | 136 (99.5 km) |
| Culverts overtopped / surcharged | 212 / 5 of 10736 |
| Road segments cut off from hospitals | 712 |
| Worst added trip time to a hospital | 25.5 min |
| Heaviest hour of rain | 89.3 mm |
| Flood model run time | 353 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 46% of them, vs 14% of random points (any day).
- Segments flagged impassable are 6.64x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.22 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (44% of the storm); culvert (Trib to Still River): headwater 5.58 m vs road crest 2.74 m, 29.1 m3/s |
| 2 | 1.00 | Route 140 | Princeton | 0.67 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 9.0 h into the storm; worst hour 42 mm (27% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | (unnamed) | Spencer | 0.66 m of water at peak; over 30 cm for 26.5 h; 30 cm reached 6.0 h into the storm; worst hour 38 mm (48% of the storm) |
| 4 | 1.00 | Lovell Street | Shirley | 0.70 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 18.5 h into the storm; worst hour 18 mm (35% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Hospital Road | Shirley | 0.68 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 18 mm (34% of the storm) |
| 6 | 1.00 | Ash Street | Clinton | 1.50 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 22.5 h into the storm; worst hour 7 mm (27% of the storm); water beside the road 1.29 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 1.00 | Ash Street | Clinton | 1.17 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 25.5 h into the storm; worst hour 7 mm (26% of the storm); water beside the road 1.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 1.00 | (unnamed) | Dunstable | 0.65 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 44 mm (38% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Greenland Road | Sterling | 0.82 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 12.0 h into the storm; worst hour 20 mm (46% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); culvert (Unk trib): headwater 60.90 m vs road crest 1.22 m, 12.1 m3/s |
| 10 | 1.00 | Hobbs Road | Princeton | 0.69 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 43 mm (27% of the storm); water beside the road 0.14 m below its crest (design freeboard 0.30 m; P 0.86); a culvert within 100 m is overtopped |
| 11 | 1.00 | Houghton Road | Princeton | 0.80 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 8.5 h into the storm; worst hour 48 mm (48% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.69); a culvert within 100 m is overtopped |
| 12 | 1.00 | Bullard Road | Princeton | 0.74 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 9.0 h into the storm; worst hour 45 mm (52% of the storm); water beside the road 0.25 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.54); a culvert within 100 m is overtopped |
| 13 | 1.00 | Ball Hill Road | Princeton | 0.61 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 10.0 h into the storm; worst hour 20 mm (44% of the storm) |
| 14 | 1.00 | Litchfield Street | Leominster | 0.58 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 8.0 h into the storm; worst hour 65 mm (36% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 12 | West Boylston | 0.57 m of water at peak; over 30 cm for 20.5 h; 30 cm reached 16.0 h into the storm; worst hour 11 mm (34% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
