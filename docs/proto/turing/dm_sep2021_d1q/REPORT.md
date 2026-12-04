# Road-closure prototype: sep2021_proto_dm_sep2021_d1q

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-09-01T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 604.6 |
| Segments with closure probability >= 50% | 335 (232.4 km) |
| Further segments that may close (stream reaches the road crest) | 522 (311.9 km) |
| Culverts overtopped / surcharged | 1003 / 13 of 10736 |
| Road segments cut off from hospitals | 3668 |
| Worst added trip time to a hospital | 32.8 min |
| Heaviest hour of rain | 24.5 mm |
| Flood model run time | 228 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 50% of them, vs 54% of random points (any day).
- Segments flagged impassable are 2.22x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 8 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.7%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Worcester | 1.00 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 20 mm (18% of the storm); water beside the road 0.88 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 77.2 ha) (P 1.00) |
| 2 | 1.00 | (unnamed) | Framingham | 1.92 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 12.0 h into the storm; worst hour 19 mm (19% of the storm); water beside the road 1.65 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 15.3 ha) (P 1.00) |
| 3 | 1.00 | Route 117 | Lancaster | 1.66 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 16 mm (16% of the storm); culvert (Trib to Still River): headwater 9.89 m vs road crest 2.74 m, 42.4 m3/s |
| 4 | 1.00 | Shrewsbury Street | Worcester | 0.97 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 12.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.88 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 127.8 ha) (P 1.00) |
| 5 | 1.00 | Shrewsbury Street | Worcester | 1.07 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 11.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.99 m above its crest (design freeboard 0.30 m; P 1.00); fast water: depth x speed 0.22 m2/s (small cars unstable from 0.3); road sag 0.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 127.8 ha) (P 1.00) |
| 6 | 1.00 | Martin Luther King Jr Boulevard | Worcester | 1.27 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 11.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.34 m above its crest (design freeboard 0.30 m; P 1.00); road sag 3.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 60.2 ha) (P 1.00); a culvert within 100 m is overtopped |
| 7 | 1.00 | (unnamed) | Leominster | 0.65 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 13.0 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 0.23 m below its crest (design freeboard 0.30 m; P 0.68); a culvert within 100 m is overtopped |
| 8 | 1.00 | Gilboa Street | Douglas | 0.80 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 5.0 h into the storm; worst hour 20 mm (16% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 9 | 1.00 | Cambridge Street | Worcester | 1.63 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 12.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.48 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.7 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 77.2 ha) (P 1.00) |
| 10 | 1.00 | Southbridge Street | Worcester | 1.12 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 19 mm (18% of the storm); water beside the road 1.06 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.2 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 19 mm; catchment 13.4 ha) (P 1.00) |
| 11 | 1.00 | Depot Street | Fitchburg | 0.67 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 0.5 h into the storm; worst hour 16 mm (18% of the storm); a culvert within 100 m is overtopped |
| 12 | 1.00 | Auburn Street | Auburn | 0.72 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 20 mm (19% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.10) |
| 13 | 1.00 | Boundary Street | Marlborough | 0.64 m of water at peak; over 30 cm for 24.0 h; 30 cm reached 0.5 h into the storm; worst hour 19 mm (19% of the storm) |
| 14 | 1.00 | Water Street | Leominster | 0.65 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 13.0 h into the storm; worst hour 19 mm (18% of the storm); a culvert within 100 m is overtopped |
| 15 | 1.00 | Meadow Road | Spencer | 0.63 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 13.5 h into the storm; worst hour 15 mm (15% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
