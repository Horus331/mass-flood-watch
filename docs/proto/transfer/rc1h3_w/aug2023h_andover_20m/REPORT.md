# Road-closure prototype: aug2023h_transfer_aug2023h_andover_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-18T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 19,399 |
| Expected closures (sum of probabilities) | 65.9 |
| Segments with closure probability >= 50% | 22 (4.0 km) |
| Further segments that may close (stream reaches the road crest) | 45 (8.8 km) |
| Culverts overtopped / surcharged | 42 / 0 of 956 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 46.9 mm |
| Flood model run time | 1020 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Enmore Street | Andover | 0.88 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.0 h into the storm; worst hour 41 mm (64% of the storm) |
| 2 | 1.00 | Linwood Street | Andover | 0.88 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.0 h into the storm; worst hour 41 mm (64% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Enmore Street | Andover | 0.88 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.0 h into the storm; worst hour 41 mm (64% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Whittier Court | Andover | 0.63 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.0 h into the storm; worst hour 39 mm (57% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.96 | Morton Street | Andover | 0.48 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 8.0 h into the storm; worst hour 39 mm (57% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.96 | Morton Street | Andover | 0.47 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 8.0 h into the storm; worst hour 39 mm (58% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.89 | Central Street | Andover | 0.42 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 8.5 h into the storm; worst hour 38 mm (57% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.89 | Chestnut Street | Andover | 0.42 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 8.5 h into the storm; worst hour 39 mm (57% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.88 | Bartlet Street | Andover | 0.42 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 8.5 h into the storm; worst hour 38 mm (57% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.83 | York Street | Andover | 0.39 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.0 h into the storm; worst hour 40 mm (62% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 40 mm; catchment 455.1 ha) (P 0.80); a culvert within 100 m is overtopped |
| 11 | 0.78 | Pinnacle Street | Tewksbury | 0.38 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 8.0 h into the storm; worst hour 34 mm (49% of the storm); culvert (Unknown): headwater 4.17 m vs road crest 2.23 m, 2.1 m3/s |
| 12 | 0.77 | Route 133 | Andover | 0.37 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 17.5 h into the storm; worst hour 38 mm (61% of the storm); water beside the road 0.44 m below its crest (design freeboard 0.30 m; P 0.18); a culvert within 100 m is overtopped |
| 13 | 0.77 | Route 28 | Andover | 0.37 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 17.5 h into the storm; worst hour 38 mm (61% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.74 | Route 114 | Lawrence | 0.36 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 8.5 h into the storm; worst hour 39 mm (68% of the storm); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); a culvert within 100 m is overtopped |
| 15 | 0.74 | Route 114 | North Andover | 0.36 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 8.5 h into the storm; worst hour 39 mm (68% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
