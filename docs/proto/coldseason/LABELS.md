# Winter storm road sites (labels for check 3), built 12 Dec 2026 before any winter replay finished

`python proto/coldseason.py labels` writes `proto/data/labels_<storm>_reports.csv` from the flood reports in `docs/proto/obs/catalog_cold.json`.

- **Sources:** NWS Local Storm Reports and NCEI Storm Events, as stored in the catalogue. Each named road (or road pair) became one site. I wrote the 30 geocode queries by hand from the report texts (`docs/proto/obs/labels_geocode_queries_cold.json`).
- **Placement:** OpenStreetMap through `label_geocode.yml` (tags `_cold`, and `_cold2` for a retry after Overpass errors). Where OSM failed twice, the MassGIS road names in `docs/graph_segments.json` were used. A road pair goes at its crossing. A single road goes at its vertex nearest the report point, marked `town` quality (300 m match radius) when the road is longer than 1.5 km.
- **Left out:** the Tyngsborough sinkhole (not a flood), and vague reports ("sections of Route 9 in Shrewsbury and Westborough", "near the pumping station"). Two sites could not be placed: Route 20 at Grafton Street in Worcester (the nearest named point is 5.6 km from the report) and Greenland Street in Sterling (no match in OSM or MassGIS).
- **Result:** 28 sites across 8 storms. Development storms: apr2018 has 1 site and nov2018 has 2. Held-out storms: mar2014 2, oct2014 4, oct2017 12, oct2017b 4, jan2018 2, dec2020 2.
- **Times:** `time_local` = report time UTC−4, the label-file convention that `validate_points.py` reads.

With 28 sites the roads check is noisy. That is why check 3 is a no-worse test (bootstrap 2.5th percentile ≥ −0.03) and not an improvement test.
