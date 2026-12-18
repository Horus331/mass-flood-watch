# Peer check: Woodwell's Leominster flood model beside Mass Flood Watch

Literature test 9 of "Model ideas from the literature". A side-by-side reading, not a score: Woodwell's map is a design-storm model, not
a record of flooding, so agreement shows two models see the same places, not that either is right.

## What Woodwell reports (written before any MFW output was compared)

Source: Woodwell Climate Research Center (2025), Climate Risk Assessment, Leominster, MA,
https://www.woodwellclimate.org/wp-content/uploads/2026/01/Woodwell-Climate-Risk-Assessment-Leominster-MA-2025.pdf
(read through a web-page reader on 18 Dec 2026; quotes as returned, some cut where the reader split long sentences).

Setup: LISFLOOD-FP at 3 m, the 24-hour 100-year storm (present day 7.3 in), Musgrave soil infiltration with NLCD impervious share, no
storm drains, results shown above 15 cm.
- p. 10: "All flood model results show flooding above 15 cm (~0.5 ft) as this is an average curb height"

Named places:
1. p. 4: "Pluvial flooding risk exists downstream of Rockwell Pond along Monoosnoc Brook."
2. p. 4: "Flooding around Whitney Field Mall and Commercial Road is also substantial with similar values of up to 3.3 ft (1m)."
3. p. 4: "Commercial Road along Whitney Field Mall was flooded during the September 2023 heavy rainfall event as well."
4. p. 4: "between Highway 12 (Central Street) and Mechanic Street/Leominster Connector." (part of a longer sentence)
5. p. 7: "the intersection of Highway 2 and 12, and the area around the Whitney Field Mall." (part of a longer sentence)
6. p. 3: "just south of the airport along Highway 2 and further south near the Leominster Connector." (part of a longer sentence)

## The comparison (fixed now)

For each named place, list the Leominster road segments within 150 m of it (OpenStreetMap names in the MFW road graph) and say whether
any of them is in MFW's top 3 % for:
- (a) the September 2023 storm, deployed run (inflow_v1 base, per-segment depth from `docs/proto/lit/segpd/`); and
- (b) the 100-year, 24-hour design storm (`design_v1`, the run closest in kind to Woodwell's).
Also list MFW's top-10 Leominster segments in each run that sit near none of Woodwell's places. Report agreements and differences in a
table; nothing in MFW changes because of it.
