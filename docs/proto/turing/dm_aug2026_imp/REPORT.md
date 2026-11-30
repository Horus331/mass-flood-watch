# Road-closure prototype: aug2026_proto_dm_aug2026_imp

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2026-08-03T04:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 45,099 |
| Expected closures (sum of probabilities) | 158.5 |
| Segments with closure probability >= 50% | 44 (32.8 km) |
| Further segments that may close (stream reaches the road crest) | 178 (127.0 km) |
| Culverts overtopped / surcharged | 197 / 4 of 10736 |
| Road segments cut off from hospitals | 634 |
| Worst added trip time to a hospital | 49.7 min |
| Heaviest hour of rain | 52.5 mm |
| Flood model run time | 205 s |

## Checks against what happened

- Storm-day flood reports in the area: 3; water >= 10 cm within 100 m of 67% of them, vs 14% of random points (any day).
- Segments flagged impassable are 19.98x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 30; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 1.40 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 11 mm (39% of the storm); culvert (Trib to Still River): headwater 7.25 m vs road crest 2.74 m, 34.8 m3/s |
| 2 | 1.00 | (unnamed) | Leominster | 0.65 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 31 mm (40% of the storm); water beside the road 0.18 m below its crest (design freeboard 0.30 m; P 0.78); a culvert within 100 m is overtopped |
| 3 | 1.00 | Depot Street | Fitchburg | 0.92 m of water at peak; over 30 cm for 15.0 h; 30 cm reached 0.5 h into the storm; worst hour 26 mm (30% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); a culvert within 100 m is overtopped |
| 4 | 1.00 | Water Street | Leominster | 0.66 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 30 mm (39% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Depot Square | Leominster | 0.65 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 30 mm (39% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Commercial Road | Leominster | 0.69 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 9.5 h into the storm; worst hour 27 mm (40% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 7 | 1.00 | Kingman Drive | Leominster | 0.58 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 8.0 h into the storm; worst hour 38 mm (41% of the storm); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.48); a culvert within 100 m is overtopped |
| 8 | 0.99 | Houghton Road | Princeton | 0.54 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 8.5 h into the storm; worst hour 35 mm (42% of the storm); water beside the road 0.17 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); a culvert within 100 m is overtopped |
| 9 | 0.96 | Adams Street | Leominster | 0.48 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 32 mm (40% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.96 | Bullard Road | Princeton | 0.47 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 9.0 h into the storm; worst hour 32 mm (42% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 11 | 0.96 | Exchange Street | Leominster | 0.47 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 8.0 h into the storm; worst hour 36 mm (40% of the storm); water beside the road 0.66 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.94); a culvert within 100 m is overtopped |
| 12 | 0.94 | Ball Hill Road | Princeton | 0.46 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 8.5 h into the storm; worst hour 36 mm (41% of the storm) |
| 13 | 0.92 | Route 70 | Lancaster | 0.44 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 13.5 h into the storm; worst hour 10 mm (36% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.92 | Route 70 | Lancaster | 0.44 m of water at peak; over 30 cm for 3.0 h; 30 cm reached 13.5 h into the storm; worst hour 10 mm (36% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.92 | Constitution Drive | Leominster | 0.44 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 8.0 h into the storm; worst hour 36 mm (40% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
