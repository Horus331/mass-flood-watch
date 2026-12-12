# Road-closure prototype: oct2017cold_proto_colds2v2_oct2017cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-24T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 8,957 |
| Expected closures (sum of probabilities) | 93.7 |
| Segments with closure probability >= 50% | 47 (29.1 km) |
| Further segments that may close (stream reaches the road crest) | 126 (61.1 km) |
| Culverts overtopped / surcharged | 103 / 0 of 1328 |
| Road segments cut off from hospitals | 493 |
| Worst added trip time to a hospital | 18.3 min |
| Heaviest hour of rain | 18.4 mm |
| Flood model run time | 1045 s |

## Checks against what happened

- Storm-day flood reports in the area: 6; water >= 10 cm within 100 m of 83% of them, vs 55% of random points (any day).
- Segments flagged impassable are 2.27x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 9; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.5%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 0.72 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 16.0 h into the storm; worst hour 12 mm (27% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.71 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 11.0 h into the storm; worst hour 11 mm (26% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 11 mm; catchment 60.2 ha) (P 1.00) |
| 3 | 1.00 | Shrewsbury Street | Worcester | 0.70 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 1.00 | Cambridge Street | Worcester | 1.35 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 13 mm (29% of the storm); water beside the road 1.20 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 1.00) |
| 5 | 1.00 | Southbridge Street | Worcester | 0.91 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 14.5 h into the storm; worst hour 13 mm (28% of the storm); water beside the road 0.85 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 13 mm; catchment 13.4 ha) (P 1.00) |
| 6 | 1.00 | Millbury Street | Grafton | 0.64 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 9.5 h into the storm; worst hour 12 mm (25% of the storm) |
| 7 | 1.00 | East Park Terrace | Worcester | 0.92 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 10.5 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.82 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 1.00) |
| 8 | 1.00 | Coolidge Road | Worcester | 0.70 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 14 mm (27% of the storm); water beside the road 0.66 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.29 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.19); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 17.7 ha) (P 1.00) |
| 9 | 1.00 | Kansas Street | Worcester | 1.05 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 14.5 h into the storm; worst hour 12 mm (27% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 1.00) |
| 10 | 1.00 | Shrewsbury Street | Worcester | 0.60 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 1.00) |
| 11 | 1.00 | Auburn Street | Auburn | 0.61 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 10.0 h into the storm; worst hour 15 mm (29% of the storm) |
| 12 | 1.00 | Maybrook Place | Worcester | 0.58 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 14 mm (28% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 61.6 ha) (P 1.00) |
| 13 | 1.00 | Ramp-Rt 395 Sb To Depot Rd | Oxford | 0.57 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 9.5 h into the storm; worst hour 18 mm (33% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Kinnicutt Road | Worcester | 0.57 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 10.5 h into the storm; worst hour 12 mm (24% of the storm); water beside the road 0.77 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3) |
| 15 | 1.00 | Fantasia Drive | Worcester | 0.58 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 10 mm (25% of the storm); water beside the road 0.51 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
