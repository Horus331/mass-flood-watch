# USGS surveyed crossings with hydraulic models: 6 of 30 in District 3 (22 Dec 2026 20:04Z; lead only, no model input)

Release: "Hydraulic models and supplementary data for 30 stream crossing sites in Massachusetts" (USGS with MassDEP; current version
doi 10.5066/P14HJGZI, which replaces the deprecated 10.5066/P9BSB3C1). It holds field-surveyed and lidar-based HEC-RAS models, survey
data and 10 / 4 / 2 / 1 % AEP flows per site. Read by proto/usgs_xing30.py (GitHub Actions), USGS_XING30.json; location map in
usgs_xing30/.

| site | town | nearest crossing in docs/network/crossings_all.json | distance | our size (NAACC) |
|---|---|---|---|---|
| 21 | Leominster | Litchfield St, Fall Brook | 8 m | none |
| 20 | Holliston | Route 16 / Washington St, Chicken Brook | 11 m | box 2.53 x 1.46 m |
| 25 | Milford | Crockett Rd, Mill River | 4 m | pipe 1.83 m |
| 22 | Milford | Spruce St, Godfrey Brook | 6 m | none |
| 8 | Brookfield | Gay Rd, tributary to Quaboag Pond | 0 m | pipe 0.52 m |
| 27 | Pepperell | Leighton St, Reedy Meadow Brook | 1 m | box 1.59 x 1.13 m |

All six are already in the model's crossing list (opened by a notch, not sized: NAACC sizes stay off, 22.4 % < 26.8 %). Use when the
culvert work comes back: compare the surveyed opening and the HEC-RAS 10 % AEP water level with the model's notch and depth at these
six, as an independent check. Nothing is changed now (feature freeze; order: 24 Dec score, HAND2, EDGE1 rerun, CAL1).
