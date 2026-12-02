# Road-closure prototype: aug2021_proto_rc_aug2021_x1_cn100_i38_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 522.5 |
| Segments with closure probability >= 50% | 313 (215.1 km) |
| Further segments that may close (stream reaches the road crest) | 585 (336.8 km) |
| Culverts overtopped / surcharged | 722 / 18 of 10736 |
| Road segments cut off from hospitals | 2790 |
| Worst added trip time to a hospital | 44.4 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 184 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 50% of them, vs 40% of random points (any day).
- Segments flagged impassable are 5.04x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 4 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.68 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 7.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.56 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Framingham | 1.73 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 26 mm (48% of the storm); water beside the road 1.46 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 15.3 ha) (P 1.00) |
| 3 | 1.00 | Shrewsbury Street | Worcester | 0.67 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 24 mm (45% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 1.00 | Route 117 | Lancaster | 0.86 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (40% of the storm); culvert (Trib to Still River): headwater 3.10 m vs road crest 2.74 m, 17.6 m3/s |
| 5 | 1.00 | Shrewsbury Street | Worcester | 0.77 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 24 mm (45% of the storm); water beside the road 0.69 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 127.8 ha) (P 1.00) |
| 6 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.89 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 24 mm (44% of the storm); water beside the road 0.96 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 60.2 ha) (P 1.00) |
| 7 | 1.00 | Southbridge Street | Worcester | 0.87 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (49% of the storm); water beside the road 0.81 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 13.4 ha) (P 1.00) |
| 8 | 1.00 | Cambridge Street | Worcester | 1.31 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 29 mm (50% of the storm); water beside the road 1.16 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 9 | 1.00 | Route 131 | Southbridge | 0.66 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 64 mm (71% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 16 | Hopedale | 0.64 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 20 mm (41% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Gilboa Street | Douglas | 1.26 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (69% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 12 | 1.00 | Route 12 | Auburn | 0.74 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 33 mm (50% of the storm) |
| 13 | 1.00 | Auburn Street | Auburn | 0.96 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 30 mm (50% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.64) |
| 14 | 1.00 | Linwood Avenue | Northbridge | 0.88 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (61% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Francis J. Mcgrath Boulevard | Worcester | 0.63 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 6.0 h into the storm; worst hour 27 mm (48% of the storm); water beside the road 0.51 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.23); road sag 2.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 9.4 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
