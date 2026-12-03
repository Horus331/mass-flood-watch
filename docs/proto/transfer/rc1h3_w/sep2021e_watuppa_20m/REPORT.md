# Road-closure prototype: sep2021e_transfer_sep2021e_watuppa_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2021-09-01T23:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 11,030 |
| Expected closures (sum of probabilities) | 202.5 |
| Segments with closure probability >= 50% | 140 (29.7 km) |
| Further segments that may close (stream reaches the road crest) | 263 (49.1 km) |
| Culverts overtopped / surcharged | 108 / 0 of 410 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 54.0 mm |
| Flood model run time | 1665 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 177 | Westport | 0.71 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 20 mm (22% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 6 | Westport | 0.64 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.0 h into the storm; worst hour 24 mm (25% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 24 | Fall River | 0.65 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 10.0 h into the storm; worst hour 31 mm (29% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 24 | Fall River | 0.65 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 10.0 h into the storm; worst hour 31 mm (28% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Ramp-MA 138 | Somerset | 0.64 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 31 mm (27% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Ramp | Fall River | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 32 mm (29% of the storm); a culvert within 100 m is overtopped |
| 7 | 1.00 | Ramp | Fall River | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 32 mm (29% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | Ramp | Fall River | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 31 mm (29% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Ramp | Fall River | 0.80 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 31 mm (29% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Cove Street | Fall River | 1.03 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 8.5 h into the storm; worst hour 33 mm (29% of the storm); water beside the road 0.92 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.20 m2/s (small cars unstable from 0.3); road sag 1.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 33 mm; catchment 86.2 ha) (P 1.00) |
| 11 | 1.00 | Ramp | Fall River | 0.65 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 10.0 h into the storm; worst hour 31 mm (28% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Regan Road | Somerset | 0.71 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 8.5 h into the storm; worst hour 40 mm (33% of the storm) |
| 13 | 1.00 | Regan Road | Somerset | 0.71 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 8.5 h into the storm; worst hour 40 mm (33% of the storm); water beside the road 0.34 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 1.00 | Pleasant Street | Fall River | 1.06 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 8.5 h into the storm; worst hour 32 mm (27% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.34 m2/s (small cars unstable from 0.3); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 32 mm; catchment 28.9 ha) (P 1.00) |
| 15 | 1.00 | County Street | Fall River | 1.06 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 8.5 h into the storm; worst hour 32 mm (27% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.34 m2/s (small cars unstable from 0.3); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 32 mm; catchment 28.9 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
