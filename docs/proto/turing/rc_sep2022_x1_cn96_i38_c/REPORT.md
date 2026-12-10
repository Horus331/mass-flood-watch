# Road-closure prototype: sep2022_proto_rc_sep2022_x1_cn96_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2022-09-05T06:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 107.3 |
| Segments with closure probability >= 50% | 23 (18.6 km) |
| Further segments that may close (stream reaches the road crest) | 98 (65.5 km) |
| Culverts overtopped / surcharged | 117 / 5 of 10736 |
| Road segments cut off from hospitals | 402 |
| Worst added trip time to a hospital | 21.7 min |
| Heaviest hour of rain | 85.7 mm |
| Flood model run time | 238 s |

## Checks against what happened

- Storm-day flood reports in the area: 6; water >= 10 cm within 100 m of 33% of them, vs 7% of random points (any day).
- Segments flagged impassable are 18.38x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 12 | Dudley | 0.72 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 9.0 h into the storm; worst hour 83 mm (81% of the storm); water beside the road 0.13 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); a culvert within 100 m is overtopped |
| 2 | 0.98 | Healy Road | Dudley | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.0 h into the storm; worst hour 52 mm (59% of the storm); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 3 | 0.98 | Brookline Street | Webster | 0.50 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 9.0 h into the storm; worst hour 86 mm (82% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 86 mm; catchment 2.9 ha) (P 1.00) |
| 4 | 0.96 | Fairview Avenue | Dudley | 0.48 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 9.5 h into the storm; worst hour 77 mm (80% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 5 | 0.96 | Mason Road Extension | Dudley | 0.48 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 9.0 h into the storm; worst hour 48 mm (62% of the storm); water beside the road 0.04 m below its crest (design freeboard 0.30 m; P 0.96); a culvert within 100 m is overtopped |
| 6 | 0.90 | Mason Road | Dudley | 0.43 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.0 h into the storm; worst hour 76 mm (74% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.80 | Park Street | Webster | 0.38 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.5 h into the storm; worst hour 86 mm (82% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00) |
| 8 | 0.79 | Midstate Trail | Douglas | 0.38 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 10.5 h into the storm; worst hour 44 mm (53% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.53); a culvert within 100 m is overtopped |
| 9 | 0.78 | Belknap Road | Framingham | 0.38 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 4 mm (30% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.76 | Maple Street | Northborough | 0.37 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 12 mm (54% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.73 | (unnamed) | Berlin | 0.36 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 7 mm (43% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24) |
| 12 | 0.70 | Route 62 | Berlin | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 7 mm (43% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24) |
| 13 | 0.69 | Amy Road | Framingham | 0.35 m of water at peak; worst hour 3 mm (30% of the storm); water beside the road 2.42 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 3 mm; catchment 15.6 ha) (P 1.00) |
| 14 | 0.66 | Fabyan Road | Dudley | 0.34 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.0 h into the storm; worst hour 56 mm (66% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.37); a culvert within 100 m is overtopped |
| 15 | 0.66 | Ruthellen Road | Framingham | 0.34 m of water at peak; worst hour 3 mm (30% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 3 mm; catchment 15.6 ha) (P 1.00) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
