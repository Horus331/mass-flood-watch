# CROSS_AREA1: MA Stream Crossing Project drainage areas against our culvert areas (2 Jan 2027 06:20Z; report only)

Source: USGS Massachusetts Stream Crossing Project data (ver. 2.0, July 2026; USGS with UMass Amherst and MassDEP; doi 10.5066/P9BL9CW4;
CC0, public domain). Read on Actions (proto/cross_area1.py, docs/proto/culverts/cross_area1_layers.json): the service has three parts,
crossing points (1,428 statewide; fields include CrosCode, DRNAREA, flood flows PK10AEP to PK02AEP, bankfull width and depth, and a
10-year design culvert), their watershed outlines (1,428) and a data dictionary (374 rows).

Checks, fixed before running (autopilot 06:00Z hand-off): (a) at least 200 District 3 crossings join, else stop; (b) middle ratio of the
two areas between 0.8 and 1.25; (c) list every crossing off by more than 3 times.

- (a) FAILS: only 10 of the 1,428 crossings lie in the District 3 box (11 watershed outlines touch it). Our crossings_all.json already
  holds this service's sites (source P, 7 in the District box), and 7 rows of culvert_area.json carry its drainage area: middle ratio to
  our A_km2 1.03, none off by 3 times. So the join itself looks right, but 10 crossings are too few to check our culvert areas, and
  the two suspect crossings of CULV_FIT1 (u137299 State Rte 56 / Leicester St, u61249 Turnpike Rd) carry no Project area.
- Stopped here as the rule says; (b) and (c) not concluded. Nothing live changed. No 3 % effect expected or claimed (NAACC sizes stay off).
- Useful later: the Project's flood-flow equations (StreamStats, in its data dictionary) could give a drainage area for any crossing, but
  that is a new method with its own check, not this one.
