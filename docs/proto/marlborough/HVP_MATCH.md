# Marlborough "hydraulic vulnerability points" vs our crossings (1 Dec 2026)

Descriptive only; no model change. City layer `data/drainage/marlborough/1048_hydraulic_vulnerability_points.geojson` (162 points, one edit
date, 2026): 137 culverts (+2 misspelled), 12 pipes, 10 bridges, 1 outlet control structure; 126 public, 32 private; **106 with a size**
(round pipes in inches, boxes as "w x h" in feet) and links to plan scans. Matched to `docs/network/crossings_all_v2.json` (310 crossings
in the area) by nearest point (`hvp_match.json`).

- 72 city structures have one of our crossings within 30 m (81 within 60 m). **71 of those 72 are unsurveyed road–stream intersections
  (source U) with no size and no NAACC link**; the city layer gives a size for 48 of them.
- 81 city structures have no crossing of ours within 60 m (64 culverts, 10 pipes, 4 bridges; 22 private): mostly culverts that are not on
  a mapped stream line.
- Where sizes matter: the culvert capacity check in the live feeds (`proto/live_feeds.py`, NWM flow vs capacity), the damage and cascade
  layers (`proto/damage.py`, `proto/cascade.py`). The flood solver itself does not read culvert sizes.
- Possible use (not done; would need its own pre-registration if it touches a scored output): fill span/rise for the 48 matched Marlborough
  crossings from the city layer, and add the 64 off-network culverts as candidates for the drainage network. A development town only.
