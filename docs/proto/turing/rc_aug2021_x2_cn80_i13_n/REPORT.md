# Road-closure prototype: aug2021_proto_rc_aug2021_x2_cn80_i13_n

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2021-08-19T09:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 134.1 |
| Segments with closure probability >= 50% | 29 (23.7 km) |
| Further segments that may close (stream reaches the road crest) | 106 (75.0 km) |
| Culverts overtopped / surcharged | 151 / 5 of 10736 |
| Road segments cut off from hospitals | 503 |
| Worst added trip time to a hospital | 23.1 min |
| Heaviest hour of rain | 93.6 mm |
| Flood model run time | 179 s |

## Checks against what happened

- Storm-day flood reports in the area: 10; water >= 10 cm within 100 m of 0% of them, vs 12% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 2 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 0.73 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 24 mm (40% of the storm); culvert (Trib to Still River): headwater 2.49 m vs road crest 2.74 m, 14.3 m3/s |
| 2 | 1.00 | Rogerson Crossing | Uxbridge | 0.69 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 0.5 h into the storm; worst hour 20 mm (35% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Gilboa Street | Douglas | 0.62 m of water at peak; over 30 cm for 13.5 h; 30 cm reached 5.0 h into the storm; worst hour 73 mm (69% of the storm); water beside the road 0.49 m below its crest (design freeboard 0.30 m; P 0.11); a culvert within 100 m is overtopped |
| 4 | 0.97 | Richard Road | Holliston | 0.49 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 8.0 h into the storm; worst hour 72 mm (70% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.96 | (unnamed) | Holliston | 0.48 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 9.0 h into the storm; worst hour 40 mm (62% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.93 | Ash Street | Clinton | 0.45 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 17.0 h into the storm; worst hour 23 mm (43% of the storm); water beside the road 0.24 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.89 | (unnamed) | Holliston | 0.42 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 8.0 h into the storm; worst hour 55 mm (66% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.89 | Houghton Road | Princeton | 0.42 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 9.5 h into the storm; worst hour 30 mm (50% of the storm); water beside the road 0.10 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 9 | 0.88 | Prentice Street | Holliston | 0.41 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 7.5 h into the storm; worst hour 67 mm (67% of the storm); water beside the road 0.48 m below its crest (design freeboard 0.30 m; P 0.12); a culvert within 100 m is overtopped |
| 10 | 0.85 | (unnamed) | Holliston | 0.41 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 38 mm (56% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.85 | Bullard Road | Princeton | 0.40 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 10.0 h into the storm; worst hour 29 mm (49% of the storm); water beside the road 0.02 m below its crest (design freeboard 0.30 m; P 0.97); a culvert within 100 m is overtopped |
| 12 | 0.84 | Linwood Avenue | Northbridge | 0.40 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 60 mm (61% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.72 | Route 9 | Framingham | 0.36 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 2.0 h into the storm; worst hour 39 mm (55% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.72 | Route 9 | Framingham | 0.36 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 2.0 h into the storm; worst hour 38 mm (55% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.72 | Fiske Mill Road | Milford | 0.36 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 8.0 h into the storm; worst hour 58 mm (61% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
