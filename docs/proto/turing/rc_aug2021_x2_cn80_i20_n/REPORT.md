# Road-closure prototype: aug2021_proto_rc_aug2021_x2_cn80_i20_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 228.9 |
| Segments with closure probability >= 50% | 88 (63.4 km) |
| Further segments that may close (stream reaches the road crest) | 262 (160.3 km) |
| Culverts overtopped / surcharged | 301 / 9 of 10736 |
| Road segments cut off from hospitals | 1175 |
| Worst added trip time to a hospital | 39.5 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 194 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 40% of them, vs 30% of random points (any day).
- Segments flagged impassable are 4.07x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.2%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 0.92 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (36% of the storm); culvert (Trib to Still River): headwater 2.79 m vs road crest 2.74 m, 16.3 m3/s |
| 2 | 1.00 | Cambridge Street | Worcester | 0.90 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 24 mm (88% of the storm); water beside the road 0.75 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 77.2 ha) (P 1.00) |
| 3 | 1.00 | Gilboa Street | Douglas | 0.81 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (92% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 4 | 1.00 | Auburn Street | Auburn | 0.65 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 22 mm (80% of the storm) |
| 5 | 1.00 | (unnamed) | Southbridge | 1.13 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 18 mm (89% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | (unnamed) | Southbridge | 1.16 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 18 mm (90% of the storm); culvert (Unnamed tributary): headwater 112.23 m vs road crest 0.49 m, 1.4 m3/s |
| 7 | 1.00 | Rogerson Crossing | Uxbridge | 0.84 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 0.5 h into the storm; worst hour 20 mm (83% of the storm); a culvert within 100 m is overtopped |
| 8 | 1.00 | East Park Terrace | Worcester | 0.72 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 22 mm (86% of the storm); water beside the road 0.62 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 22 mm; catchment 127.8 ha) (P 1.00) |
| 9 | 1.00 | Coolidge Road | Worcester | 0.71 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 7.5 h into the storm; worst hour 28 mm (89% of the storm); water beside the road 0.67 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.30 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 17.7 ha) (P 1.00) |
| 10 | 1.00 | Ash Street | Clinton | 1.22 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 13.5 h into the storm; worst hour 23 mm (40% of the storm); water beside the road 1.01 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 1.00 | Kinnicutt Road | Worcester | 0.67 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 6.5 h into the storm; worst hour 30 mm (85% of the storm); water beside the road 0.83 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.29 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.11) |
| 12 | 1.00 | Ash Street | Clinton | 0.90 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 15.5 h into the storm; worst hour 24 mm (40% of the storm); water beside the road 0.82 m above its crest (design freeboard 0.30 m; P 1.00) |
| 13 | 1.00 | Kansas Street | Worcester | 0.60 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 23 mm (87% of the storm); water beside the road 0.38 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.0 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 77.2 ha) (P 1.00) |
| 14 | 1.00 | Millbury Street | Grafton | 0.58 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 31 mm (89% of the storm) |
| 15 | 0.99 | Chasm Loop Trail | Sutton | 0.56 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 64 mm (91% of the storm); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 63 mm; catchment 2.0 ha) (P 0.93) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
