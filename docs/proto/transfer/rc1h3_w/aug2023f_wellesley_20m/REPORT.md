# Road-closure prototype: aug2023f_transfer_aug2023f_wellesley_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-08T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 47,385 |
| Expected closures (sum of probabilities) | 376.2 |
| Segments with closure probability >= 50% | 211 (44.1 km) |
| Further segments that may close (stream reaches the road crest) | 868 (130.3 km) |
| Culverts overtopped / surcharged | 128 / 2 of 729 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 71.2 mm |
| Flood model run time | 1506 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | I-90 | Newton | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 38 mm (79% of the storm); water beside the road 0.82 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.36 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.45); road sag 0.4 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 37 mm; catchment 32.1 ha) (P 1.00) |
| 2 | 1.00 | I-90 | Newton | 0.66 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 38 mm (79% of the storm); water beside the road 0.76 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.34 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57); road sag 0.9 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 36 mm; catchment 32.1 ha) (P 1.00) |
| 3 | 1.00 | Route 28 | Somerville | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 26 mm (50% of the storm); water beside the road 0.41 m below its crest (design freeboard 0.30 m; P 0.23); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.40); road sag 2.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 72.9 ha) (P 1.00) |
| 4 | 1.00 | Route 99 | Boston | 1.71 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 34 mm (60% of the storm); water beside the road 0.05 m below its crest (design freeboard 0.30 m; P 0.95); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.95); road sag 4.1 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 34 mm; catchment 13.2 ha) (P 1.00) |
| 5 | 1.00 | Route 99 | Boston | 0.99 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 34 mm (61% of the storm); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.54); road sag 3.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 34 mm; catchment 16.2 ha) (P 1.00) |
| 6 | 1.00 | Route 28 | Somerville | 0.63 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 9.5 h into the storm; worst hour 27 mm (50% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 26 mm; catchment 72.9 ha) (P 1.00) |
| 7 | 1.00 | Ramp | Weston | 1.24 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 33 mm (66% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Mill Street | Arlington | 2.38 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 34 mm (71% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Clinton Road | Brookline | 1.26 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 45 mm (60% of the storm); water beside the road 1.22 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.45); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 45 mm; catchment 102.5 ha) (P 1.00) |
| 10 | 1.00 | Croftdale Road | Newton | 0.94 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 50 mm (69% of the storm); water beside the road 0.90 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 1.00 | Clark Road | Brookline | 0.70 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 38 mm (56% of the storm); water beside the road 0.78 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.36 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28) |
| 12 | 1.00 | Willow Street | Newton | 0.89 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 8.0 h into the storm; worst hour 49 mm (70% of the storm); a culvert within 100 m is overtopped |
| 13 | 1.00 | Lyman Street | Newton | 0.89 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 8.0 h into the storm; worst hour 49 mm (70% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Sumner Street | Newton | 0.89 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 8.0 h into the storm; worst hour 49 mm (70% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | White Place | Brookline | 0.87 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 27 mm (50% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.35 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.51); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 27 mm; catchment 16.6 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
