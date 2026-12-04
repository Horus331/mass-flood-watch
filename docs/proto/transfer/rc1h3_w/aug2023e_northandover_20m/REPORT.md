# Road-closure prototype: aug2023e_transfer_aug2023e_northandover_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-08T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 14,628 |
| Expected closures (sum of probabilities) | 326.1 |
| Segments with closure probability >= 50% | 257 (56.9 km) |
| Further segments that may close (stream reaches the road crest) | 399 (92.0 km) |
| Culverts overtopped / surcharged | 230 / 11 of 867 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 72.1 mm |
| Flood model run time | 1127 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 125 | North Andover | 1.51 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 52 mm (33% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 133 | Andover | 3.48 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 51 mm (40% of the storm); water beside the road 2.67 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 28 | Andover | 3.48 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 51 mm (40% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 114 | Lawrence | 0.80 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 42 mm (34% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 42 mm; catchment 8.1 ha) (P 1.00) |
| 5 | 1.00 | Route 114 | Lawrence | 0.80 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 42 mm (34% of the storm) |
| 6 | 1.00 | Route 133 | Andover | 3.34 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 52 mm (41% of the storm); water beside the road 2.99 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 52 mm; catchment 455.1 ha) (P 1.00) |
| 7 | 1.00 | Route 28 | Andover | 3.29 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 53 mm (43% of the storm); water beside the road 3.23 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 53 mm; catchment 455.1 ha) (P 1.00) |
| 8 | 1.00 | Route 28 | Andover | 3.15 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 52 mm (43% of the storm); water beside the road 3.07 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 53 mm; catchment 455.1 ha) (P 1.00) |
| 9 | 1.00 | Route 28 | Andover | 3.12 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 51 mm (40% of the storm); water beside the road 3.03 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 28 | Andover | 3.00 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 53 mm (44% of the storm); water beside the road 2.95 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11) |
| 11 | 1.00 | Route 28 | Andover | 3.00 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 53 mm (44% of the storm) |
| 12 | 1.00 | Route 28 | Andover | 1.59 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 14.0 h into the storm; worst hour 52 mm (42% of the storm); water beside the road 1.38 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 52 mm; catchment 455.1 ha) (P 1.00) |
| 13 | 1.00 | Route 114 | North Andover | 0.72 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 7.5 h into the storm; worst hour 54 mm (39% of the storm); water beside the road 0.31 m below its crest (design freeboard 0.30 m; P 0.46); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11); a culvert within 100 m is overtopped |
| 14 | 1.00 | Route 114 | Lawrence | 0.72 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 7.5 h into the storm; worst hour 55 mm (39% of the storm); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.32); a culvert within 100 m is overtopped |
| 15 | 1.00 | Route 114 | North Andover | 0.71 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 7.5 h into the storm; worst hour 54 mm (39% of the storm); water beside the road 0.23 m below its crest (design freeboard 0.30 m; P 0.68); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
