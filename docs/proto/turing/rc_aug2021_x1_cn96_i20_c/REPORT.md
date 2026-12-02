# Road-closure prototype: aug2021_proto_rc_aug2021_x1_cn96_i20_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 522.5 |
| Segments with closure probability >= 50% | 304 (204.9 km) |
| Further segments that may close (stream reaches the road crest) | 623 (353.3 km) |
| Culverts overtopped / surcharged | 688 / 11 of 10736 |
| Road segments cut off from hospitals | 2745 |
| Worst added trip time to a hospital | 43.4 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 189 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 50% of them, vs 44% of random points (any day).
- Segments flagged impassable are 5.62x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 6 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.69 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 29 mm (47% of the storm); water beside the road 0.57 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Framingham | 1.89 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 26 mm (47% of the storm); water beside the road 1.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 15.3 ha) (P 1.00) |
| 3 | 1.00 | Shrewsbury Street | Worcester | 0.70 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 24 mm (44% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 1.00 | Route 117 | Lancaster | 1.03 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (40% of the storm); culvert (Trib to Still River): headwater 3.24 m vs road crest 2.74 m, 18.2 m3/s |
| 5 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.94 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 24 mm (43% of the storm); water beside the road 1.01 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 60.2 ha) (P 1.00) |
| 6 | 1.00 | Shrewsbury Street | Worcester | 0.80 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 24 mm (44% of the storm); water beside the road 0.72 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 127.8 ha) (P 1.00) |
| 7 | 1.00 | Cambridge Street | Worcester | 1.32 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 8 | 1.00 | Southbridge Street | Worcester | 0.87 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.81 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 13.4 ha) (P 1.00) |
| 9 | 1.00 | Route 131 | Southbridge | 0.65 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 64 mm (68% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Gilboa Street | Douglas | 1.30 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 73 mm (67% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 12 | Auburn | 0.73 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 33 mm (48% of the storm) |
| 12 | 1.00 | Auburn Street | Auburn | 0.95 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.61) |
| 13 | 1.00 | Route 12 | Dudley | 0.78 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 39 mm (40% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36); a culvert within 100 m is overtopped |
| 14 | 1.00 | Linwood Avenue | Northbridge | 0.85 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (60% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 131 | Southbridge | 0.70 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.5 h into the storm; worst hour 69 mm (70% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
