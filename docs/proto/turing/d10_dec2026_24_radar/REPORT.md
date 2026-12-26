# Road-closure prototype: dec2026_24_proto_d10_dec2026_24_radar

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2026-12-23T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 92.2 |
| Segments with closure probability >= 50% | 10 (6.1 km) |
| Further segments that may close (stream reaches the road crest) | 13 (8.0 km) |
| Culverts overtopped / surcharged | 43 / 1 of 10736 |
| Road segments cut off from hospitals | 136 |
| Worst added trip time to a hospital | 13.2 min |
| Heaviest hour of rain | 15.6 mm |
| Flood model run time | 2922 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 10% of random points (any day).
- MassDOT repeating flood sites in the area: 30; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 0.82 m of water at peak; over 30 cm for 21.8 h; 30 cm reached 38.2 h into the storm; worst hour 10 mm (11% of the storm); water beside the road 0.55 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 9 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Ash Street | Clinton | 0.89 m of water at peak; over 30 cm for 12.9 h; 30 cm reached 47.2 h into the storm; worst hour 6 mm (8% of the storm); water beside the road 0.68 m above its crest (design freeboard 0.30 m; P 1.00) |
| 3 | 0.99 | Ash Street | Clinton | 0.56 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 56.6 h into the storm; worst hour 6 mm (8% of the storm); water beside the road 0.48 m above its crest (design freeboard 0.30 m; P 1.00) |
| 4 | 0.99 | Route 117 | Lancaster | 0.55 m of water at peak; over 30 cm for 28.7 h; 30 cm reached 31.4 h into the storm; worst hour 7 mm (9% of the storm) |
| 5 | 0.95 | Rogerson Crossing | Uxbridge | 0.47 m of water at peak; over 30 cm for 29.2 h; 30 cm reached 30.9 h into the storm; worst hour 12 mm (12% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.86 | East Park Terrace | Worcester | 0.41 m of water at peak; over 30 cm for 20.2 h; 30 cm reached 39.9 h into the storm; worst hour 7 mm (9% of the storm); water beside the road 0.31 m above its crest (design freeboard 0.30 m; P 1.00); road sag 4.3 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 7 mm; catchment 127.8 ha) (P 0.86) |
| 7 | 0.64 | Pine Grove Avenue | Bellingham | 0.34 m of water at peak; over 30 cm for 19.5 h; 30 cm reached 32.5 h into the storm; worst hour 9 mm (9% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.52 | Gilboa Street | Douglas | 0.31 m of water at peak; over 30 cm for 27.8 h; 30 cm reached 32.3 h into the storm; worst hour 12 mm (12% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.52 | Water Street | Clinton | 0.30 m of water at peak; over 30 cm for 8.2 h; 30 cm reached 51.9 h into the storm; worst hour 6 mm (8% of the storm) |
| 10 | 0.52 | (unnamed) | Oxford | 0.30 m of water at peak; over 30 cm for 0.6 h; 30 cm reached 59.5 h into the storm; worst hour 8 mm (8% of the storm); water beside the road 0.41 m below its crest (design freeboard 0.30 m; P 0.24); a culvert within 100 m is overtopped |
| 11 | 0.46 | Paine Street | Bellingham | 0.29 m of water at peak; worst hour 8 mm (9% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.44 | Millbury Street | Grafton | 0.29 m of water at peak; worst hour 8 mm (9% of the storm) |
| 13 | 0.32 | Village Drive | Southbridge | 0.25 m of water at peak; worst hour 8 mm (8% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.30 | Wrentham Road | Bellingham | 0.25 m of water at peak; worst hour 9 mm (9% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.30 | Boundary Street | Marlborough | 0.25 m of water at peak; worst hour 7 mm (8% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
