# Road-closure prototype: aug2021_proto_rc_aug2021_x2_cn80_i38_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 184.5 |
| Segments with closure probability >= 50% | 63 (47.8 km) |
| Further segments that may close (stream reaches the road crest) | 183 (118.8 km) |
| Culverts overtopped / surcharged | 255 / 8 of 10736 |
| Road segments cut off from hospitals | 905 |
| Worst added trip time to a hospital | 39.1 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 185 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 30% of them, vs 19% of random points (any day).
- Segments flagged impassable are 1.44x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Gilboa Street | Douglas | 0.82 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (67% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 2 | 1.00 | (unnamed) | Southbridge | 1.05 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 58 mm (61% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | (unnamed) | Southbridge | 1.05 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 5.5 h into the storm; worst hour 59 mm (61% of the storm); culvert (Unnamed tributary): headwater 35.98 m vs road crest 0.49 m, 0.8 m3/s |
| 4 | 1.00 | Rogerson Crossing | Uxbridge | 0.85 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 0.5 h into the storm; worst hour 20 mm (34% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 117 | Lancaster | 0.59 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (38% of the storm); culvert (Trib to Still River): headwater 2.19 m vs road crest 2.74 m, 11.8 m3/s |
| 6 | 1.00 | Cambridge Street | Worcester | 0.58 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 29 mm (44% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 7 | 0.99 | Auburn Street | Auburn | 0.55 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.5 h into the storm; worst hour 30 mm (45% of the storm) |
| 8 | 0.99 | Chasm Loop Trail | Sutton | 0.55 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 64 mm (68% of the storm); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 63 mm; catchment 2.0 ha) (P 0.93) |
| 9 | 0.99 | Richard Road | Holliston | 0.53 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 8.0 h into the storm; worst hour 72 mm (68% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.98 | (unnamed) | Holliston | 0.51 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.5 h into the storm; worst hour 40 mm (61% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.98 | Linwood Avenue | Northbridge | 0.50 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 60 mm (59% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.98 | East Park Terrace | Worcester | 0.50 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 23 mm (39% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 127.8 ha) (P 0.98) |
| 13 | 0.98 | Ash Street | Clinton | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 23 mm (41% of the storm); water beside the road 0.28 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.94 | Prentice Street | Holliston | 0.45 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 7.5 h into the storm; worst hour 67 mm (66% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.14); a culvert within 100 m is overtopped |
| 15 | 0.93 | (unnamed) | Holliston | 0.45 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 8.0 h into the storm; worst hour 55 mm (66% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
