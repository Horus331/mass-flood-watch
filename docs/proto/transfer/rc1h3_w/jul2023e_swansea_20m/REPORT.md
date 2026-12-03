# Road-closure prototype: jul2023e_transfer_jul2023e_swansea_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-04T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 12,757 |
| Expected closures (sum of probabilities) | 31.7 |
| Segments with closure probability >= 50% | 4 (0.8 km) |
| Further segments that may close (stream reaches the road crest) | 22 (5.5 km) |
| Culverts overtopped / surcharged | 25 / 0 of 412 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 46.2 mm |
| Flood model run time | 1214 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.83 | Wilmarth Bridge Road | Rehoboth | 0.40 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 32 mm (66% of the storm) |
| 2 | 0.83 | Wilmarth Bridge Road | Rehoboth | 0.40 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 32 mm (66% of the storm) |
| 3 | 0.82 | Route 152 | Seekonk | 0.39 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 9.5 h into the storm; worst hour 28 mm (46% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.65 | Tompson Drive | Seekonk | 0.34 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 9.0 h into the storm; worst hour 28 mm (46% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.38 | Stephanie Drive |  | 0.27 m of water at peak; worst hour 36 mm (68% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 36 mm; catchment 12.3 ha) (P 0.62) |
| 6 | 0.37 | Colletti Lane | Swansea | 0.27 m of water at peak; worst hour 41 mm (80% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.28 | East Dunnell Lane |  | 0.24 m of water at peak; worst hour 37 mm (67% of the storm); water beside the road 0.02 m above its crest (design freeboard 0.30 m; P 0.98); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 37 mm; catchment 21.9 ha) (P 0.28) |
| 8 | 0.22 | Greenwood Avenue | Seekonk | 0.22 m of water at peak; worst hour 27 mm (55% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.18 | River Street | Rehoboth | 0.21 m of water at peak; worst hour 36 mm (68% of the storm) |
| 10 | 0.16 | Pond Street | Rehoboth | 0.20 m of water at peak; worst hour 35 mm (68% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.14 | Route 118 | Rehoboth | 0.19 m of water at peak; worst hour 36 mm (71% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.14 | Route 118 | Rehoboth | 0.19 m of water at peak; worst hour 36 mm (70% of the storm) |
| 13 | 0.13 | Brown Avenue | Seekonk | 0.19 m of water at peak; worst hour 28 mm (45% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.13 | Ledge Road | Seekonk | 0.19 m of water at peak; worst hour 27 mm (55% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.12 | Mendon Avenue |  | 0.18 m of water at peak; worst hour 34 mm (65% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 33 mm; catchment 6.0 ha) (P 0.15) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
