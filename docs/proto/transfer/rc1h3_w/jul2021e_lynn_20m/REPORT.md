# Road-closure prototype: jul2021e_transfer_jul2021e_lynn_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2021-07-01T23:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 37,322 |
| Expected closures (sum of probabilities) | 205.1 |
| Segments with closure probability >= 50% | 75 (13.3 km) |
| Further segments that may close (stream reaches the road crest) | 506 (67.4 km) |
| Culverts overtopped / surcharged | 18 / 1 of 421 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 28.3 mm |
| Flood model run time | 1697 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 28 | Somerville | 0.79 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 20 mm (29% of the storm); water beside the road 0.42 m below its crest (design freeboard 0.30 m; P 0.21); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.40); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 72.9 ha) (P 1.00) |
| 2 | 1.00 | Route 99 | Boston | 1.57 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 21 mm (30% of the storm); water beside the road 0.18 m below its crest (design freeboard 0.30 m; P 0.79); runoff beside / along the road at 2.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 4.1 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 21 mm; catchment 13.2 ha) (P 1.00) |
| 3 | 1.00 | Route 99 | Boston | 0.86 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 21 mm (31% of the storm); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.35); road sag 3.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 21 mm; catchment 16.2 ha) (P 1.00) |
| 4 | 1.00 | Highland Avenue | Winchester | 1.36 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 11 mm (22% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Medford Street | Somerville | 0.64 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 21 mm (29% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 48.7 ha) (P 1.00) |
| 6 | 1.00 | Rutherford Avenue | Boston | 1.57 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 21 mm (30% of the storm); water beside the road 0.18 m below its crest (design freeboard 0.30 m; P 0.79); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 4.3 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 21 mm; catchment 13.2 ha) (P 1.00) |
| 7 | 1.00 | Airport Road - Arrivals Level | Boston | 0.82 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 19 mm (26% of the storm); runoff beside / along the road at 2.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.72); road sag 7.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 10.6 ha) (P 1.00) |
| 8 | 1.00 | Airport Road - Departures Level | Boston | 0.82 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 19 mm (26% of the storm); runoff beside / along the road at 2.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.72); road sag 7.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 10.6 ha) (P 1.00) |
| 9 | 1.00 | (unnamed) | Boston | 1.07 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 18 mm (26% of the storm); runoff beside / along the road at 1.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.59); road sag 3.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 18 mm; catchment 5.0 ha) (P 1.00) |
| 10 | 1.00 | (unnamed) | Boston | 1.07 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 18 mm (26% of the storm); runoff beside / along the road at 1.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.59); road sag 3.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 18 mm; catchment 5.0 ha) (P 1.00) |
| 11 | 1.00 | Ramp | Boston | 0.87 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 19 mm (28% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 2.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.81) |
| 12 | 1.00 | Ramp | Boston | 0.87 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 19 mm (28% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 2.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.81); road sag 6.5 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 19 mm; catchment 168.0 ha) (P 1.00) |
| 13 | 1.00 | Route 28 | Somerville | 0.62 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 8.0 h into the storm; worst hour 21 mm (29% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.14); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 72.9 ha) (P 1.00) |
| 14 | 1.00 | Brookline Street | Lynn | 0.56 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 22 mm (35% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 32.8 ha) (P 1.00) |
| 15 | 0.99 | Ramp | Boston | 0.55 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 17 mm (25% of the storm); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.90); road sag 4.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 17 mm; catchment 2.8 ha) (P 0.99) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
