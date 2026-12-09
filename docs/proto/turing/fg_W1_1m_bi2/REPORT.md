# Road-closure prototype: aug2021_proto_fg_W1_1m_bi2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 1 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 58.5 |
| Segments with closure probability >= 50% | 58 (18.6 km) |
| Further segments that may close (stream reaches the road crest) | 132 (46.2 km) |
| Culverts overtopped / surcharged | 13 / 0 of 27 |
| Road segments cut off from hospitals | 165 |
| Worst added trip time to a hospital | 4.9 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 50768 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 8.8%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 2.00 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 3.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 2.00 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00) |
| 2 | 1.00 | Ramp-Southbridge St Nb To Rt 290 Wb | Worcester | 1.52 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 30 mm (49% of the storm); water beside the road 2.24 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 4.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 3 | 1.00 | Cambridge Street | Worcester | 3.08 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 2.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 3.08 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.48 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 44.5 ha) (P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Southbridge Street | Worcester | 2.31 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 33 mm (50% of the storm); water beside the road 8.52 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 4.47 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Southbridge Street | Worcester | 0.77 m of water at peak; over 30 cm for 16.5 h; 30 cm reached 2.0 h into the storm; worst hour 30 mm (49% of the storm); water beside the road 1.58 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.60 m2/s (small cars unstable from 0.3); runoff beside / along the road at 4.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 6 | 1.00 | Southbridge Street | Worcester | 1.53 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 4.06 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 11.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Quinsigamond Avenue | Worcester | 1.58 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 1.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00); a culvert within 100 m is overtopped |
| 8 | 1.00 | Ramp-Southbridge St Sb To Rt 290 | Worcester | 5.38 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 30 mm (49% of the storm) |
| 9 | 1.00 | Quinsigamond Avenue | Worcester | 0.97 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.97 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00) |
| 10 | 1.00 | Ramp-Southbridge St To Rt 290 | Worcester | 1.52 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 1.5 h into the storm; worst hour 30 mm (49% of the storm) |
| 11 | 1.00 | Quinsigamond Avenue | Worcester | 1.77 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 4.0 h into the storm; worst hour 27 mm (47% of the storm); cut off from hospitals |
| 12 | 1.00 | Quinsigamond Avenue | Worcester | 1.07 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 1.08 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00) |
| 13 | 1.00 | Ashmont Avenue | Worcester | 1.09 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 1.09 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00) |
| 14 | 1.00 | Hammond Street | Worcester | 0.69 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 3.47 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 11.2 ha) (P 1.00) |
| 15 | 1.00 | Endicott Street | Worcester | 0.97 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 27 mm (47% of the storm); water beside the road 0.97 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 44.5 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
