# Road-closure prototype: dec2026_28_proto_d10_dec2026_28_wetloss

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2026-12-27T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 605.9 |
| Segments with closure probability >= 50% | 384 (299.0 km) |
| Further segments that may close (stream reaches the road crest) | 263 (159.1 km) |
| Culverts overtopped / surcharged | 951 / 15 of 10736 |
| Road segments cut off from hospitals | 3476 |
| Worst added trip time to a hospital | 55.2 min |
| Heaviest hour of rain | 23.8 mm |
| Flood model run time | 2823 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 48% of random points (any day).
- MassDOT repeating flood sites in the area: 30; 8 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 2.00 m of water at peak; over 30 cm for 34.9 h; 30 cm reached 25.2 h into the storm; worst hour 12 mm (12% of the storm); water beside the road 1.74 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.19); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Worcester | 0.74 m of water at peak; over 30 cm for 18.2 h; 30 cm reached 32.1 h into the storm; worst hour 9 mm (13% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.35); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 9 mm; catchment 77.2 ha) (P 1.00) |
| 3 | 1.00 | Route 2 | Harvard | 1.02 m of water at peak; over 30 cm for 15.8 h; 30 cm reached 44.2 h into the storm; worst hour 9 mm (12% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 2 | Harvard | 1.02 m of water at peak; over 30 cm for 15.8 h; 30 cm reached 44.2 h into the storm; worst hour 9 mm (12% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Shrewsbury Street | Worcester | 0.76 m of water at peak; over 30 cm for 32.5 h; 30 cm reached 27.6 h into the storm; worst hour 8 mm (12% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 6 | 1.00 | Shrewsbury Street | Worcester | 0.86 m of water at peak; over 30 cm for 33.3 h; 30 cm reached 26.8 h into the storm; worst hour 8 mm (12% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 7 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.89 m of water at peak; over 30 cm for 33.4 h; 30 cm reached 26.7 h into the storm; worst hour 8 mm (13% of the storm); water beside the road 0.81 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 60.2 ha) (P 1.00) |
| 8 | 1.00 | Route 117 | Lancaster | 2.29 m of water at peak; over 30 cm for 33.9 h; 30 cm reached 26.2 h into the storm; worst hour 10 mm (13% of the storm); culvert (Trib to Still River): headwater 16.56 m vs road crest 2.74 m, 57.1 m3/s |
| 9 | 1.00 | Cambridge Street | Worcester | 1.29 m of water at peak; over 30 cm for 32.4 h; 30 cm reached 27.7 h into the storm; worst hour 9 mm (13% of the storm); water beside the road 1.23 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 9 mm; catchment 77.2 ha) (P 1.00) |
| 10 | 1.00 | Southbridge Street | Worcester | 0.90 m of water at peak; over 30 cm for 26.1 h; 30 cm reached 30.8 h into the storm; worst hour 9 mm (13% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 13.4 ha) (P 1.00) |
| 11 | 1.00 | Gilboa Street | Douglas | 0.86 m of water at peak; over 30 cm for 33.7 h; 30 cm reached 26.4 h into the storm; worst hour 10 mm (13% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Main Street | Ashland | 0.94 m of water at peak; over 30 cm for 32.2 h; 30 cm reached 27.9 h into the storm; worst hour 11 mm (12% of the storm); a culvert within 100 m is overtopped |
| 13 | 1.00 | John Fitch Highway | Fitchburg | 0.74 m of water at peak; over 30 cm for 23.0 h; 30 cm reached 28.3 h into the storm; worst hour 8 mm (11% of the storm) |
| 14 | 1.00 | Central Street | Acton | 0.72 m of water at peak; over 30 cm for 30.1 h; 30 cm reached 30.0 h into the storm; worst hour 9 mm (12% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 12 | West Boylston | 0.76 m of water at peak; over 30 cm for 26.8 h; 30 cm reached 33.3 h into the storm; worst hour 9 mm (12% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.28 m2/s (small cars unstable from 0.3) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
