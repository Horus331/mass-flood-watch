# Road-closure prototype: ev20150531_proto_aqueduct1_c1

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,460 |
| Expected closures (sum of probabilities) | 6.1 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 1 (0.9 km) |
| Culverts overtopped / surcharged | 0 / 0 of 1011 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 1.0 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 75 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 15% of random points (any day).
- MassDOT repeating flood sites in the area: 2; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.02 | Randall Road | Berlin | 0.09 m of water at peak; worst hour 0 mm (0% of the storm) |
| 2 | 0.01 | Houghton Street | Hudson | 0.08 m of water at peak; worst hour 0 mm (0% of the storm) |
| 3 | 0.01 | Millbrook Lane | Bolton | 0.06 m of water at peak; worst hour 0 mm (0% of the storm) |
| 4 | 0.01 | East End Road | Bolton | 0.05 m of water at peak; worst hour 0 mm (0% of the storm) |
| 5 | 0.01 | Route 140 | West Boylston | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 6 | 0.00 | Ripley Avenue | Marlborough | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 7 | 0.00 | Wilder Road | Sterling | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 8 | 0.00 | Route 12 | West Boylston | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 9 | 0.00 | (unnamed) | Sterling | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 10 | 0.00 | Route 70 | Lancaster | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 11 | 0.00 | Hurley Circle | Marlborough | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 12 | 0.00 | Grant Street | Leominster | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 13 | 0.00 | Greenland Road | Sterling | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 14 | 0.00 | Route 110 | Sterling | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 15 | 0.00 | South Meadow Road | Lancaster | 0.02 m of water at peak; worst hour 0 mm (0% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
