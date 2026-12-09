# Road-closure prototype: sep2023_proto_fg_L1_5m_bi

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 5 m grid, storm from 2023-09-11T16:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 234 |
| Expected closures (sum of probabilities) | 22.0 |
| Segments with closure probability >= 50% | 22 (10.8 km) |
| Further segments that may close (stream reaches the road crest) | 62 (25.9 km) |
| Culverts overtopped / surcharged | 11 / 2 of 24 |
| Road segments cut off from hospitals | 77 |
| Worst added trip time to a hospital | 16.1 min |
| Heaviest hour of rain | 88.9 mm |
| Flood model run time | 8037 s |

## Checks against what happened

- Storm-day flood reports in the area: 4; water >= 10 cm within 100 m of 75% of them, vs 67% of random points (any day).
- Segments flagged impassable are 1.09x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 1; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 9.4%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 12 | Leominster | 1.95 m of water at peak; over 30 cm for 20.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (39% of the storm) |
| 2 | 1.00 | (unnamed) | Leominster | 1.82 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 6.5 h into the storm; worst hour 84 mm (39% of the storm); water beside the road 0.36 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.99); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Leominster | 1.82 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (39% of the storm); water beside the road 3.89 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 3.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.98); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 12 | Leominster | 0.76 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (39% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Granite Street | Leominster | 1.24 m of water at peak; over 30 cm for 31.0 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (41% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Kingman Drive | Leominster | 1.47 m of water at peak; over 30 cm for 22.5 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (40% of the storm); water beside the road 2.20 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.82); a culvert within 100 m is overtopped |
| 7 | 1.00 | Adams Street | Leominster | 1.88 m of water at peak; over 30 cm for 21.0 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (39% of the storm); water beside the road 1.25 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 5.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.17); a culvert within 100 m is overtopped |
| 8 | 1.00 | Depot Square | Leominster | 1.82 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 6.5 h into the storm; worst hour 85 mm (39% of the storm); water beside the road 0.54 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 9 | 1.00 | Summer Street | Leominster | 1.82 m of water at peak; over 30 cm for 19.0 h; 30 cm reached 6.5 h into the storm; worst hour 84 mm (39% of the storm); water beside the road 0.00 m below its crest (design freeboard 0.30 m; P 0.98); a culvert within 100 m is overtopped |
| 10 | 1.00 | Union Street | Leominster | 0.69 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 6.0 h into the storm; worst hour 85 mm (39% of the storm) |
| 11 | 1.00 | Manchester Street | Leominster | 0.85 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.0 h into the storm; worst hour 87 mm (40% of the storm); water beside the road 0.50 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 12 | 1.00 | Pleasant Street | Leominster | 0.65 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 5.5 h into the storm; worst hour 87 mm (40% of the storm); water beside the road 1.19 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 2.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.87); a culvert within 100 m is overtopped |
| 13 | 1.00 | Constitution Drive | Leominster | 1.79 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 5.5 h into the storm; worst hour 81 mm (41% of the storm); a culvert within 100 m is overtopped |
| 14 | 1.00 | Exchange Street | Leominster | 1.65 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 5.5 h into the storm; worst hour 85 mm (40% of the storm); water beside the road 0.46 m below its crest (design freeboard 0.30 m; P 0.14); runoff beside / along the road at 2.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.94); culvert (Unknown): headwater 3.45 m vs road crest 2.96 m, 35.5 m3/s |
| 15 | 1.00 | Revolution Drive | Leominster | 1.81 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 5.5 h into the storm; worst hour 84 mm (41% of the storm); water beside the road 2.29 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.30); culvert (Unknown): headwater 6.54 m vs road crest 3.05 m, 37.6 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
