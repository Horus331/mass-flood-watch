# Road-closure prototype: aug2021_proto_fg_W1_2m_bldc

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 2 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 27.2 |
| Segments with closure probability >= 50% | 24 (9.4 km) |
| Further segments that may close (stream reaches the road crest) | 123 (46.1 km) |
| Culverts overtopped / surcharged | 12 / 0 of 27 |
| Road segments cut off from hospitals | 172 |
| Worst added trip time to a hospital | 3.6 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 7988 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 3.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.87 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 2 | 1.00 | Ramp-Southbridge St Nb To Rt 290 Wb | Worcester | 0.66 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 6.5 h into the storm; worst hour 30 mm (49% of the storm); water beside the road 1.24 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.58 m2/s (small cars unstable from 0.3); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99) |
| 3 | 1.00 | Cambridge Street | Worcester | 1.75 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 1.75 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Southbridge Street | Worcester | 1.60 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 33 mm (50% of the storm); water beside the road 7.17 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 2.50 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Ramp-Southbridge St Sb To Rt 290 | Worcester | 5.82 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 30 mm (49% of the storm) |
| 6 | 1.00 | Ramp-Southbridge St To Rt 290 | Worcester | 0.66 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 6.5 h into the storm; worst hour 30 mm (49% of the storm) |
| 7 | 1.00 | (unnamed) | Worcester | 0.76 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.76 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 8 | 1.00 | Crompton Street | Worcester | 0.93 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 30 mm (49% of the storm); water beside the road 1.83 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.81 m2/s (small cars unstable from 0.3); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | D Street | Worcester | 1.30 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 1.00 | Colton Street | Worcester | 1.30 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.8 ha) (P 0.17); a culvert within 100 m is overtopped |
| 11 | 1.00 | Riley Street | Worcester | 1.26 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 1.00 | Riley Street | Worcester | 0.64 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 0.65 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 1.00 | Kansas Street | Worcester | 0.99 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.06 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |
| 14 | 1.00 | Quinsigamond Avenue | Worcester | 0.57 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 27 mm (47% of the storm) |
| 15 | 0.99 | Cambridge Place | Worcester | 0.54 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 49.8 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
