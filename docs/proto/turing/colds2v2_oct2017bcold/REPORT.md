# Road-closure prototype: oct2017bcold_proto_colds2v2_oct2017bcold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-29T21:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 6,630 |
| Expected closures (sum of probabilities) | 167.9 |
| Segments with closure probability >= 50% | 128 (95.9 km) |
| Further segments that may close (stream reaches the road crest) | 135 (79.7 km) |
| Culverts overtopped / surcharged | 251 / 8 of 914 |
| Road segments cut off from hospitals | 926 |
| Worst added trip time to a hospital | 31.8 min |
| Heaviest hour of rain | 14.5 mm |
| Flood model run time | 671 s |

## Checks against what happened

- Storm-day flood reports in the area: 2; water >= 10 cm within 100 m of 100% of them, vs 76% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 7; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 1.9%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 2.19 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 12 mm (17% of the storm); water beside the road 1.92 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.93); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 1.00 | Coolidge Street | Sherborn | 0.79 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 11 mm (16% of the storm); a culvert within 100 m is overtopped |
| 3 | 1.00 | Route 135 | Natick | 0.86 m of water at peak; over 30 cm for 14.5 h; 30 cm reached 1.5 h into the storm; worst hour 11 mm (17% of the storm); a culvert within 100 m is overtopped |
| 4 | 1.00 | Route 126 | Bellingham | 0.66 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 13 mm (16% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 126 | Bellingham | 0.66 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 13 mm (16% of the storm); a culvert within 100 m is overtopped |
| 6 | 1.00 | Route 109 | Medway | 0.67 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 12 mm (16% of the storm); culvert (Chicken Brook): headwater 4.73 m vs road crest 3.35 m, 22.7 m3/s |
| 7 | 1.00 | Route 135 | Natick | 0.76 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 11 mm (16% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.27); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 11 mm; catchment 68.8 ha) (P 0.14); a culvert within 100 m is overtopped |
| 8 | 1.00 | Main Street | Ashland | 1.14 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 12 mm (17% of the storm); runoff beside / along the road at 1.0 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.47); a culvert within 100 m is overtopped |
| 9 | 1.00 | Irving Street | Framingham | 0.64 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 11 mm (16% of the storm); a culvert within 100 m is overtopped |
| 10 | 1.00 | Village Street | Medway | 0.84 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 12 mm (16% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); culvert (Chicken Brook): headwater 4.50 m vs road crest 2.32 m, 23.3 m3/s |
| 11 | 1.00 | Middlesex Street | Millis | 1.03 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 12 mm (17% of the storm); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.14); culvert (Bogastow Brook): headwater 5.09 m vs road crest 3.57 m, 32.2 m3/s |
| 12 | 1.00 | (unnamed) | Ashland | 0.74 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 12 mm (17% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20) |
| 13 | 1.00 | (unnamed) | Natick | 0.75 m of water at peak; over 30 cm for 18.0 h; 30 cm reached 0.5 h into the storm; worst hour 11 mm (16% of the storm); culvert (Indian Brook): headwater 39.29 m vs road crest 1.22 m, 5.7 m3/s |
| 14 | 1.00 | Cottage Street | Medway | 0.69 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 8.5 h into the storm; worst hour 12 mm (16% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.59); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.31); culvert (Unknown tributary to chicken brook): headwater 7.48 m vs road crest 1.31 m, 0.7 m3/s |
| 15 | 1.00 | Beech Street | Bellingham | 0.74 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 13 mm (16% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
