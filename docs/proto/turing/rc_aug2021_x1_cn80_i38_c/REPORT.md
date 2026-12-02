# Road-closure prototype: aug2021_proto_rc_aug2021_x1_cn80_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 182.2 |
| Segments with closure probability >= 50% | 57 (44.1 km) |
| Further segments that may close (stream reaches the road crest) | 205 (129.7 km) |
| Culverts overtopped / surcharged | 260 / 8 of 10736 |
| Road segments cut off from hospitals | 1018 |
| Worst added trip time to a hospital | 40.4 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 231 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 30% of them, vs 25% of random points (any day).
- Segments flagged impassable are 1.37x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 0.89 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Gilboa Street | Douglas | 0.82 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (67% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 3 | 1.00 | (unnamed) | Southbridge | 1.10 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 5.5 h into the storm; worst hour 59 mm (61% of the storm); culvert (Unnamed tributary): headwater 43.70 m vs road crest 0.49 m, 0.9 m3/s |
| 4 | 1.00 | Rogerson Crossing | Uxbridge | 0.83 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 0.5 h into the storm; worst hour 20 mm (34% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Richard Road | Holliston | 0.61 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 7.5 h into the storm; worst hour 72 mm (68% of the storm); water beside the road 0.47 m below its crest (design freeboard 0.30 m; P 0.14); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 117 | Lancaster | 0.59 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (38% of the storm); culvert (Trib to Still River): headwater 2.16 m vs road crest 2.74 m, 11.6 m3/s |
| 7 | 0.99 | Cambridge Street | Worcester | 0.56 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 29 mm (44% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 0.99) |
| 8 | 0.99 | East Park Terrace | Worcester | 0.56 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 23 mm (39% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 127.8 ha) (P 0.99) |
| 9 | 0.99 | Ash Street | Clinton | 0.55 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 16.0 h into the storm; worst hour 23 mm (41% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.99 | Auburn Street | Auburn | 0.53 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.0 h into the storm; worst hour 30 mm (45% of the storm) |
| 11 | 0.98 | (unnamed) | Holliston | 0.52 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.5 h into the storm; worst hour 40 mm (61% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.97 | Village Drive | Southbridge | 0.49 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 62 mm (63% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.97 | Linwood Avenue | Northbridge | 0.49 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 7.5 h into the storm; worst hour 60 mm (59% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.95 | Sycamore Street | Millbury | 0.46 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 6.0 h into the storm; worst hour 50 mm (51% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.94 | Prentice Street | Holliston | 0.46 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 7.5 h into the storm; worst hour 67 mm (66% of the storm); water beside the road 0.43 m below its crest (design freeboard 0.30 m; P 0.19); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
