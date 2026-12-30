# Road-closure prototype: dec2026_28_proto_d10_dec2026_28_radar_gq

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2026-12-27T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 97.4 |
| Segments with closure probability >= 50% | 12 (6.7 km) |
| Further segments that may close (stream reaches the road crest) | 6 (4.1 km) |
| Culverts overtopped / surcharged | 56 / 1 of 10736 |
| Road segments cut off from hospitals | 165 |
| Worst added trip time to a hospital | 13.2 min |
| Heaviest hour of rain | 23.8 mm |
| Flood model run time | 3250 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 10% of random points (any day).
- MassDOT repeating flood sites in the area: 30; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.66 m of water at peak; over 30 cm for 31.9 h; 30 cm reached 28.2 h into the storm; worst hour 12 mm (12% of the storm); water beside the road 1.39 m above its crest (design freeboard 0.30 m; P 1.00); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Route 117 | Lancaster | 0.70 m of water at peak; over 30 cm for 30.8 h; 30 cm reached 29.3 h into the storm; worst hour 10 mm (13% of the storm) |
| 3 | 1.00 | Ash Street | Clinton | 1.30 m of water at peak; over 30 cm for 16.9 h; 30 cm reached 43.2 h into the storm; worst hour 10 mm (13% of the storm); water beside the road 1.09 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 1.00 | Ash Street | Clinton | 0.97 m of water at peak; over 30 cm for 9.3 h; 30 cm reached 50.8 h into the storm; worst hour 10 mm (13% of the storm); water beside the road 0.89 m above its crest (design freeboard 0.30 m; P 1.00) |
| 5 | 0.99 | Pine Grove Avenue | Bellingham | 0.53 m of water at peak; over 30 cm for 20.6 h; 30 cm reached 27.8 h into the storm; worst hour 11 mm (12% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.96 | Paine Street | Bellingham | 0.48 m of water at peak; over 30 cm for 15.4 h; 30 cm reached 28.3 h into the storm; worst hour 11 mm (13% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.86 | East Park Terrace | Worcester | 0.41 m of water at peak; over 30 cm for 24.8 h; 30 cm reached 35.3 h into the storm; worst hour 8 mm (12% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 8 mm; catchment 127.8 ha) (P 0.87) |
| 8 | 0.85 | Wrentham Road | Bellingham | 0.41 m of water at peak; over 30 cm for 14.7 h; 30 cm reached 27.9 h into the storm; worst hour 11 mm (13% of the storm); water beside the road 0.18 m below its crest (design freeboard 0.30 m; P 0.78); a culvert within 100 m is overtopped |
| 9 | 0.85 | Rogerson Crossing | Uxbridge | 0.40 m of water at peak; over 30 cm for 29.1 h; 30 cm reached 31.0 h into the storm; worst hour 9 mm (12% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.83 | Boundary Street | Marlborough | 0.40 m of water at peak; over 30 cm for 34.3 h; 30 cm reached 25.8 h into the storm; worst hour 11 mm (13% of the storm) |
| 11 | 0.73 | Bridge Street | Southborough | 0.36 m of water at peak; over 30 cm for 29.2 h; 30 cm reached 30.9 h into the storm; worst hour 12 mm (12% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.72 | Water Street | Clinton | 0.36 m of water at peak; over 30 cm for 15.8 h; 30 cm reached 44.2 h into the storm; worst hour 10 mm (13% of the storm) |
| 13 | 0.38 | Town Farm Road | Westford | 0.27 m of water at peak; worst hour 8 mm (12% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.37 | (unnamed) | Holliston | 0.27 m of water at peak; worst hour 10 mm (11% of the storm) |
| 15 | 0.36 | West Street | Wrentham | 0.26 m of water at peak; worst hour 15 mm (16% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
