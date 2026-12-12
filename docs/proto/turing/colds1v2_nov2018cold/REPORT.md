# Road-closure prototype: nov2018cold_proto_colds1v2_nov2018cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-11-03T02:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,168 |
| Expected closures (sum of probabilities) | 3.1 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 0 / 0 of 314 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.8 min |
| Heaviest hour of rain | 13.2 mm |
| Flood model run time | 532 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 0% of random points (any day).
- Segments flagged impassable are 125.82x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 5; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.01 | Paine Street | Bellingham | 0.06 m of water at peak; worst hour 9 mm (28% of the storm) |
| 2 | 0.01 | Pine Grove Avenue | Bellingham | 0.05 m of water at peak; worst hour 9 mm (28% of the storm) |
| 3 | 0.01 | Autumn Road | Wrentham | 0.05 m of water at peak; worst hour 10 mm (31% of the storm) |
| 4 | 0.01 | Ramp-Rt 495 Sb To Rt 140 | Franklin | 0.05 m of water at peak; worst hour 10 mm (28% of the storm) |
| 5 | 0.01 | Bazeley Avenue | Millville | 0.04 m of water at peak; worst hour 8 mm (24% of the storm) |
| 6 | 0.01 | (unnamed) | Blackstone | 0.04 m of water at peak; worst hour 8 mm (24% of the storm) |
| 7 | 0.00 | Route 121 | Wrentham | 0.04 m of water at peak; worst hour 12 mm (36% of the storm) |
| 8 | 0.00 | Route 146 | Uxbridge | 0.04 m of water at peak; worst hour 8 mm (22% of the storm) |
| 9 | 0.00 | West Street | Wrentham | 0.03 m of water at peak; worst hour 10 mm (28% of the storm) |
| 10 | 0.00 | (unnamed) | Franklin | 0.03 m of water at peak; worst hour 9 mm (26% of the storm) |
| 11 | 0.00 | (unnamed) | Uxbridge | 0.03 m of water at peak; worst hour 8 mm (23% of the storm) |
| 12 | 0.00 | Spring Street | Franklin | 0.03 m of water at peak; worst hour 10 mm (28% of the storm) |
| 13 | 0.00 | Saint Paul Street | Blackstone | 0.03 m of water at peak; worst hour 10 mm (26% of the storm) |
| 14 | 0.00 | Elm Street | Blackstone | 0.03 m of water at peak; worst hour 8 mm (24% of the storm) |
| 15 | 0.00 | Milk Street | Blackstone | 0.03 m of water at peak; worst hour 8 mm (24% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
