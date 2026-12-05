# Road-closure prototype: aug2021_proto_fg_W1_0p5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 0 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 30.1 |
| Segments with closure probability >= 50% | 24 (9.9 km) |
| Further segments that may close (stream reaches the road crest) | 317 (73.9 km) |
| Culverts overtopped / surcharged | 9 / 0 of 27 |
| Road segments cut off from hospitals | 153 |
| Worst added trip time to a hospital | 4.9 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 20066 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 3.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Southbridge Street | Worcester | 0.65 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 33 mm (50% of the storm); water beside the road 7.67 m above its crest (design freeboard 0.30 m; P 1.00) |
| 2 | 1.00 | Ramp-Southbridge St Sb To Rt 290 | Worcester | 0.72 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 30 mm (49% of the storm) |
| 3 | 0.99 | Canterbury Street | Worcester | 0.55 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 4.0 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 2.13 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 3.6 ha) (P 1.00) |
| 4 | 0.93 | Gardner Street | Worcester | 0.45 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 6.0 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 6.82 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.9 ha) (P 0.99) |
| 5 | 0.93 | Southbridge Street | Worcester | 0.45 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 7.68 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.20 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 10.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 6 | 0.93 | Hammond Street | Worcester | 0.45 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (47% of the storm); water beside the road 9.25 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 10.2 ha) (P 1.00) |
| 7 | 0.85 | Southgate Street | Worcester | 0.41 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 2.14 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 10.2 ha) (P 1.00) |
| 8 | 0.79 | (unnamed) | Worcester | 0.38 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.72 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 43.1 ha) (P 1.00) |
| 9 | 0.76 | Clapp Street | Worcester | 0.37 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.14 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 43.1 ha) (P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.76 | Clapp Street Court | Worcester | 0.37 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 4.21 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 43.1 ha) (P 1.00) |
| 11 | 0.74 | Washburn Street | Worcester | 0.36 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.16 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 0.73 | Cambridge Street | Worcester | 0.36 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 29 mm (48% of the storm); water beside the road 5.06 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 2.83 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.32); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 43.1 ha) (P 1.00); a culvert within 100 m is overtopped |
| 13 | 0.73 | Dorrance Street | Worcester | 0.36 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 1.11 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 0.70 | Riley Street | Worcester | 0.35 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 3.60 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 0.70 | Colton Street | Worcester | 0.35 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (48% of the storm); water beside the road 3.21 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 0.5 ha) (P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
