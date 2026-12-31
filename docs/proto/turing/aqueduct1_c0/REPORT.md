# Road-closure prototype: ev20150531_proto_aqueduct1_c0

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,460 |
| Expected closures (sum of probabilities) | 7.8 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 4 / 0 of 1011 |
| Road segments cut off from hospitals | 1 |
| Worst added trip time to a hospital | 3.0 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 72 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 10% of random points (any day).
- MassDOT repeating flood sites in the area: 2; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.21 | Ramp-Rt 290 Wb To Church St | Northborough | 0.22 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.21 | Ramp-Church St To Rt 290 Wb | Northborough | 0.22 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.07 | South Street | Berlin | 0.16 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.06 | Flanagan Hill Road | Sterling | 0.14 m of water at peak; worst hour 0 mm (0% of the storm) |
| 5 | 0.05 | South Street | Berlin | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 6 | 0.05 | Route 117 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 7 | 0.05 | Route 117 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 8 | 0.04 | Litchfield Street | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 9 | 0.04 | Route 12 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 10 | 0.03 | Litchfield Street | Leominster | 0.12 m of water at peak; worst hour 0 mm (0% of the storm) |
| 11 | 0.03 | Route 85 | Hudson | 0.11 m of water at peak; worst hour 0 mm (0% of the storm) |
| 12 | 0.03 | (unnamed) | West Boylston | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |
| 13 | 0.03 | Prescott Street | West Boylston | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |
| 14 | 0.03 | Cox Street | Hudson | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |
| 15 | 0.03 | (unnamed) | Berlin | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
