# Road-closure prototype: aug2021_proto_rc_aug2021_x1_cn100_i38_c

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 699.5 |
| Segments with closure probability >= 50% | 467 (316.5 km) |
| Further segments that may close (stream reaches the road crest) | 721 (410.7 km) |
| Culverts overtopped / surcharged | 892 / 19 of 10736 |
| Road segments cut off from hospitals | 3643 |
| Worst added trip time to a hospital | 42.8 min |
| Heaviest hour of rain | 75.9 mm |
| Flood model run time | 181 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 50% of them, vs 46% of random points (any day).
- Segments flagged impassable are 4.77x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 7 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 1.18 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 29 mm (73% of the storm); water beside the road 1.06 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Framingham | 1.91 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 26 mm (63% of the storm); water beside the road 1.64 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.18); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 15.3 ha) (P 1.00) |
| 3 | 1.00 | Shrewsbury Street | Worcester | 0.95 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 24 mm (66% of the storm); water beside the road 0.87 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 127.8 ha) (P 1.00) |
| 4 | 1.00 | Route 117 | Lancaster | 0.85 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 20 mm (49% of the storm); culvert (Trib to Still River): headwater 2.66 m vs road crest 2.74 m, 15.7 m3/s |
| 5 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 1.26 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 24 mm (67% of the storm); water beside the road 1.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 24 mm; catchment 60.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | Shrewsbury Street | Worcester | 1.06 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 24 mm (66% of the storm); water beside the road 0.97 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 23 mm; catchment 127.8 ha) (P 1.00) |
| 7 | 1.00 | Stafford Street | Worcester | 0.65 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 34 mm (72% of the storm); water beside the road 0.64 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 8 | 1.00 | Cambridge Street | Worcester | 1.81 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 29 mm (74% of the storm); water beside the road 1.66 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 77.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | Route 131 | Southbridge | 1.66 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 5.5 h into the storm; worst hour 73 mm (70% of the storm); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.53); a culvert within 100 m is overtopped |
| 10 | 1.00 | Southbridge Street | Worcester | 1.36 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 28 mm (74% of the storm); water beside the road 1.30 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 28 mm; catchment 13.4 ha) (P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Route 131 | Southbridge | 1.27 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 4.5 h into the storm; worst hour 64 mm (68% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Route 131 | Southbridge | 1.51 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 5.0 h into the storm; worst hour 69 mm (69% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.21 m2/s (small cars unstable from 0.3); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.16); a culvert within 100 m is overtopped |
| 13 | 1.00 | Route 12 | Auburn | 0.91 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 33 mm (74% of the storm) |
| 14 | 1.00 | Gilboa Street | Douglas | 1.32 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 15 mm (38% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 15 | 1.00 | Stafford Street | Worcester | 0.68 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 31 mm (72% of the storm); water beside the road 0.20 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.26); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
