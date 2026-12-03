# Road-closure prototype: aug2023b_proto_rc_aug2023b_x1_cn88_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2023-08-18T05:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 121.8 |
| Segments with closure probability >= 50% | 23 (17.3 km) |
| Further segments that may close (stream reaches the road crest) | 99 (68.4 km) |
| Culverts overtopped / surcharged | 118 / 3 of 10736 |
| Road segments cut off from hospitals | 323 |
| Worst added trip time to a hospital | 18.4 min |
| Heaviest hour of rain | 51.5 mm |
| Flood model run time | 176 s |

## Checks against what happened

- Storm-day flood reports in the area: 3; water >= 10 cm within 100 m of 33% of them, vs 15% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 0.87 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 14.5 h into the storm; worst hour 20 mm (46% of the storm); water beside the road 0.61 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 20 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | East Park Terrace | Worcester | 0.69 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 22 mm (66% of the storm); water beside the road 0.59 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 127.8 ha) (P 1.00) |
| 3 | 0.96 | Shrewsbury Street | Worcester | 0.47 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 22 mm (64% of the storm); water beside the road 0.39 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 127.8 ha) (P 0.99) |
| 4 | 0.90 | Bridge Street | Southborough | 0.43 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 26 mm (45% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.90 | Little Tree Lane | Framingham | 0.43 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 1.0 h into the storm; worst hour 22 mm (52% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.90 | Belknap Road | Framingham | 0.43 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (53% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.89 | (unnamed) | Berlin | 0.42 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 21 mm (69% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13) |
| 8 | 0.87 | Maple Street | Northborough | 0.41 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 28 mm (54% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.86 | Route 62 | Berlin | 0.41 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 22 mm (69% of the storm); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13) |
| 10 | 0.84 | Bartlett Street | Northborough | 0.40 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 0.5 h into the storm; worst hour 29 mm (54% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.76 | Shrewsbury Street | Worcester | 0.37 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 15.0 h into the storm; worst hour 22 mm (64% of the storm); water beside the road 0.29 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 127.8 ha) (P 0.99) |
| 12 | 0.71 | Belknap Road | Framingham | 0.36 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 23 mm (52% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.69 | Ramp-Solomon Pond Rd To Rt 290 Eb | Northborough | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (60% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 14 | 0.69 | Ramp-Rt 290 Eb To Solomon Pond Rd Nb | Northborough | 0.35 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (60% of the storm); water beside the road 0.37 m below its crest (design freeboard 0.30 m; P 0.32); a culvert within 100 m is overtopped |
| 15 | 0.68 | Fantasia Drive | Worcester | 0.35 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 15.0 h into the storm; worst hour 22 mm (66% of the storm); water beside the road 0.28 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 127.8 ha) (P 0.69) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
