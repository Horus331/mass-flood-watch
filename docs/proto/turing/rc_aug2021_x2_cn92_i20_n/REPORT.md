# Road-closure prototype: aug2021_proto_rc_aug2021_x2_cn92_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 415.1 |
| Segments with closure probability >= 50% | 223 (158.3 km) |
| Further segments that may close (stream reaches the road crest) | 448 (269.7 km) |
| Culverts overtopped / surcharged | 565 / 11 of 10736 |
| Road segments cut off from hospitals | 2295 |
| Worst added trip time to a hospital | 38.0 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 171 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 40% of them, vs 37% of random points (any day).
- Segments flagged impassable are 4.44x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 4 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.5%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.57 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 26 mm (47% of the storm); water beside the road 1.30 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Route 117 | Lancaster | 0.90 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (40% of the storm); culvert (Trib to Still River): headwater 2.91 m vs road crest 2.74 m, 16.8 m3/s |
| 3 | 1.00 | Shrewsbury Street | Worcester | 0.64 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 24 mm (44% of the storm); water beside the road 0.56 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.68 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 24 mm (43% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 60.2 ha) (P 1.00) |
| 5 | 1.00 | Cambridge Street | Worcester | 1.14 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 6 | 1.00 | Southbridge Street | Worcester | 0.71 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.65 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 13.4 ha) (P 1.00) |
| 7 | 1.00 | Gilboa Street | Douglas | 1.20 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 73 mm (67% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 8 | 1.00 | Route 12 | Auburn | 0.68 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 33 mm (48% of the storm) |
| 9 | 1.00 | Auburn Street | Auburn | 0.88 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 30 mm (48% of the storm); water beside the road 0.33 m below its crest (design freeboard 0.30 m; P 0.43) |
| 10 | 1.00 | Linwood Avenue | Northbridge | 0.79 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 60 mm (60% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 12 | Dudley | 0.63 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 6.0 h into the storm; worst hour 39 mm (40% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 12 | 1.00 | Prentice Street | Holliston | 0.67 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 7.0 h into the storm; worst hour 67 mm (67% of the storm); water beside the road 0.39 m below its crest (design freeboard 0.30 m; P 0.26); a culvert within 100 m is overtopped |
| 13 | 1.00 | (unnamed) | Southbridge | 1.44 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 58 mm (65% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | (unnamed) | Holliston | 0.67 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 38 mm (56% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | (unnamed) | Southbridge | 1.64 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 59 mm (66% of the storm); culvert (Unnamed tributary): headwater 3889.04 m vs road crest 0.49 m, 8.1 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
