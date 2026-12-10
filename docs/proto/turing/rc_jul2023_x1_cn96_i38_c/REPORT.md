# Road-closure prototype: jul2023_proto_rc_jul2023_x1_cn96_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-07-14T08:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 76.1 |
| Segments with closure probability >= 50% | 7 (6.0 km) |
| Further segments that may close (stream reaches the road crest) | 70 (52.5 km) |
| Culverts overtopped / surcharged | 18 / 4 of 10736 |
| Road segments cut off from hospitals | 41 |
| Worst added trip time to a hospital | 8.4 min |
| Heaviest hour of rain | 35.6 mm |
| Flood model run time | 239 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 0% of them, vs 8% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Little Tree Lane | Framingham | 0.50 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 1.0 h into the storm; worst hour 2 mm (41% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.93 | Route 117 | Lancaster | 0.45 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 19 mm (83% of the storm) |
| 3 | 0.90 | East Park Terrace | Worcester | 0.43 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 20 mm (82% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 127.8 ha) (P 0.90) |
| 4 | 0.86 | Knight Road | Framingham | 0.41 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 1.0 h into the storm; worst hour 3 mm (45% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.80 | Route 9 | Framingham | 0.38 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 2.0 h into the storm; worst hour 2 mm (50% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.80 | Route 9 | Framingham | 0.38 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 2.0 h into the storm; worst hour 2 mm (49% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.50 | Salem End Road | Framingham | 0.30 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 2.5 h into the storm; worst hour 2 mm (52% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.43 | Route 30 | Framingham | 0.28 m of water at peak; worst hour 2 mm (43% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.43 | South Street | Berlin | 0.28 m of water at peak; worst hour 13 mm (60% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.31 | Maple Street | Framingham | 0.25 m of water at peak; worst hour 2 mm (56% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.31 | Cambridge Street | Worcester | 0.25 m of water at peak; worst hour 19 mm (86% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 77.2 ha) (P 0.31) |
| 12 | 0.17 | Shrewsbury Street | Worcester | 0.21 m of water at peak; worst hour 20 mm (82% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 127.8 ha) (P 0.34) |
| 13 | 0.11 | (unnamed) | Holden | 0.18 m of water at peak; worst hour 25 mm (92% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.11 | Boundary Street | Marlborough | 0.17 m of water at peak; worst hour 15 mm (61% of the storm) |
| 15 | 0.08 | Martin Luther King Jr Boulevard | Worcester | 0.16 m of water at peak; worst hour 21 mm (83% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
