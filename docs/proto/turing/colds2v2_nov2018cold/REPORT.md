# Road-closure prototype: nov2018cold_proto_colds2v2_nov2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-11-03T02:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,168 |
| Expected closures (sum of probabilities) | 12.9 |
| Segments with closure probability >= 50% | 6 (4.2 km) |
| Further segments that may close (stream reaches the road crest) | 1 (0.6 km) |
| Culverts overtopped / surcharged | 20 / 0 of 314 |
| Road segments cut off from hospitals | 76 |
| Worst added trip time to a hospital | 16.8 min |
| Heaviest hour of rain | 13.2 mm |
| Flood model run time | 1182 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 25% of random points (any day).
- Segments flagged impassable are 5.47x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 5; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.3%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Pine Grove Avenue | Bellingham | 0.51 m of water at peak; over 30 cm for 8.0 h; 30 cm reached 10.5 h into the storm; worst hour 9 mm (28% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.97 | Paine Street | Bellingham | 0.49 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 9 mm (28% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.90 | (unnamed) | Blackstone | 0.43 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 8 mm (24% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.56 | Wrentham Road | Bellingham | 0.32 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 9 mm (28% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.59); a culvert within 100 m is overtopped |
| 5 | 0.55 | Ramp-Rt 495 Sb To Rt 140 | Franklin | 0.31 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 16.0 h into the storm; worst hour 10 mm (28% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.52 | (unnamed) | Bellingham | 0.31 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 10 mm (28% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.46 | Hollis Street | Uxbridge | 0.29 m of water at peak; worst hour 8 mm (22% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.45 | Railroad Street | Bellingham | 0.29 m of water at peak; worst hour 10 mm (27% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.37 | (unnamed) | Bellingham | 0.27 m of water at peak; worst hour 9 mm (27% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.27 | Bellingham Street | Mendon | 0.24 m of water at peak; worst hour 8 mm (23% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.26 | Pulaski Boulevard | Bellingham | 0.23 m of water at peak; worst hour 10 mm (27% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.17 | Cemetery Street | Mendon | 0.20 m of water at peak; worst hour 8 mm (23% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.12 | Vincent Road | Mendon | 0.18 m of water at peak; worst hour 8 mm (23% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.11 | Farm Street | Blackstone | 0.18 m of water at peak; worst hour 9 mm (25% of the storm) |
| 15 | 0.11 | Milk Street | Blackstone | 0.18 m of water at peak; worst hour 8 mm (24% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
