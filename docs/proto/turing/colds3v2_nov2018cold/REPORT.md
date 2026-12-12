# Road-closure prototype: nov2018cold_proto_colds3v2_nov2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-11-03T02:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,168 |
| Expected closures (sum of probabilities) | 3.7 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 3 / 0 of 314 |
| Road segments cut off from hospitals | 21 |
| Worst added trip time to a hospital | 10.4 min |
| Heaviest hour of rain | 13.2 mm |
| Flood model run time | 432 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).
- Segments flagged impassable are 31.46x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 5; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.15 | Pine Grove Avenue | Bellingham | 0.20 m of water at peak; worst hour 9 mm (28% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.12 | Paine Street | Bellingham | 0.18 m of water at peak; worst hour 9 mm (28% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.03 | Ramp-Rt 495 Sb To Rt 140 | Franklin | 0.12 m of water at peak; worst hour 10 mm (28% of the storm) |
| 4 | 0.03 | Wrentham Road | Bellingham | 0.11 m of water at peak; worst hour 9 mm (28% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.02 | West Street | Wrentham | 0.09 m of water at peak; worst hour 10 mm (28% of the storm) |
| 6 | 0.01 | Bazeley Avenue | Millville | 0.08 m of water at peak; worst hour 8 mm (24% of the storm) |
| 7 | 0.01 | Autumn Road | Wrentham | 0.07 m of water at peak; worst hour 10 mm (31% of the storm) |
| 8 | 0.01 | Route 121 | Wrentham | 0.06 m of water at peak; worst hour 12 mm (36% of the storm) |
| 9 | 0.01 | (unnamed) | Bellingham | 0.06 m of water at peak; worst hour 10 mm (27% of the storm); +7 min to the nearest hospital |
| 10 | 0.01 | (unnamed) | Bellingham | 0.06 m of water at peak; worst hour 10 mm (28% of the storm) |
| 11 | 0.01 | Railroad Street | Bellingham | 0.06 m of water at peak; worst hour 10 mm (27% of the storm) |
| 12 | 0.01 | Wrentham Road | Bellingham | 0.06 m of water at peak; worst hour 10 mm (28% of the storm); +7 min to the nearest hospital |
| 13 | 0.01 | (unnamed) | Blackstone | 0.05 m of water at peak; worst hour 9 mm (25% of the storm) |
| 14 | 0.01 | (unnamed) | Blackstone | 0.05 m of water at peak; worst hour 8 mm (24% of the storm) |
| 15 | 0.01 | (unnamed) | Bellingham | 0.05 m of water at peak; worst hour 9 mm (27% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
