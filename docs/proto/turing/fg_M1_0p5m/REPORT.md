# Road-closure prototype: aug2023b_proto_fg_M1_0p5m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 0 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 220 |
| Expected closures (sum of probabilities) | 16.0 |
| Segments with closure probability >= 50% | 14 (10.0 km) |
| Further segments that may close (stream reaches the road crest) | 77 (25.7 km) |
| Culverts overtopped / surcharged | 15 / 0 of 18 |
| Road segments cut off from hospitals | 51 |
| Worst added trip time to a hospital | 13.0 min |
| Heaviest hour of rain | 43.4 mm |
| Flood model run time | 15929 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 20 | Marlborough | 0.81 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 0.5 h into the storm; worst hour 43 mm (76% of the storm); water beside the road 1.19 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | Route 85 | Marlborough | 0.72 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 0.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 3.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 3 | 1.00 | Farm Road | Marlborough | 1.45 m of water at peak; over 30 cm for 17.0 h; 30 cm reached 0.5 h into the storm; worst hour 42 mm (74% of the storm); water beside the road 10.53 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 1.00 | Phelps Street | Marlborough | 1.02 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 0.5 h into the storm; worst hour 41 mm (73% of the storm); water beside the road 1.42 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | Royce Road | Marlborough | 2.36 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 41 mm (74% of the storm); water beside the road 2.55 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 41 mm; catchment 5.7 ha) (P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | (unnamed) | Marlborough | 0.97 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 0.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 1.80 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Farm Road | Marlborough | 1.13 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 0.5 h into the storm; worst hour 40 mm (72% of the storm); water beside the road 5.73 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.97 m2/s (small cars unstable from 0.3); runoff beside / along the road at 3.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 8 | 1.00 | Boivin Drive | Marlborough | 0.80 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 0.5 h into the storm; worst hour 39 mm (72% of the storm); water beside the road 4.95 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 1.61 m2/s (small cars unstable from 0.3); runoff beside / along the road at 3.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 1.00) |
| 9 | 1.00 | Cook Lane | Marlborough | 0.62 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 0.5 h into the storm; worst hour 40 mm (73% of the storm); water beside the road 3.57 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 1.00 | Route 20 | Marlborough | 0.59 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 0.5 h into the storm; worst hour 38 mm (72% of the storm); water beside the road 3.35 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.99 | Route 20 | Marlborough | 0.52 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 0.5 h into the storm; worst hour 42 mm (75% of the storm); water beside the road 0.29 m below its crest (design freeboard 0.30 m; P 0.53); a culvert within 100 m is overtopped |
| 12 | 0.98 | Valley Street | Marlborough | 0.50 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 0.5 h into the storm; worst hour 37 mm (70% of the storm); water beside the road 2.55 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 0.84 | Omalley Road | Marlborough | 0.40 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 0.5 h into the storm; worst hour 40 mm (72% of the storm); water beside the road 2.18 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 0.50 | Oleary Road | Marlborough | 0.30 m of water at peak; worst hour 39 mm (71% of the storm); water beside the road 1.23 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 15 | 0.38 | Farm Road | Marlborough | 0.27 m of water at peak; worst hour 43 mm (75% of the storm); water beside the road 1.96 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
