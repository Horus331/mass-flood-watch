# Road-closure prototype: oct2017cold_proto_colds1v2_oct2017cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-24T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 8,957 |
| Expected closures (sum of probabilities) | 15.8 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 13 (7.2 km) |
| Culverts overtopped / surcharged | 6 / 0 of 1328 |
| Road segments cut off from hospitals | 4 |
| Worst added trip time to a hospital | 5.3 min |
| Heaviest hour of rain | 18.4 mm |
| Flood model run time | 848 s |

## Checks against what happened

- Storm-day flood reports in the area: 6; water >= 10 cm within 100 m of 0% of them, vs 5% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 9; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.28 | East Park Terrace | Worcester | 0.24 m of water at peak; worst hour 10 mm (25% of the storm); water beside the road 0.14 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 10 mm; catchment 127.8 ha) (P 0.29) |
| 2 | 0.26 | Coolidge Road | Worcester | 0.23 m of water at peak; worst hour 14 mm (27% of the storm); water beside the road 0.23 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 17.7 ha) (P 0.81) |
| 3 | 0.25 | Cambridge Street | Worcester | 0.23 m of water at peak; worst hour 13 mm (29% of the storm); water beside the road 0.09 m above its crest (design freeboard 0.30 m; P 0.99); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 77.2 ha) (P 0.25) |
| 4 | 0.15 | Kinnicutt Road | Worcester | 0.20 m of water at peak; worst hour 12 mm (24% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00) |
| 5 | 0.14 | Ramp-Rt 395 Sb To Depot Rd | Oxford | 0.19 m of water at peak; worst hour 18 mm (33% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.07 | Route 12 | Auburn | 0.15 m of water at peak; worst hour 15 mm (29% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.05 | Wellington Street | Worcester | 0.14 m of water at peak; worst hour 13 mm (27% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99) |
| 8 | 0.05 | Murray Avenue | Worcester | 0.14 m of water at peak; worst hour 13 mm (27% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99) |
| 9 | 0.05 | Stafford Street | Worcester | 0.13 m of water at peak; worst hour 13 mm (25% of the storm) |
| 10 | 0.04 | Hampton Street | Auburn | 0.13 m of water at peak; worst hour 15 mm (29% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21) |
| 11 | 0.04 | Maybrook Place | Worcester | 0.13 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 14 mm; catchment 61.6 ha) (P 0.20) |
| 12 | 0.04 | Dewey Street | Worcester | 0.13 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99) |
| 13 | 0.04 | Parker Street | Worcester | 0.13 m of water at peak; worst hour 14 mm (28% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99) |
| 14 | 0.03 | Pakachoag Street | Auburn | 0.11 m of water at peak; worst hour 15 mm (29% of the storm) |
| 15 | 0.03 | Westbrook Road | Worcester | 0.11 m of water at peak; worst hour 12 mm (24% of the storm); water beside the road 0.01 m below its crest (design freeboard 0.30 m; P 0.97) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
