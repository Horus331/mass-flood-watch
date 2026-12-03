# Road-closure prototype: jul2023r_transfer_jul2023r_lynn_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-29T17:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 22,256 |
| Expected closures (sum of probabilities) | 79.4 |
| Segments with closure probability >= 50% | 20 (2.0 km) |
| Further segments that may close (stream reaches the road crest) | 110 (18.6 km) |
| Culverts overtopped / surcharged | 57 / 1 of 685 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 32.8 mm |
| Flood model run time | 1494 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Howley Street | Peabody | 0.51 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 22 mm (45% of the storm) |
| 2 | 0.96 | Brookline Street | Lynn | 0.48 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 24 mm (52% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 32.8 ha) (P 0.98) |
| 3 | 0.84 | Main Street | Peabody | 0.40 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 4 | 0.84 | Eagen Place | Peabody | 0.40 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 5 | 0.84 | Linden Avenue | Peabody | 0.40 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 6 | 0.84 | Main Street | Peabody | 0.40 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 7 | 0.82 | Clement Avenue | Peabody | 0.39 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.0 h into the storm; worst hour 22 mm (43% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.81 | Ayer Street | Peabody | 0.39 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.0 h into the storm; worst hour 22 mm (44% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 0.75 | Pleasant Street | Peabody | 0.37 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.74 | Shaws Lane | Peabody | 0.36 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.71 | Pierpont Street | Peabody | 0.35 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.5 h into the storm; worst hour 22 mm (45% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 12 | 0.64 | Erie Street | Lynn | 0.34 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 12.5 h into the storm; worst hour 22 mm (51% of the storm); water beside the road 0.16 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 6.6 ha) (P 0.64) |
| 13 | 0.62 | Washington Street | Lynn | 0.33 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 8.5 h into the storm; worst hour 25 mm (50% of the storm); water beside the road 0.26 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 23.4 ha) (P 0.76) |
| 14 | 0.56 | Massachusetts Avenue | Danvers | 0.31 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 11.5 h into the storm; worst hour 16 mm (39% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.55 | Walnut Street | Peabody | 0.31 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 14.5 h into the storm; worst hour 21 mm (42% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
