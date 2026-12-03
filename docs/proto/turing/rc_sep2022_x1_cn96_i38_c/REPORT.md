# Road-closure prototype: sep2022_proto_rc_sep2022_x1_cn96_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2022-09-05T06:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 125.4 |
| Segments with closure probability >= 50% | 35 (27.8 km) |
| Further segments that may close (stream reaches the road crest) | 121 (77.3 km) |
| Culverts overtopped / surcharged | 142 / 5 of 10736 |
| Road segments cut off from hospitals | 498 |
| Worst added trip time to a hospital | 28.3 min |
| Heaviest hour of rain | 59.4 mm |
| Flood model run time | 223 s |

## Checks against what happened

- Storm-day flood reports in the area: 6; water >= 10 cm within 100 m of 33% of them, vs 10% of random points (any day).
- Segments flagged impassable are 20.68x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 12 | Dudley | 0.91 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 9.0 h into the storm; worst hour 10 mm (52% of the storm); water beside the road 0.69 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.44); a culvert within 100 m is overtopped |
| 2 | 1.00 | Brookline Street | Webster | 0.65 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 9.0 h into the storm; worst hour 8 mm (44% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 2.9 ha) (P 1.00) |
| 3 | 1.00 | Fairview Avenue | Dudley | 0.57 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 9.0 h into the storm; worst hour 12 mm (59% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 4 | 0.99 | Park Street | Webster | 0.55 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.0 h into the storm; worst hour 8 mm (44% of the storm); water beside the road 0.44 m above its crest (design freeboard 0.30 m; P 1.00) |
| 5 | 0.99 | Healy Road | Dudley | 0.53 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 8.5 h into the storm; worst hour 33 mm (81% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 6 | 0.99 | Midstate Trail | Douglas | 0.53 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 10.0 h into the storm; worst hour 44 mm (89% of the storm); water beside the road 0.03 m below its crest (design freeboard 0.30 m; P 0.96); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.61); a culvert within 100 m is overtopped |
| 7 | 0.98 | Mason Road Extension | Dudley | 0.51 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 9.0 h into the storm; worst hour 23 mm (78% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 8 | 0.98 | Mason Road | Dudley | 0.50 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.0 h into the storm; worst hour 20 mm (68% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.93 | (unnamed) | Southbridge | 0.45 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 9.0 h into the storm; worst hour 34 mm (89% of the storm); culvert (Unnamed tributary): headwater 0.42 m vs road crest 0.49 m, 0.1 m3/s |
| 10 | 0.92 | East Park Terrace | Worcester | 0.44 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 4 mm (45% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 4 mm; catchment 127.8 ha) (P 0.95) |
| 11 | 0.86 | Fabyan Road | Dudley | 0.41 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.0 h into the storm; worst hour 22 mm (74% of the storm); water beside the road 0.29 m below its crest (design freeboard 0.30 m; P 0.52); a culvert within 100 m is overtopped |
| 12 | 0.84 | Route 197 | Dudley | 0.40 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.0 h into the storm; worst hour 15 mm (64% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 13 | 0.82 | Center Road | Dudley | 0.39 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.0 h into the storm; worst hour 27 mm (76% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.58); a culvert within 100 m is overtopped |
| 14 | 0.76 | Belknap Road | Framingham | 0.37 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (38% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.73 | Maple Street | Northborough | 0.36 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 5 mm (43% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
