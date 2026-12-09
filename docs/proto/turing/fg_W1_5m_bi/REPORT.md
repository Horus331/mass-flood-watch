# Road-closure prototype: aug2021_proto_fg_W1_5m_bi

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 5 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 656 |
| Expected closures (sum of probabilities) | 6.2 |
| Segments with closure probability >= 50% | 3 (2.7 km) |
| Further segments that may close (stream reaches the road crest) | 97 (37.0 km) |
| Culverts overtopped / surcharged | 7 / 0 of 27 |
| Road segments cut off from hospitals | 157 |
| Worst added trip time to a hospital | 2.9 min |
| Heaviest hour of rain | 33.3 mm |
| Flood model run time | 193 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 90% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.5%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Southbridge Street | Worcester | 0.96 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (34% of the storm); water beside the road 4.01 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 15.1 ha) (P 0.44); a culvert within 100 m is overtopped |
| 2 | 1.00 | Cambridge Street | Worcester | 0.75 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 29 mm (34% of the storm); water beside the road 1.02 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.47); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 59.8 ha) (P 1.00); a culvert within 100 m is overtopped |
| 3 | 0.74 | Scott Street | Worcester | 0.36 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 26 mm (33% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28) |
| 4 | 0.40 | Southgate Street | Worcester | 0.28 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 7.0 h into the storm; worst hour 29 mm (34% of the storm); water beside the road 0.97 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 3.1 ha) (P 0.94) |
| 5 | 0.35 | Kansas Street | Worcester | 0.26 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 28 mm (34% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 59.8 ha) (P 0.98) |
| 6 | 0.30 | Canterbury Street | Worcester | 0.25 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 7.0 h into the storm; worst hour 29 mm (34% of the storm); water beside the road 1.60 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.54); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 8.8 ha) (P 0.68) |
| 7 | 0.25 | Ellsworth Street | Worcester | 0.23 m of water at peak; worst hour 27 mm (34% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 59.8 ha) (P 0.58) |
| 8 | 0.20 | Tainter Street | Worcester | 0.21 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 6.5 h into the storm; worst hour 28 mm (33% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 0.17 | (unnamed) | Worcester | 0.20 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 28 mm (33% of the storm); water beside the road 0.61 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 59.8 ha) (P 1.00) |
| 10 | 0.14 | Gardner Street | Worcester | 0.19 m of water at peak; worst hour 28 mm (33% of the storm); water beside the road 1.62 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.69) |
| 11 | 0.08 | Riley Street | Worcester | 0.16 m of water at peak; worst hour 28 mm (34% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.63); a culvert within 100 m is overtopped |
| 12 | 0.07 | Lawrence Street | Worcester | 0.16 m of water at peak; worst hour 28 mm (34% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.07 | D Street | Worcester | 0.16 m of water at peak; worst hour 28 mm (34% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.07 | Bigelow Street | Worcester | 0.16 m of water at peak; worst hour 27 mm (33% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 59.8 ha) (P 0.58) |
| 15 | 0.07 | Colton Street | Worcester | 0.16 m of water at peak; worst hour 28 mm (34% of the storm); water beside the road 0.25 m below its crest (design freeboard 0.30 m; P 0.64); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
