# Road-closure prototype: ev20150531_proto_aqueduct1_c1

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,460 |
| Expected closures (sum of probabilities) | 11.8 |
| Segments with closure probability >= 50% | 4 (3.0 km) |
| Further segments that may close (stream reaches the road crest) | 1 (0.9 km) |
| Culverts overtopped / surcharged | 6 / 0 of 1011 |
| Road segments cut off from hospitals | 7 |
| Worst added trip time to a hospital | 7.3 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 75 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 15% of random points (any day).
- MassDOT repeating flood sites in the area: 2; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.1%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 0.71 m of water at peak; over 30 cm for 20.7 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm) |
| 2 | 1.00 | Water Street | Clinton | 0.59 m of water at peak; over 30 cm for 4.4 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm) |
| 3 | 1.00 | (unnamed) | Clinton | 0.59 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.57 | Boundary Street | Marlborough | 0.32 m of water at peak; over 30 cm for 0.7 h; 30 cm reached 0.5 h into the storm; worst hour 0 mm (0% of the storm) |
| 5 | 0.37 | Ramp-Rt 290 Wb To Church St | Northborough | 0.27 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.37 | Ramp-Church St To Rt 290 Wb | Northborough | 0.27 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.08 | Ash Street | Clinton | 0.16 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 0.05 m below its crest (design freeboard 0.30 m; P 0.95) |
| 8 | 0.07 | South Street | Berlin | 0.16 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.07 | Flanagan Hill Road | Sterling | 0.15 m of water at peak; worst hour 0 mm (0% of the storm) |
| 10 | 0.06 | South Street | Berlin | 0.14 m of water at peak; worst hour 0 mm (0% of the storm) |
| 11 | 0.05 | Route 117 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 12 | 0.05 | Route 117 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 13 | 0.04 | Litchfield Street | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 14 | 0.04 | Route 12 | Leominster | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 15 | 0.03 | Litchfield Street | Leominster | 0.12 m of water at peak; worst hour 0 mm (0% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
