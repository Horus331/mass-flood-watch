# Road-closure prototype: sep2023_loss_ga_smoke_sep2023

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 231 |
| Expected closures (sum of probabilities) | 12.7 |
| Segments with closure probability >= 50% | 12 (11.0 km) |
| Further segments that may close (stream reaches the road crest) | 13 (9.9 km) |
| Culverts overtopped / surcharged | 18 / 0 of 48 |
| Road segments cut off from hospitals | 23 |
| Worst added trip time to a hospital | 18.7 min |
| Heaviest hour of rain | 58.9 mm |
| Flood model run time | 131 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 100% of random points (any day).
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 5.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 140 | Princeton | 0.68 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.5 h into the storm; worst hour 42 mm (30% of the storm); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.31); a culvert within 100 m is overtopped |
| 2 | 1.00 | Hobbs Road | Princeton | 0.81 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 6.0 h into the storm; worst hour 43 mm (31% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10); a culvert within 100 m is overtopped |
| 3 | 1.00 | Gleason Road | Princeton | 0.73 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.5 h into the storm; worst hour 46 mm (35% of the storm); water beside the road 1.05 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 4 | 0.98 | Mirick Road | Princeton | 0.51 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 5.5 h into the storm; worst hour 43 mm (28% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.97 | Beaman Road | Princeton | 0.50 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 6.5 h into the storm; worst hour 41 mm (29% of the storm); water beside the road 0.12 m below its crest (design freeboard 0.30 m; P 0.89); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.52); a culvert within 100 m is overtopped |
| 6 | 0.84 | Hell'S Highway | Princeton | 0.40 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 6.0 h into the storm; worst hour 48 mm (35% of the storm); water beside the road 0.18 m below its crest (design freeboard 0.30 m; P 0.79); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.33) |
| 7 | 0.73 | Route 31 | Princeton | 0.36 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 6.0 h into the storm; worst hour 42 mm (30% of the storm); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.47); a culvert within 100 m is overtopped |
| 8 | 0.66 | Route 140 | Princeton | 0.34 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 6.0 h into the storm; worst hour 42 mm (30% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.74); a culvert within 100 m is overtopped |
| 9 | 0.64 | (unnamed) | Princeton | 0.34 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 8.0 h into the storm; worst hour 45 mm (33% of the storm); water beside the road 0.26 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22) |
| 10 | 0.63 | Route 140 | Westminster | 0.33 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 6.5 h into the storm; worst hour 40 mm (32% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |
| 11 | 0.63 | Rocky Pond Road | Princeton | 0.33 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 6.5 h into the storm; worst hour 42 mm (32% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24) |
| 12 | 0.61 | State Administration Road | Princeton | 0.33 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 6.5 h into the storm; worst hour 37 mm (25% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36) |
| 13 | 0.42 | Patricia Road | Westminster | 0.28 m of water at peak; worst hour 41 mm (34% of the storm); water beside the road 0.09 m below its crest (design freeboard 0.30 m; P 0.92); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 14 | 0.37 | Mirick Road | Princeton | 0.27 m of water at peak; worst hour 41 mm (29% of the storm); water beside the road 0.24 m below its crest (design freeboard 0.30 m; P 0.65); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.29); a culvert within 100 m is overtopped |
| 15 | 0.34 | Mirick Road | Princeton | 0.26 m of water at peak; worst hour 46 mm (34% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
