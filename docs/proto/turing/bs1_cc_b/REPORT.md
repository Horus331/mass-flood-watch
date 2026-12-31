# Road-closure prototype: ev20150531_proto_aqueduct1_b

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,144 |
| Expected closures (sum of probabilities) | 9.7 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 0 / 0 of 900 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 1.0 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 77 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 8% of random points (any day).
- MassDOT repeating flood sites in the area: 8; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.01 | Houghton Street | Hudson | 0.08 m of water at peak; worst hour 0 mm (0% of the storm) |
| 2 | 0.01 | Knight Road | Framingham | 0.07 m of water at peak; worst hour 0 mm (0% of the storm) |
| 3 | 0.01 | Little Tree Lane | Framingham | 0.07 m of water at peak; worst hour 0 mm (0% of the storm) |
| 4 | 0.01 | East End Road | Bolton | 0.05 m of water at peak; worst hour 0 mm (0% of the storm) |
| 5 | 0.01 | Hemenway Road | Framingham | 0.05 m of water at peak; worst hour 0 mm (0% of the storm) |
| 6 | 0.00 | Ripley Avenue | Marlborough | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 7 | 0.00 | Harry'S Way | Maynard | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 8 | 0.00 | Route 30 | Southborough | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 9 | 0.00 | Athens Street | Stow | 0.04 m of water at peak; worst hour 0 mm (0% of the storm) |
| 10 | 0.00 | Ramp-Rt 90 To Rt 30 Eb | Framingham | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 11 | 0.00 | Ramp-Rt 30 Eb To Rt 90 | Framingham | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 12 | 0.00 | Scott Drive | Framingham | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 13 | 0.00 | Lanewood Avenue | Framingham | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 14 | 0.00 | Water Row | Sudbury | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |
| 15 | 0.00 | Hurley Circle | Marlborough | 0.03 m of water at peak; worst hour 0 mm (0% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
