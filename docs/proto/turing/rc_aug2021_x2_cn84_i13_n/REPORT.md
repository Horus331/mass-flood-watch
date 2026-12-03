# Road-closure prototype: aug2021_proto_rc_aug2021_x2_cn84_i13_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 139.7 |
| Segments with closure probability >= 50% | 47 (34.4 km) |
| Further segments that may close (stream reaches the road crest) | 100 (70.8 km) |
| Culverts overtopped / surcharged | 152 / 6 of 10736 |
| Road segments cut off from hospitals | 558 |
| Worst added trip time to a hospital | 28.2 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 170 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 30% of them, vs 12% of random points (any day).
- Segments flagged impassable are 6.95x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Southbridge | 1.30 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 58 mm (65% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | (unnamed) | Southbridge | 1.43 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 59 mm (66% of the storm); culvert (Unnamed tributary): headwater 1093.12 m vs road crest 0.49 m, 4.3 m3/s |
| 3 | 1.00 | Village Drive | Southbridge | 0.69 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 62 mm (67% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.99 | Route 131 | Southbridge | 0.55 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 64 mm (68% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.99 | Village Drive | Southbridge | 0.54 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 64 mm (68% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.98 | Cisco Street | Southbridge | 0.51 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (70% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.97 | Route 117 | Lancaster | 0.50 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (40% of the storm) |
| 8 | 0.96 | East Park Terrace | Worcester | 0.48 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 23 mm (44% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 127.8 ha) (P 0.96) |
| 9 | 0.95 | (unnamed) | Southbridge | 0.47 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 5.0 h into the storm; worst hour 66 mm (68% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.59); culvert (Unnamed Tributary): headwater 19.58 m vs road crest 1.37 m, 5.8 m3/s |
| 10 | 0.95 | Ashland Avenue | Southbridge | 0.46 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 68 mm (69% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.95 | Mashapaug Road | Sturbridge | 0.46 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 6.0 h into the storm; worst hour 42 mm (56% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.93 | Mason Road Extension | Dudley | 0.45 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 5.0 h into the storm; worst hour 58 mm (62% of the storm); water beside the road 0.08 m below its crest (design freeboard 0.30 m; P 0.93); a culvert within 100 m is overtopped |
| 13 | 0.92 | (unnamed) | Southbridge | 0.44 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 5.5 h into the storm; worst hour 66 mm (69% of the storm); water beside the road 0.13 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |
| 14 | 0.92 | Dresser Hill Road | Southbridge | 0.44 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 5.5 h into the storm; worst hour 65 mm (69% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.61); fast water: depth x speed 0.57 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.81); a culvert within 100 m is overtopped |
| 15 | 0.92 | Elm Street | Southbridge | 0.44 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (69% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.18); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
