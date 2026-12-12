# Road-closure prototype: apr2018cold_proto_colds3v2_apr2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-04-16T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,167 |
| Expected closures (sum of probabilities) | 25.2 |
| Segments with closure probability >= 50% | 7 (3.9 km) |
| Further segments that may close (stream reaches the road crest) | 49 (37.7 km) |
| Culverts overtopped / surcharged | 17 / 2 of 1316 |
| Road segments cut off from hospitals | 38 |
| Worst added trip time to a hospital | 23.6 min |
| Heaviest hour of rain | 10.2 mm |
| Flood model run time | 451 s |

## Checks against what happened

- Storm-day flood reports in the area: 3; water >= 10 cm within 100 m of 0% of them, vs 35% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 3; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | East Park Terrace | Worcester | 0.73 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.63 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 2 | 0.98 | Shrewsbury Street | Worcester | 0.51 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.43 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 3 | 0.86 | Shrewsbury Street | Worcester | 0.41 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 9 mm (20% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 0.81 | Fantasia Drive | Worcester | 0.39 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.32 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 0.81) |
| 5 | 0.63 | Ash Street | Clinton | 0.33 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 18.0 h into the storm; worst hour 8 mm (18% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00) |
| 6 | 0.56 | (unnamed) | Berlin | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 8 mm (17% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.54 | Route 62 | Berlin | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 8 mm (17% of the storm) |
| 8 | 0.35 | Allen Court | Northborough | 0.26 m of water at peak; worst hour 7 mm (17% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.35 | Washington Street | Worcester | 0.26 m of water at peak; worst hour 9 mm (21% of the storm); water beside the road 0.10 m below its crest (design freeboard 0.30 m; P 0.91); a culvert within 100 m is overtopped |
| 10 | 0.31 | Martin Luther King Jr Boulevard | Worcester | 0.25 m of water at peak; worst hour 8 mm (20% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 59.6 ha) (P 0.31) |
| 11 | 0.29 | Nebraska Street | Worcester | 0.24 m of water at peak; worst hour 9 mm (20% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00) |
| 12 | 0.26 | Maple Street | Northborough | 0.23 m of water at peak; worst hour 7 mm (17% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.24 | Hudson Street | Northborough | 0.23 m of water at peak; worst hour 7 mm (17% of the storm); water beside the road 0.48 m below its crest (design freeboard 0.30 m; P 0.12); a culvert within 100 m is overtopped |
| 14 | 0.15 | Temi Road | Hudson | 0.20 m of water at peak; worst hour 7 mm (17% of the storm); water beside the road 0.30 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 7 mm; catchment 1.9 ha) (P 0.38) |
| 15 | 0.14 | Crescent Street | Worcester | 0.19 m of water at peak; worst hour 8 mm (20% of the storm); water beside the road 0.11 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 26.3 ha) (P 0.17) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
