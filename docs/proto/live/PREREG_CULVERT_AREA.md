# Culvert drainage area vs its NWM reach (pre-registered 13 Dec 2026, before any number was seen)

**Why.** The live culvert feed (`proto/live_feeds.py nwm`, `LIVE_FEEDS.md`) compares each District 3 culvert's crest capacity with the
NWM flow of the NHDPlus v2 reach it was snapped to. That flow covers the whole reach drainage. When the culvert is on a small side stream
that NHDPlus does not map, the comparison is wrong. Today two rules (`low_flow`, `side_stream`) guess this; 27 of 497 culverts are
suspects. The direct fix is the culvert's own drainage area over the reach's. Only 7 District 3 crossings have one today.

**What is computed** (`proto/culvert_area.py`, Actions workflow `culvert_area.yml`; report only, nothing in the live feed changes):

1. Ground from the 10 m lidar tiles (`data/dem10`) over the District 3 box plus 10 km, averaged to 20 m. Pits and depressions filled,
   flats resolved, D8 flow directions and accumulation (pysheds). Cells with no ground (outside the tiles) are no-data.
2. Each culvert's drainage area `A` = the largest accumulation within 30 m of its point (snapping to the stream it crosses).
   `edge` = true when any no-data cell or the grid border drains to that cell (then `A` is a lower bound).
3. For its NWM reach (`crossing_comids.json`): `TOT` = NHDPlus v2 TOT_BASIN_AREA (area at the reach outlet) and `CAT` = CAT_BASIN_AREA
   (the reach's own catchment), from USGS NLDI. `UP = TOT − CAT` is the area entering the top of the reach.
4. Class of each culvert:
   - `on_reach`: `0.5 · UP ≤ A ≤ 1.5 · TOT` (with `UP` < 0.05 km², a headwater reach: `0.2 · TOT ≤ A ≤ 1.5 · TOT`);
   - `side_stream`: `A` below that band and not `edge`;
   - `bigger_stream`: `A > 1.5 · TOT` (the culvert sits on a bigger stream than the reach it was snapped to);
   - `unknown`: `edge`, or NLDI gave no area.

**Is the method good enough to use?** Both checks, decided before the run:

- (a) The 7 District 3 crossings with a drainage area from the MA Stream Crossings / StreamStats record: median |ln(A / drn_km2)| ≤
  ln 1.5, and none off by more than 3×.
- (b) Culverts within 10 m of their reach's flowline (`snap_m` ≤ 10) are almost surely on it: at least 75 % of them are `on_reach`.

If (a) and (b) pass, the report lists which of today's 27 suspects the area confirms, which it clears, and which culverts it would add.
A change to the live suspect rule is a separate step, after the 14–15 Dec storm test, with its own entry in `CHANGELOG.md`.
If either check fails, the result says so and the live rules stay as they are.

**Note (13 Dec, before any number was seen).** The first run spent over an hour on per-reach NLDI calls and was stopped. The same
NHDPlus v2 values (TotDASqKM, AreaSqKM) are now read first from the USGS network-flowline service for the whole box, then EPA WATERS,
then NLDI. The method and the checks are unchanged.

**Note 2 (13 Dec, after check (a) was seen, before any reach area was).** No service gave the NHDPlus v2 area values from the runner
(NLDI characteristics answer 404, the flowline service returned nothing). The reach areas now come from the same flow grid as the
culvert areas: `TOT` = the largest snapped area along the reach's NHDPlus v2 flowline (from NLDI), `UP` = the snapped area 5 % of the
way down from its upper end, `CAT = TOT − UP`. A reach whose flowline touches the grid edge makes its culverts `unknown`. Using one
grid for both sides of the ratio removes the bias between the lidar and the 1:100k map. Check (a) used only the culvert areas and is
not affected; check (b) and the classes are as pre-registered.
