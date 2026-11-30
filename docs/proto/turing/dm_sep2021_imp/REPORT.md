# Road-closure prototype: sep2021_proto_dm_sep2021_imp

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-09-01T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 643.3 |
| Segments with closure probability >= 50% | 370 (247.7 km) |
| Further segments that may close (stream reaches the road crest) | 586 (358.4 km) |
| Culverts overtopped / surcharged | 1031 / 15 of 10736 |
| Road segments cut off from hospitals | 3928 |
| Worst added trip time to a hospital | 32.9 min |
| Heaviest hour of rain | 24.5 mm |
| Flood model run time | 366 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 60% of them, vs 57% of random points (any day).
- Segments flagged impassable are 2.14x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 7 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.8%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 2.07 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 10.0 h into the storm; worst hour 19 mm (19% of the storm); water beside the road 1.80 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Worcester | 1.07 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 13.0 h into the storm; worst hour 20 mm (18% of the storm); water beside the road 0.96 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 77.2 ha) (P 1.00) |
| 3 | 1.00 | Route 117 | Lancaster | 1.66 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 16 mm (16% of the storm); culvert (Trib to Still River): headwater 9.69 m vs road crest 2.74 m, 41.9 m3/s |
| 4 | 1.00 | Shrewsbury Street | Worcester | 1.01 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.93 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 127.8 ha) (P 1.00) |
| 5 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 1.39 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 10.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.46 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 60.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 6 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 0.63 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 10.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.33 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 60.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | Shrewsbury Street | Worcester | 1.12 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 11.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.04 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.22 m2/s (small cars unstable from 0.3); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 127.8 ha) (P 1.00) |
| 8 | 1.00 | Gilboa Street | Douglas | 0.86 m of water at peak; over 30 cm for 20.0 h; 30 cm reached 4.5 h into the storm; worst hour 20 mm (16% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 9 | 1.00 | Cambridge Street | Worcester | 1.71 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 11.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.56 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 77.2 ha) (P 1.00) |
| 10 | 1.00 | Southbridge Street | Worcester | 1.19 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 13.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.13 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 13.4 ha) (P 1.00); a culvert within 100 m is overtopped |
| 11 | 1.00 | Concord Street | Worcester | 0.64 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.47 m below its crest (design freeboard 0.30 m; P 0.13); a culvert within 100 m is overtopped |
| 12 | 1.00 | Auburn Street | Auburn | 0.76 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 12.5 h into the storm; worst hour 20 mm (19% of the storm); water beside the road 0.45 m below its crest (design freeboard 0.30 m; P 0.15) |
| 13 | 1.00 | Depot Street | Fitchburg | 0.74 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 0.5 h into the storm; worst hour 16 mm (18% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Boundary Street | Marlborough | 0.68 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 19 mm (19% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12) |
| 15 | 1.00 | Quinsigamond Avenue | Worcester | 0.68 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 14.0 h into the storm; worst hour 19 mm (18% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
