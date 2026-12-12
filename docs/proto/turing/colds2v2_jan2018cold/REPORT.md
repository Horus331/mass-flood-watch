# Road-closure prototype: jan2018cold_proto_colds2v2_jan2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-01-12T13:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,277 |
| Expected closures (sum of probabilities) | 57.4 |
| Segments with closure probability >= 50% | 25 (19.8 km) |
| Further segments that may close (stream reaches the road crest) | 84 (53.0 km) |
| Culverts overtopped / surcharged | 98 / 1 of 978 |
| Road segments cut off from hospitals | 235 |
| Worst added trip time to a hospital | 17.0 min |
| Heaviest hour of rain | 6.8 mm |
| Flood model run time | 736 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 100% of them, vs 35% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 8; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.78 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 17.5 h into the storm; worst hour 4 mm (12% of the storm); water beside the road 1.52 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.78); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 4 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 0.95 | Lowland Street | Holliston | 0.47 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 20.5 h into the storm; worst hour 6 mm (14% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.14); a culvert within 100 m is overtopped |
| 3 | 0.89 | Nicholas Road | Framingham | 0.42 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (13% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.18); a culvert within 100 m is overtopped |
| 4 | 0.88 | Belknap Road | Framingham | 0.42 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (12% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.86 | Little Tree Lane | Framingham | 0.41 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 1.0 h into the storm; worst hour 4 mm (12% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.84 | Cottage Street | Natick | 0.40 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 0.5 h into the storm; worst hour 6 mm (16% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.81 | Coolidge Street | Sherborn | 0.39 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 6 mm (14% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.79 | (unnamed) | Framingham | 0.38 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (12% of the storm); water beside the road 0.33 m below its crest (design freeboard 0.30 m; P 0.41); a culvert within 100 m is overtopped |
| 9 | 0.76 | (unnamed) | Framingham | 0.37 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (13% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); a culvert within 100 m is overtopped |
| 10 | 0.76 | (unnamed) | Natick | 0.37 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 6 mm (15% of the storm); culvert (Indian Brook): headwater 2.70 m vs road crest 1.22 m, 1.4 m3/s |
| 11 | 0.73 | Richard Road | Holliston | 0.36 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 17.5 h into the storm; worst hour 6 mm (14% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.69 | Bayfield Road | Wayland | 0.35 m of water at peak; worst hour 5 mm (15% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.78) |
| 13 | 0.68 | Belknap Road | Framingham | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (12% of the storm); runoff beside / along the road at 1.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22); a culvert within 100 m is overtopped |
| 14 | 0.66 | Davelin Road | Wayland | 0.34 m of water at peak; worst hour 5 mm (15% of the storm); water beside the road 2.83 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.46 m2/s (small cars unstable from 0.3); runoff beside / along the road at 3.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 5 mm; catchment 4.4 ha) (P 1.00) |
| 15 | 0.65 | Route 135 | Natick | 0.34 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 23.0 h into the storm; worst hour 6 mm (14% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
