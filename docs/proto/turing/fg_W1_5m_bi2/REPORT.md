# Road-closure prototype: aug2021_proto_fg_W1_5m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 5 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 3.2 |
| Segments with closure probability >= 50% | 2 (1.3 km) |
| Further segments that may close (stream reaches the road crest) | 57 (26.9 km) |
| Culverts overtopped / surcharged | 4 / 0 of 27 |
| Road segments cut off from hospitals | 160 |
| Worst added trip time to a hospital | 3.9 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 7617 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 84% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.97 | Southbridge Street | Worcester | 0.49 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 4.00 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 15.1 ha) (P 0.17); a culvert within 100 m is overtopped |
| 2 | 0.74 | Scott Street | Worcester | 0.36 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 26 mm (46% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28) |
| 3 | 0.09 | Cambridge Street | Worcester | 0.16 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 13.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 0.16 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.39); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 59.8 ha) (P 0.53) |
| 4 | 0.07 | Canterbury Street | Worcester | 0.15 m of water at peak; worst hour 29 mm (48% of the storm); water beside the road 1.51 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 8.8 ha) (P 0.43) |
| 5 | 0.03 | Gardner Street | Worcester | 0.12 m of water at peak; worst hour 28 mm (48% of the storm); water beside the road 1.55 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.59) |
| 6 | 0.03 | Ellsworth Street | Worcester | 0.12 m of water at peak; worst hour 27 mm (47% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.03 | Dorrance Street | Worcester | 0.12 m of water at peak; worst hour 28 mm (48% of the storm); cut off from hospitals |
| 8 | 0.03 | Southgate Street | Worcester | 0.11 m of water at peak; worst hour 29 mm (48% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 3.1 ha) (P 0.15) |
| 9 | 0.03 | Maywood Street | Worcester | 0.11 m of water at peak; worst hour 28 mm (46% of the storm); water beside the road 3.20 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30) |
| 10 | 0.02 | Tainter Street | Worcester | 0.10 m of water at peak; worst hour 28 mm (47% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.02 | South Cambridge Street | Worcester | 0.09 m of water at peak; worst hour 29 mm (48% of the storm) |
| 12 | 0.02 | South Cambridge Street | Worcester | 0.09 m of water at peak; worst hour 29 mm (48% of the storm) |
| 13 | 0.01 | South Cambridge Street | Worcester | 0.07 m of water at peak; worst hour 29 mm (48% of the storm); water beside the road 0.47 m below its crest (design freeboard 0.30 m; P 0.13) |
| 14 | 0.01 | Birch Street | Worcester | 0.07 m of water at peak; worst hour 28 mm (46% of the storm); water beside the road 2.06 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16) |
| 15 | 0.01 | Riley Street | Worcester | 0.06 m of water at peak; worst hour 28 mm (48% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.63); cut off from hospitals |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
