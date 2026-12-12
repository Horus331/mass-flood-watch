# Road-closure prototype: apr2018cold_proto_colds2v2_apr2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-04-16T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,167 |
| Expected closures (sum of probabilities) | 96.0 |
| Segments with closure probability >= 50% | 56 (36.1 km) |
| Further segments that may close (stream reaches the road crest) | 104 (69.5 km) |
| Culverts overtopped / surcharged | 144 / 3 of 1316 |
| Road segments cut off from hospitals | 589 |
| Worst added trip time to a hospital | 26.6 min |
| Heaviest hour of rain | 10.2 mm |
| Flood model run time | 722 s |

## Checks against what happened

- Storm-day flood reports in the area: 3; water >= 10 cm within 100 m of 33% of them, vs 55% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 3; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.8%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Shrewsbury Street | Worcester | 0.69 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 9 mm (20% of the storm); water beside the road 0.60 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 2 | 1.00 | Shrewsbury Street | Worcester | 0.79 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.71 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 3 | 1.00 | Boundary Street | Marlborough | 0.79 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 7 mm (16% of the storm); runoff beside / along the road at 1.2 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.57) |
| 4 | 1.00 | East Park Terrace | Worcester | 1.01 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.91 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 5 | 1.00 | Ash Street | Clinton | 1.40 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 8 mm (18% of the storm); water beside the road 1.19 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22) |
| 6 | 1.00 | Washington Street | Worcester | 0.71 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 9 mm (21% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Fantasia Drive | Worcester | 0.66 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 1.00) |
| 8 | 1.00 | Ash Street | Clinton | 1.08 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 8 mm (18% of the storm); water beside the road 1.00 m above its crest (design freeboard 0.30 m; P 1.00) |
| 9 | 1.00 | Allen Court | Northborough | 0.57 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 7 mm (17% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.99 | (unnamed) | Westborough | 0.54 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 11.5 h into the storm; worst hour 8 mm (17% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.99 | Ramp-Church St To Rt 290 Wb | Northborough | 0.54 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 9.5 h into the storm; worst hour 8 mm (20% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.99 | Martin Luther King Jr Boulevard | Worcester | 0.53 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.45 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 59.6 ha) (P 1.00) |
| 13 | 0.99 | Ramp-Rt 290 Wb To Church St | Northborough | 0.53 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 10.0 h into the storm; worst hour 8 mm (20% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.99 | Scott Street | Worcester | 0.52 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 9 mm (21% of the storm); water beside the road 0.30 m above its crest (design freeboard 0.30 m; P 1.00) |
| 15 | 0.96 | Route 20 | Northborough | 0.47 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 8 mm (18% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
