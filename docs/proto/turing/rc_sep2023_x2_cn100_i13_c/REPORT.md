# Road-closure prototype: sep2023_proto_rc_sep2023_x2_cn100_i13_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 681.6 |
| Segments with closure probability >= 50% | 457 (325.9 km) |
| Further segments that may close (stream reaches the road crest) | 815 (500.6 km) |
| Culverts overtopped / surcharged | 837 / 16 of 10736 |
| Road segments cut off from hospitals | 4052 |
| Worst added trip time to a hospital | 47.8 min |
| Heaviest hour of rain | 102.0 mm |
| Flood model run time | 338 s |

## Checks against what happened

- Storm-day flood reports in the area: 11; water >= 10 cm within 100 m of 91% of them, vs 42% of random points (any day).
- Segments flagged impassable are 6.41x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 8 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.71 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 22.0 h into the storm; worst hour 6 mm (26% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 6 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Framingham | 0.75 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 23.0 h into the storm; worst hour 4 mm (30% of the storm); water beside the road 0.48 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 4 mm; catchment 15.3 ha) (P 1.00) |
| 3 | 1.00 | Route 2 | Harvard | 1.22 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 29 mm (43% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 2 | Harvard | 1.22 m of water at peak; over 30 cm for 17.5 h; 30 cm reached 19.0 h into the storm; worst hour 33 mm (46% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | (unnamed) | Leominster | 1.46 m of water at peak; over 30 cm for 31.5 h; 30 cm reached 5.0 h into the storm; worst hour 84 mm (45% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.95 m of water at peak; over 30 cm for 27.5 h; 30 cm reached 9.0 h into the storm; worst hour 10 mm (33% of the storm); water beside the road 1.03 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 60.2 ha) (P 1.00) |
| 7 | 1.00 | Route 117 | Lancaster | 1.87 m of water at peak; over 30 cm for 36.0 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (47% of the storm); water beside the road 0.29 m below its crest (design freeboard 0.30 m; P 0.53); culvert (Trib to Still River): headwater 27.54 m vs road crest 2.74 m, 75.4 m3/s |
| 8 | 1.00 | Shrewsbury Street | Worcester | 0.76 m of water at peak; over 30 cm for 22.5 h; 30 cm reached 14.0 h into the storm; worst hour 8 mm (28% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 9 | 1.00 | Shrewsbury Street | Worcester | 0.87 m of water at peak; over 30 cm for 24.5 h; 30 cm reached 12.0 h into the storm; worst hour 8 mm (28% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 10 | 1.00 | Stafford Street | Worcester | 0.68 m of water at peak; over 30 cm for 26.5 h; 30 cm reached 10.0 h into the storm; worst hour 6 mm (24% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Cambridge Street | Worcester | 1.34 m of water at peak; over 30 cm for 23.5 h; 30 cm reached 13.0 h into the storm; worst hour 6 mm (27% of the storm); water beside the road 1.19 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 6 mm; catchment 77.2 ha) (P 1.00) |
| 12 | 1.00 | John Fitch Highway | Fitchburg | 0.75 m of water at peak; over 30 cm for 22.0 h; 30 cm reached 6.5 h into the storm; worst hour 26 mm (31% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11) |
| 13 | 1.00 | Route 12 | West Boylston | 0.73 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 12.5 h into the storm; worst hour 11 mm (37% of the storm); water beside the road 0.76 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.27 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.58) |
| 14 | 1.00 | Southbridge Street | Worcester | 0.86 m of water at peak; over 30 cm for 15.5 h; 30 cm reached 21.0 h into the storm; worst hour 8 mm (29% of the storm); water beside the road 0.80 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 6 mm; catchment 13.4 ha) (P 1.00) |
| 15 | 1.00 | Depot Street | Fitchburg | 1.60 m of water at peak; over 30 cm for 34.5 h; 30 cm reached 0.5 h into the storm; worst hour 31 mm (31% of the storm); water beside the road 1.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.23); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
