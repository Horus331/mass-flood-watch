# Road-closure prototype: oct2017cold_proto_colds3v2_oct2017cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-24T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 8,957 |
| Expected closures (sum of probabilities) | 32.8 |
| Segments with closure probability >= 50% | 12 (6.5 km) |
| Further segments that may close (stream reaches the road crest) | 42 (24.1 km) |
| Culverts overtopped / surcharged | 11 / 0 of 1328 |
| Road segments cut off from hospitals | 182 |
| Worst added trip time to a hospital | 5.7 min |
| Heaviest hour of rain | 18.4 mm |
| Flood model run time | 839 s |

## Checks against what happened

- Storm-day flood reports in the area: 6; water >= 10 cm within 100 m of 67% of them, vs 28% of random points (any day).
- Segments flagged impassable are 8.06x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 9; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Cambridge Street | Worcester | 0.67 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 15.5 h into the storm; worst hour 13 mm (29% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | East Park Terrace | Worcester | 0.70 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 14.5 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 1.00) |
| 3 | 0.96 | Shrewsbury Street | Worcester | 0.48 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 16.0 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 0.99) |
| 4 | 0.92 | Coolidge Road | Worcester | 0.44 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 14.5 h into the storm; worst hour 14 mm (27% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 17.7 ha) (P 1.00) |
| 5 | 0.78 | Shrewsbury Street | Worcester | 0.38 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 19.0 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 0.99) |
| 6 | 0.78 | Maybrook Place | Worcester | 0.38 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 17.0 h into the storm; worst hour 14 mm (28% of the storm); water beside the road 0.34 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 61.6 ha) (P 0.94) |
| 7 | 0.77 | Kinnicutt Road | Worcester | 0.38 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 14.5 h into the storm; worst hour 12 mm (24% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 0.77 | Martin Luther King Jr Boulevard | Worcester | 0.37 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 11 mm (26% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.20 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.64); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 11 mm; catchment 60.2 ha) (P 0.77) |
| 9 | 0.76 | Kansas Street | Worcester | 0.37 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 20.0 h into the storm; worst hour 12 mm (27% of the storm); water beside the road 0.15 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 0.76) |
| 10 | 0.71 | Fantasia Drive | Worcester | 0.36 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 19.5 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 0.71) |
| 11 | 0.51 | Wellington Street | Worcester | 0.30 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 15.5 h into the storm; worst hour 13 mm (27% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.1 ha) (P 0.91) |
| 12 | 0.51 | Murray Avenue | Worcester | 0.30 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 15.5 h into the storm; worst hour 13 mm (27% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.1 ha) (P 0.91) |
| 13 | 0.42 | Millbury Street | Grafton | 0.28 m of water at peak; worst hour 12 mm (25% of the storm) |
| 14 | 0.36 | Dewey Street | Worcester | 0.26 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 12.8 ha) (P 0.36) |
| 15 | 0.36 | Parker Street | Worcester | 0.26 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.18 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 12.8 ha) (P 0.36) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
