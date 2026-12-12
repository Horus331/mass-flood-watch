# Road-closure prototype: apr2018cold_proto_colds0v2_apr2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-04-16T11:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,167 |
| Expected closures (sum of probabilities) | 15.5 |
| Segments with closure probability >= 50% | 3 (2.0 km) |
| Further segments that may close (stream reaches the road crest) | 30 (26.3 km) |
| Culverts overtopped / surcharged | 9 / 2 of 1316 |
| Road segments cut off from hospitals | 26 |
| Worst added trip time to a hospital | 21.9 min |
| Heaviest hour of rain | 10.2 mm |
| Flood model run time | 442 s |

## Checks against what happened

- Storm-day flood reports in the area: 3; water >= 10 cm within 100 m of 0% of them, vs 3% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 3; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.78 | East Park Terrace | Worcester | 0.38 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 8 mm (20% of the storm); water beside the road 0.28 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 0.78) |
| 2 | 0.56 | (unnamed) | Berlin | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 8 mm (17% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 0.53 | Route 62 | Berlin | 0.31 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.5 h into the storm; worst hour 8 mm (17% of the storm) |
| 4 | 0.26 | Maple Street | Northborough | 0.23 m of water at peak; worst hour 7 mm (17% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.24 | Hudson Street | Northborough | 0.23 m of water at peak; worst hour 7 mm (17% of the storm); water beside the road 0.48 m below its crest (design freeboard 0.30 m; P 0.12); a culvert within 100 m is overtopped |
| 6 | 0.14 | Ramp-Rt 290 Eb To Solomon Pond Rd Nb | Northborough | 0.19 m of water at peak; worst hour 7 mm (16% of the storm); water beside the road 0.37 m below its crest (design freeboard 0.30 m; P 0.32); a culvert within 100 m is overtopped |
| 7 | 0.14 | Ramp-Solomon Pond Rd To Rt 290 Eb | Northborough | 0.19 m of water at peak; worst hour 7 mm (16% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 0.14 | Route 62 | Berlin | 0.19 m of water at peak; worst hour 8 mm (17% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.14) |
| 9 | 0.10 | Barnes Hill Road | Berlin | 0.17 m of water at peak; worst hour 8 mm (17% of the storm); water beside the road 0.80 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 10 | 0.10 | (unnamed) | Northborough | 0.17 m of water at peak; worst hour 7 mm (17% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); a culvert within 100 m is overtopped |
| 11 | 0.08 | South Street | Berlin | 0.16 m of water at peak; worst hour 7 mm (17% of the storm); water beside the road 4.36 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 12 | 0.07 | Shrewsbury Street | Worcester | 0.15 m of water at peak; worst hour 8 mm (20% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); road sag 0.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 0.18) |
| 13 | 0.07 | (unnamed) | Marlborough | 0.15 m of water at peak; worst hour 7 mm (15% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.07 | Cedar Hill Street | Marlborough | 0.15 m of water at peak; worst hour 7 mm (15% of the storm); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); a culvert within 100 m is overtopped |
| 15 | 0.07 | Solomon Pond Road | Northborough | 0.15 m of water at peak; worst hour 7 mm (16% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
