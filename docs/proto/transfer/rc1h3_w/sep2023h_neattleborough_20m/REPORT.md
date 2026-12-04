# Road-closure prototype: sep2023h_transfer_sep2023h_neattleborough_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-09-11T14:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 14,459 |
| Expected closures (sum of probabilities) | 175.7 |
| Segments with closure probability >= 50% | 103 (20.7 km) |
| Further segments that may close (stream reaches the road crest) | 294 (49.5 km) |
| Culverts overtopped / surcharged | 86 / 0 of 515 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 52.8 mm |
| Flood model run time | 1061 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 1 | North Attleborough | 0.74 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 9.0 h into the storm; worst hour 30 mm (26% of the storm); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 1 | North Attleborough | 0.73 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 9.0 h into the storm; worst hour 30 mm (26% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Barrows Street | Norton | 0.97 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 0.5 h into the storm; worst hour 27 mm (31% of the storm) |
| 4 | 1.00 | Barrows Street | Norton | 0.97 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 0.5 h into the storm; worst hour 27 mm (31% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.60) |
| 5 | 1.00 | Roy Avenue | Attleboro | 1.17 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 41 mm (27% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Ballou Avenue |  | 0.84 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 44 mm (36% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.69); road sag 1.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 44 mm; catchment 27.2 ha) (P 1.00) |
| 7 | 1.00 | Stephanie Drive |  | 0.64 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 34 mm (38% of the storm); water beside the road 0.64 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.22 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.77); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 34 mm; catchment 12.3 ha) (P 1.00) |
| 8 | 1.00 | Read Street | Attleboro | 0.68 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 41 mm (28% of the storm); a culvert within 100 m is overtopped |
| 9 | 1.00 | Grotto Avenue |  | 1.01 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 33 mm (37% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.6 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 33 mm; catchment 273.1 ha) (P 1.00) |
| 10 | 1.00 | Liberty Drive | Attleboro | 0.66 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 10.5 h into the storm; worst hour 43 mm (39% of the storm); a culvert within 100 m is overtopped |
| 11 | 1.00 | Riverview Drive | North Attleborough | 0.73 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 9.0 h into the storm; worst hour 30 mm (26% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Riverview Drive | North Attleborough | 0.73 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 9.0 h into the storm; worst hour 30 mm (26% of the storm) |
| 13 | 1.00 | Ramp | North Attleborough | 0.63 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.0 h into the storm; worst hour 35 mm (27% of the storm); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.38); a culvert within 100 m is overtopped |
| 14 | 1.00 | Chestnut Street |  | 0.78 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 7.0 h into the storm; worst hour 39 mm (30% of the storm); water beside the road 0.52 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.75); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 38 mm; catchment 18.1 ha) (P 1.00) |
| 15 | 1.00 | Ann Mary Street |  | 0.62 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 30 mm (47% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 30 mm; catchment 77.9 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
