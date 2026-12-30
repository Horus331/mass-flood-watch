# Road-closure prototype: ev20150531_proto_start_pool1_arm1

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,144 |
| Expected closures (sum of probabilities) | 68.3 |
| Segments with closure probability >= 50% | 61 (49.8 km) |
| Further segments that may close (stream reaches the road crest) | 40 (24.6 km) |
| Culverts overtopped / surcharged | 63 / 0 of 900 |
| Road segments cut off from hospitals | 190 |
| Worst added trip time to a hospital | 15.2 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 69 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 9% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 8; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 126 | Wayland | 0.72 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 1.15 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 2 | 1.00 | (unnamed) | Framingham | 0.60 m of water at peak; over 30 cm for 1.4 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.33 m below its crest (design freeboard 0.30 m; P 0.41); a culvert within 100 m is overtopped |
| 3 | 1.00 | Davelin Road | Wayland | 0.58 m of water at peak; over 30 cm for 0.4 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 2.98 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.31 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 0 mm; catchment 4.4 ha) (P 1.00) |
| 4 | 1.00 | (unnamed) | Framingham | 0.59 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 2.31 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 1.00 | School Street | Wayland | 0.59 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | Bartlett Street | Marlborough | 0.56 m of water at peak; over 30 cm for 0.1 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.15); a culvert within 100 m is overtopped |
| 7 | 0.99 | Little Tree Lane | Framingham | 0.56 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 0.6 h into the storm; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.99 | Water Street | Framingham | 0.54 m of water at peak; over 30 cm for 1.3 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.24 m below its crest (design freeboard 0.30 m; P 0.66); a culvert within 100 m is overtopped |
| 9 | 0.99 | (unnamed) | Framingham | 0.54 m of water at peak; over 30 cm for 0.8 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.98 | Grove Street | Framingham | 0.52 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 1.07 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.98 | Nicholas Road | Framingham | 0.51 m of water at peak; over 30 cm for 0.7 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.21 m below its crest (design freeboard 0.30 m; P 0.72); a culvert within 100 m is overtopped |
| 12 | 0.97 | Frost Street | Framingham | 0.49 m of water at peak; over 30 cm for 0.2 h; 30 cm reached 0.2 h into the storm; worst hour 0 mm (0% of the storm) |
| 13 | 0.97 | Amy Road | Framingham | 0.49 m of water at peak; over 30 cm for 0.3 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 1.53 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.29 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 0 mm; catchment 15.6 ha) (P 1.00) |
| 14 | 0.97 | Cedar Hill Street | Marlborough | 0.49 m of water at peak; over 30 cm for 0.1 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.97 | (unnamed) | Framingham | 0.49 m of water at peak; over 30 cm for 0.7 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
