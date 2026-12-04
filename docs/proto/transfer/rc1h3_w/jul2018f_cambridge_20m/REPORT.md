# Road-closure prototype: jul2018f_transfer_jul2018f_cambridge_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-07-17T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 41,705 |
| Expected closures (sum of probabilities) | 80.5 |
| Segments with closure probability >= 50% | 4 (1.0 km) |
| Further segments that may close (stream reaches the road crest) | 73 (8.8 km) |
| Culverts overtopped / surcharged | 4 / 0 of 272 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 26.2 mm |
| Flood model run time | 1425 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.91 | Route 99 | Boston | 0.43 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 17.5 h into the storm; worst hour 13 mm (29% of the storm); road sag 4.3 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 13 mm; catchment 13.2 ha) (P 0.91) |
| 2 | 0.91 | Rutherford Avenue | Boston | 0.43 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 17.5 h into the storm; worst hour 13 mm (29% of the storm); road sag 4.3 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 13 mm; catchment 13.2 ha) (P 0.91) |
| 3 | 0.81 | Clinton Road | Brookline | 0.39 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 12 mm (31% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 102.5 ha) (P 0.99) |
| 4 | 0.69 | Mill Street | Arlington | 0.35 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 15 mm (34% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.36 | Route 28 | Somerville | 0.26 m of water at peak; worst hour 11 mm (26% of the storm); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 11 mm; catchment 72.9 ha) (P 0.36) |
| 6 | 0.31 | Quincy Street | Boston | 0.25 m of water at peak; worst hour 15 mm (37% of the storm); water beside the road 0.34 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); road sag 2.1 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 15 mm; catchment 45.8 ha) (P 0.98) |
| 7 | 0.26 | Quincy Street | Boston | 0.24 m of water at peak; worst hour 14 mm (36% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 45.8 ha) (P 0.28) |
| 8 | 0.26 | Quincy Street | Boston | 0.24 m of water at peak; worst hour 14 mm (36% of the storm) |
| 9 | 0.23 | Route 28 | Somerville | 0.23 m of water at peak; worst hour 12 mm (27% of the storm); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 72.9 ha) (P 0.23) |
| 10 | 0.18 | Talbot Avenue | Boston | 0.21 m of water at peak; worst hour 18 mm (44% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 18 mm; catchment 3.8 ha) (P 0.47) |
| 11 | 0.16 | Route 203 | Boston | 0.20 m of water at peak; worst hour 23 mm (56% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 13.2 ha) (P 0.16) |
| 12 | 0.15 | Walk Hill Street | Boston | 0.20 m of water at peak; worst hour 17 mm (39% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.15 | Walk Hill Street | Boston | 0.20 m of water at peak; worst hour 17 mm (39% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.14 | Quincy Street | Boston | 0.19 m of water at peak; worst hour 14 mm (36% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 45.8 ha) (P 0.38) |
| 15 | 0.14 | Rockland Street | Boston | 0.19 m of water at peak; worst hour 14 mm (34% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99); road sag 2.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 26.1 ha) (P 0.14) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
