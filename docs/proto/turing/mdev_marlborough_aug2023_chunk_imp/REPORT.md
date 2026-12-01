# Road-closure prototype: aug2023_proto_mdev_marlborough_aug2023_chunk_imp

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-08T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,916 |
| Expected closures (sum of probabilities) | 22.5 |
| Segments with closure probability >= 50% | 9 (6.2 km) |
| Further segments that may close (stream reaches the road crest) | 56 (35.8 km) |
| Culverts overtopped / surcharged | 54 / 1 of 491 |
| Road segments cut off from hospitals | 114 |
| Worst added trip time to a hospital | 13.6 min |
| Heaviest hour of rain | 52.8 mm |
| Flood model run time | 802 s |

## Checks against what happened

- Storm-day flood reports in the area: 2; water >= 10 cm within 100 m of 100% of them, vs 27% of random points (any day).
- Segments flagged impassable are 17.17x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.61 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 17 mm (26% of the storm); water beside the road 1.34 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 16 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 0.73 | Maple Street | Northborough | 0.36 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 34 mm (75% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.69 | New Street | Marlborough | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 8.0 h into the storm; worst hour 44 mm (79% of the storm); water beside the road 0.49 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 44 mm; catchment 7.5 ha) (P 0.99) |
| 4 | 0.68 | Windsor Street | Marlborough | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 8.0 h into the storm; worst hour 45 mm (79% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 44 mm; catchment 24.5 ha) (P 0.98) |
| 5 | 0.62 | Hudson Street | Northborough | 0.33 m of water at peak; worst hour 28 mm (74% of the storm); water beside the road 0.47 m below its crest (design freeboard 0.30 m; P 0.12); a culvert within 100 m is overtopped |
| 6 | 0.59 | Hurley Circle | Marlborough | 0.32 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 7.5 h into the storm; worst hour 47 mm (82% of the storm); water beside the road 0.47 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 0.54 | Ramp-Solomon Pond Rd To Rt 290 Eb | Northborough | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 25 mm (72% of the storm); water beside the road 0.58 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.53 | Ramp-Rt 290 Eb To Solomon Pond Rd Nb | Northborough | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 25 mm (72% of the storm); water beside the road 0.31 m below its crest (design freeboard 0.30 m; P 0.47); a culvert within 100 m is overtopped |
| 9 | 0.52 | South Street | Berlin | 0.31 m of water at peak; worst hour 17 mm (81% of the storm); water beside the road 4.34 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.45 | Bartlett Street | Northborough | 0.29 m of water at peak; worst hour 39 mm (77% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.36 | Ripley Avenue | Marlborough | 0.27 m of water at peak; worst hour 47 mm (81% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 0.36 | Chestnut Hill Road | Southborough | 0.26 m of water at peak; worst hour 35 mm (65% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.34 | Weed Street | Marlborough | 0.26 m of water at peak; worst hour 44 mm (78% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00) |
| 14 | 0.34 | Belknap Road | Framingham | 0.26 m of water at peak; worst hour 20 mm (28% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.31 | Glen Street | Marlborough | 0.25 m of water at peak; worst hour 48 mm (82% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
