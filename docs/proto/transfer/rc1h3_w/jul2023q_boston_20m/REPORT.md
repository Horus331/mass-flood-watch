# Road-closure prototype: jul2023q_transfer_jul2023q_boston_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-29T10:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 49,914 |
| Expected closures (sum of probabilities) | 296.3 |
| Segments with closure probability >= 50% | 143 (27.9 km) |
| Further segments that may close (stream reaches the road crest) | 622 (87.5 km) |
| Culverts overtopped / surcharged | 53 / 0 of 448 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 45.9 mm |
| Flood model run time | 1264 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | I-93 | Boston | 0.64 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 14.5 h into the storm; worst hour 42 mm (51% of the storm); water beside the road 0.64 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 42 mm; catchment 44.6 ha) (P 1.00) |
| 2 | 1.00 | Route 99 | Boston | 1.16 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 18 mm (32% of the storm); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36); road sag 4.1 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 18 mm; catchment 13.2 ha) (P 1.00) |
| 3 | 1.00 | Clinton Road | Brookline | 1.06 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 28 mm (34% of the storm); water beside the road 1.02 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.45); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 102.5 ha) (P 1.00) |
| 4 | 1.00 | Ramp | Boston | 0.90 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 40 mm (53% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.74); road sag 4.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 39 mm; catchment 2.8 ha) (P 1.00) |
| 5 | 1.00 | Ramp | Boston | 0.90 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 39 mm (53% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.74); road sag 4.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 39 mm; catchment 2.8 ha) (P 1.00) |
| 6 | 1.00 | Quincy Street | Boston | 0.80 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 28 mm (39% of the storm); water beside the road 0.70 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.62); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 45.8 ha) (P 1.00) |
| 7 | 1.00 | Quincy Street | Boston | 0.69 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 30 mm (40% of the storm); water beside the road 0.56 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 30 mm; catchment 45.8 ha) (P 1.00) |
| 8 | 1.00 | Quincy Street | Boston | 0.69 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 30 mm (40% of the storm) |
| 9 | 1.00 | White Place | Brookline | 0.66 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 31 mm (37% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.23 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.47); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 30 mm; catchment 16.6 ha) (P 1.00) |
| 10 | 1.00 | Quincy Street | Boston | 0.65 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 30 mm (41% of the storm); water beside the road 0.46 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.23); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 30 mm; catchment 45.8 ha) (P 1.00) |
| 11 | 1.00 | Ramp | Boston | 2.31 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 43 mm (56% of the storm); water beside the road 1.47 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 6.2 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 42 mm; catchment 281.0 ha) (P 1.00) |
| 12 | 1.00 | Ramp | Boston | 2.31 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 43 mm (56% of the storm); water beside the road 1.47 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.24 m2/s (small cars unstable from 0.3); runoff beside / along the road at 3.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 6.5 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 42 mm; catchment 281.0 ha) (P 1.00) |
| 13 | 1.00 | Riverway | Boston | 0.96 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 35 mm (38% of the storm) |
| 14 | 1.00 | Riverway | Boston | 0.96 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 35 mm (38% of the storm) |
| 15 | 1.00 | Brookline Avenue | Boston | 0.92 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 35 mm (39% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
