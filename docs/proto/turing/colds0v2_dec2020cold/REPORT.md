# Road-closure prototype: dec2020cold_proto_colds0v2_dec2020cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-12-25T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,918 |
| Expected closures (sum of probabilities) | 4.6 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 0 / 0 of 780 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 2.3 min |
| Heaviest hour of rain | 9.1 mm |
| Flood model run time | 359 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 6% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.02 | Mason Road Extension | Dudley | 0.10 m of water at peak; worst hour 8 mm (13% of the storm) |
| 2 | 0.02 | Freeman Avenue | Webster | 0.10 m of water at peak; worst hour 6 mm (10% of the storm) |
| 3 | 0.02 | Village Drive | Southbridge | 0.10 m of water at peak; worst hour 7 mm (13% of the storm) |
| 4 | 0.02 | Village Drive | Southbridge | 0.10 m of water at peak; worst hour 7 mm (13% of the storm) |
| 5 | 0.01 | Lakeside Avenue | Webster | 0.08 m of water at peak; worst hour 6 mm (10% of the storm) |
| 6 | 0.01 | Manchaug Road | Sutton | 0.08 m of water at peak; worst hour 6 mm (11% of the storm) |
| 7 | 0.01 | Old Southbridge Road | Dudley | 0.07 m of water at peak; worst hour 7 mm (12% of the storm) |
| 8 | 0.01 | Hayden Pond Road | Dudley | 0.06 m of water at peak; worst hour 8 mm (14% of the storm) |
| 9 | 0.01 | Ramp-Depot Rd Eb To Rt 395 Nb | Oxford | 0.06 m of water at peak; worst hour 6 mm (12% of the storm) |
| 10 | 0.01 | Healy Road | Dudley | 0.06 m of water at peak; worst hour 7 mm (12% of the storm) |
| 11 | 0.01 | Muggett Hill Road | Charlton | 0.06 m of water at peak; worst hour 8 mm (15% of the storm) |
| 12 | 0.01 | (unnamed) | Oxford | 0.06 m of water at peak; worst hour 7 mm (12% of the storm) |
| 13 | 0.01 | Cortis Road | Dudley | 0.06 m of water at peak; worst hour 7 mm (12% of the storm) |
| 14 | 0.01 | Putnam Hill Road | Sutton | 0.06 m of water at peak; worst hour 7 mm (11% of the storm) |
| 15 | 0.01 | Old Worcester Road | Charlton | 0.06 m of water at peak; worst hour 8 mm (15% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
