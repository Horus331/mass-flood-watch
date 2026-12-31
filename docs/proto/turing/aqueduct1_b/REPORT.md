# Road-closure prototype: ev20150531_proto_aqueduct1_b

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 7,144 |
| Expected closures (sum of probabilities) | 11.2 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 1 / 0 of 900 |
| Road segments cut off from hospitals | 5 |
| Worst added trip time to a hospital | 3.3 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 77 s |

## Checks against what happened

- Storm-day flood reports in the area: 1; water >= 10 cm within 100 m of 0% of them, vs 8% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 8; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.25 | Landham Road | Sudbury | 0.23 m of water at peak; worst hour 0 mm (0% of the storm) |
| 2 | 0.07 | Lantern Lane | Stow | 0.15 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.06 | Union Avenue | Sudbury | 0.15 m of water at peak; worst hour 0 mm (0% of the storm) |
| 4 | 0.06 | Delaney Street | Stow | 0.14 m of water at peak; worst hour 0 mm (0% of the storm) |
| 5 | 0.05 | Peakham Road | Sudbury | 0.14 m of water at peak; worst hour 0 mm (0% of the storm) |
| 6 | 0.05 | (unnamed) | Framingham | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 7 | 0.05 | Queens Way | Framingham | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 8 | 0.05 | Hiley Brook Road | Stow | 0.13 m of water at peak; worst hour 0 mm (0% of the storm) |
| 9 | 0.03 | Chestnut Street | Hudson | 0.11 m of water at peak; worst hour 0 mm (0% of the storm) |
| 10 | 0.03 | Route 85 | Hudson | 0.11 m of water at peak; worst hour 0 mm (0% of the storm) |
| 11 | 0.03 | Cox Street | Hudson | 0.11 m of water at peak; worst hour 0 mm (0% of the storm) |
| 12 | 0.03 | Causeway Street | Hudson | 0.11 m of water at peak; worst hour 0 mm (0% of the storm) |
| 13 | 0.02 | Shay Road | Hudson | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |
| 14 | 0.02 | Route 117 | Bolton | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |
| 15 | 0.02 | Palmieri Drive | Hudson | 0.10 m of water at peak; worst hour 0 mm (0% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
