# AQUEDUCT1: buried water-supply aqueducts burnt in as open rivers (shadow first)

Written 31 Dec 2026 04:05Z, before any v2 grid is built or run. Held-out 26.8 % (33/123) is not touched until a to d pass.

## Finding (the autopilot's, partly checked here)
- Checked in the code: sim/channels_grid.py rasterises every NHDPlus HR flowline into chan / area / width / depth / water; ftype is used
  only for 558 (lake paths). ftype 428 (pipeline) is never dropped.
- Checked in our own readout (docs/proto/turing/river_base1_step0c): 8 of the 20 Framingham roads (300, 302, 15393, 28034, 33711, 45459,
  45501, 46356) have class (c) start water within 100 m at exactly 0.318 m, the code's start depth 0.3 x 0.30 x A^0.213 at A = 377 km2.
- Not checked from here (the USGS service and the flowline file can't be reached from this session): that 20 ftype 428 features lie in
  the District box, 8 of them over 50 km2 (318, 377, 507 km2), about 84 km, along the Cosgrove / Wachusett / Hultman / Weston aqueduct
  routes. The v2 build below prints them, so it checks this.
- Not explained: Ash Street 25330 / 25331 (Clinton) are about 1.7 km from the Cosgrove line (autopilot's measure).

## Steps and marks (fixed now)
a. New grid channels30_v2 beside the old one (nothing deleted): drop ftype 428 lines with area over 50 km2 or area 0; keep the small 428
   pieces (0.1 to 5.6 km2), which may be piped brooks. The build prints each dropped feature (name, fcode, area, length). Marks: every
   changed cell lies on a dropped line; area at cells not on a dropped line is unchanged (count any that change, e.g. where a dropped line
   crosses a river, and list them).
b. Zero-rain run, Framingham box, START_POOL1 arm 1 set-up (start water ON, LF_BASEFLOW_WATER=1) with v2. Pass: 5 or fewer of the 20
   roads close. 10 or more: the aqueduct is not the source. 6 to 9: partial, report.
c. If b passes, RIVER_BASE1 Amendment 2's (d)-only arm is not needed (its marks stay as written if it was queued); RIVER_BASE1 step 2
   starts from full rivers with v2; b is also run on the Clinton box.
d. The 15 practice storms, v2 with today's settings: 3 % rate, red-line rate and share flagged beside bw0_v1. Mark: share of roads within
   60 m of the dropped lines inside each run's top 3 % at or below 9 % (the autopilot counts 18 % in bw0_v1, 2 storms). Under 5 points on
   the 3 % rate is noise; no gain claimed.
e. Live only after a, b and d pass, with a CHANGELOG entry. Also check crossings whose upstream area was read from the area grid beside a
   dropped line (culvert sizing) and finegrid_nest entries.

## Step a result (channels.yml run 52897483678, 31 Dec 03:58Z; uploaded to data/channels30_v2, data/channels30 untouched)
- 41 ftype 428 lines dropped statewide, 145.0 km. In and near District 3 they include the named Cosgrove Aqueduct (318 km2) and
  unnamed 428 lines at 318, 377 and 507 km2 (fcode 42803), the Quabbin Aqueduct (area 0), and a 1,347 km2 piece (1.4 km). This
  confirms the autopilot's reading that aqueduct lines carry large drainage areas (its 20-feature count was for its own box).
- Marks: area unchanged at every cell off the dropped lines (0 changed): holds. Every changed cell on a dropped line: does NOT hold as
  written, 5,968 changed cells of which 53 lie off the rasterised lines; the likely reason is the bankfull water buffer the build draws
  around lines wider than a cell (the 1,347 and 507 km2 pieces), not checked cell by cell.
- Also seen: the rule drops a few short 428 pieces that carry river names outside District 3 (Housatonic River 0.13 km, Little River
  0.25 km, Middle Branch Westfield River 0.07 km; probably pipes or siphons at dams). Inside District 3 runs they change nothing, but
  before any live use the rule must keep named river pieces so no river is cut.
- Step b queued (aqueduct1_b: START_POOL1 arm 1 set-up, start water on, LF_CHANNELS=channels30_v2).

## Amendment 1 (31 Dec 05:00Z, before step b lands and before any step d run)
- Step b is read as written; the roads that still close are listed with their distance to a dropped line. Only 8 of the 20 lie within
  100 m of one (river_base1_step0c), so a partial result (6 to 9) is possible and is written as partial.
- Step d as written uses today's settings (LF_BASEFLOW_WATER=0, rivers over 50 km2 start empty), so it only tests the dry ditches.
  A second arm d2 is added: v2 grid with start water ON (LF_BASEFLOW_WATER=1). Marks for d2, fixed now: the Framingham false roads
  close in 5 or fewer places in the practice storms where they closed before; the practice 3 % score is no more than 1 place below
  11 of 40; red-line rate and share of roads flagged printed beside; river flow at the gauges printed (gauge output on), reported, not a
  pass mark (steady river flow is probably still missing). Under 5 points is noise; no gain claimed; held-out 26.8 % untouched.
- Before any live use: keep ftype 428 pieces that carry a river name, and check the 53 off-line changed cells one by one.

## Step b result (aqueduct1_b, landed 31 Dec ~05:30Z; reproduced from docs/proto/turing/aqueduct1_b/seg.json)
- PASSES: 0 of the 20 Framingham roads close (mark: 5 or fewer); highest P on the 20 is 0.012 (0.999 in START_POOL1 arm 1). In the
  whole box 0 of 7,144 roads are at P >= 0.5 (61 in arm 1); the highest anywhere is 0.248 (segment 45475, Landham Road, Sudbury).
- Start water was on (the autopilot reads 1.040 million m3 in the box at hour 24, against 0.233 in arm 1b). So the 12 roads farther
  than 100 m from a dropped line cleared too; inferred, not traced: their water came off the aqueduct ditches. RIVER_BASE1 Amendment 2's
  (d)-only arm is not needed. Limits: one box, no rain, 20 m.

## Step c marks (31 Dec 06:00Z, fixed before the runs)
- Clinton box 175000,898000,195000,918000 (Ash Street 25330 / 25331 near its centre; the Wachusett Reservoir in it), zero rain, START_POOL1
  arm 1 set-up. Run c1: v2 grid, start water on. Run c0: live grid (channels30), LF_BASEFLOW_WATER=0 (today's setting).
- Pass: Ash Street 25330 and 25331 stay under P 0.5 in c1, and no road in the box is at P >= 0.5 in c1 that is under 0.5 in c0. If Ash
  Street closes in c1, it has its own cause and start water stays off there.

## Before steps d and d2
- Rebuild the grid as channels30_v3: drop ftype 428 only where it carries no river name (keep Housatonic, Little River, Middle Branch
  Westfield and any other named river piece), and list the 53 off-line changed cells one by one, so the practice runs use the final grid.
- d and d2 on one pin, gauge output on; d2 is compared with open_base_v1 as well as bw0_v1 (d2 differs from open_base_v1 by the grid only).

## For step e (live use)
- Readers that name data/channels30 directly and ignore LF_CHANNELS (autopilot's list, not traced): proto/damage.py, sim/colab/lf_inflow.py,
  proto/edge_inflow.py, proto/hand2.py, proto/depth/sgc2_step0.py, sim/colab/w4_flood_gpu.py. Any the forecast or a scored list uses must
  read the same grid before v2 or v3 goes live.

## v3 grid and the d / d2 runs (31 Dec 07:05Z, before any d run)
- channels30_v3 (channels.yml run 52911656867): 37 ftype 428 lines dropped, 144.4 km; named river pieces kept (the named lines dropped are
  the Cosgrove, Quabbin, Springfield and Wild Cat aqueducts). The 53 changed cells off the dropped lines are listed in the build log: all
  53 are cells that were open water and are not any more, with no channel and no area change, i.e. the bankfull water buffer of the
  dropped wide lines. Area unchanged at every cell off the lines.
- Why the earlier runs printed no gauge flow: the gauge files (docs/proto/obs/gauges_<storm>.json, added 18 Dec) are not in pin
  45adfa29. New pin 9f506ce3 = 45adfa29 plus the LF_CHANNELS opt-in (3 lines of w9) plus the 15 storms' gauge files (data only); kept
  reachable from main by a merge that changes no file.
- Plans: proto/turing/plans/open_aq1_d.json (v3, LF_BASEFLOW_WATER=0) and open_aq1_d2.json (v3, LF_BASEFLOW_WATER=1), the 15 storms of
  open_bw0_v1, all else unchanged; results docs/proto/events_open/aq1_d_v1 and aq1_d2_v1. Marks as written in steps d and Amendment 1.
- No edge inflow is used in these runs (none in the plans). Before any run with inflow (RIVER_BASE1 step 2), lf_inflow.py and
  edge_inflow.py must read the same grid (the autopilot finds the aqueduct areas, 377 and 507 km2, in two District edge entries), and
  docs/proto/depth/inflow_prep (built 21 Dec, before EDGE1) is rebuilt with EDGE1 and v3 before any use.

## Step c result (aqueduct1_c0 07:22Z, aqueduct1_c1 07:24Z; reproduced from seg.json): FAILS as written
- First half holds: Ash Street stays open in c1 (25330 P 0.079, 25331 P 0.001).
- Second half fails: 4 roads are at P >= 0.5 in c1 and under 0.5 in c0 (c0 has 0 of 4,460): 50340 Route 117 Lancaster (P 1.00),
  45406 Water Street Clinton (0.998), 834 unnamed Clinton (0.998), 46146 Boundary Street Marlborough (0.571). The autopilot reads that
  all four pass 30 cm within 0.5 h, with no rain. The mark is not moved. No live use of start water.
- Lead (the autopilot's, inferred, BRIDGE_START1): the river's own start water read on the road beside a bridge (an NBI bridge within
  8, 36 and 31 m of 50340, 45406 and 46146; 834 has a pedestrian crossing at 69 m); 50340, 45406, 46146 are CHRONIC8 roads. c1 and c0
  differ in both grid and start water, so c alone can't say which did it.

## Step c2 (control) marks, fixed 31 Dec 08:05Z before it runs
- Clinton box, no rain, live grid channels30, LF_BASEFLOW_WATER=1, all else as c1. If 3 or 4 of the 4 roads close too, river start water
  is the cause and the grid change is cleared of it; 0 or 1, the new grid is the cause; 2, partial. Ash Street printed.
- d2 report adds: these 4 roads, and the count of roads closed at frame 1 or 2 in each storm.

## Step c2 result (aqueduct1_c2, landed 09:46Z; reproduced from seg.json)
- By its fixed marks: RIVER START WATER IS THE CAUSE of the 4 riverside closures, and the v3 grid is cleared of them: all 4 (50340, 45406,
  834, 46146) are at P >= 0.5 in c2 too (1.00, 0.998, 0.998, 1.00). Ash Street stays open (25330 P 0.079, 25331 0.001).
- Counts at P >= 0.5 of 4,460 roads: c0 0, c1 4, c2 27. c1's 4 are a subset of c2's 27; the other 23 (347, 368, 2828, 18658, 27680,
  29604, 30447, 33183, 46162, 47188, 47190, 47199, 48130, 48133, 48136, 48137, 49594, 49596, 52039, 52057, 52104, 52109, 52581) clear with
  the v3 grid, as in Framingham. Step c still fails as written; no live start water. Limits: one box, no rain, 20 m.

## Step d result (aq1_d_v1, 15 of 15; v3 grid with today's setting LF_BASEFLOW_WATER=0)
- With the 15 swapped into base_v1: official 3 % rate 11/40 = 27.5 % (bw0_v1 the same), red-line 1/40 (the same), flags 121 of 291,105
  (the same), crowd 16.4 of 195 (bw0_v1 15.8). Every storm's official numbers equal bw0_v1's. No gain claimed. The near-line share mark
  (roads within 60 m of the dropped lines inside the top 3 %, at or below 9 %) is not computed yet: the dropped line geometry has to be
  read on Turing.
- River flow (gauge files now in the pin; docs/proto/events_open/aq1_d_v1/gauges_peak.json): at 16 gauge-storms the modelled peak flow is a
  median 6 % of the measured peak (0.0 to 9.4 m3/s against 1.2 to 58.6). These boxes take no river inflow from upstream and start the
  rivers empty, so this is expected to be low; it says the rivers carry almost no flow in these runs. Reported, not a mark.

## BRIDGE_START1 step 0 marks (written 31 Dec 10:05Z, no solver run)
- For 50340, 45406, 46146 and 834 in c1's first frame: the road points over 30 cm, whether each point's 20 m cell is a channel cell,
  the start level against the lidar road crest, and the distance to the NBI bridge. If the wet points are channel cells under a bridge
  deck, the mend is in the road reading (deck height at NBI crossings; no channel-cell water read on deck points), not in the start water.
- Marks for that mend, if made: 0 of the 4 close in c1 with no rain; no road without a bridge within 60 m changes in one saved storm;
  Route 117's low ground away from the deck is read as it is (it may really flood). No 3 % gain claimed; 26.8 % untouched.

## ROAD_LINES1 correction (31 Dec 11:05Z, found by the autopilot, reproduced)
- docs/site/data/forecast_d3/network.json holds 160,887 pieces for 45,148 roads (26,374 roads have more than one piece). road_lines() in
  proto/river_base1.py kept only the last piece of each id, so BRIDGE_START1 step 0 (bridge_start1_step0) and RIVER_BASE1 step 0c
  (river_base1_step0c, the per-road table of Amendment 2) saw only part of most roads (50340: 1 of 14 pieces; 45406: 1 of 6; 46146: 1 of
  9; 834 has 1 piece and is whole). Their per-road results are withdrawn until rerun. Not affected: seg.json closures and the b, c0, c1,
  c2 counts (they do not use road_lines), and the class totals of step 0b (whole-box counts).
- Mend: all pieces kept per id; the distance is the smallest over the pieces, never joining one piece's end to the next one's start.
  Marks checked before the rerun: (1) the box of each of the 4 roads equals the box in docs/graph_segments.json (0 m off for all four);
  (2) nearest NBI bridge to the whole line: 50340 8 m (Route 117 over the Nashua), 45406 4 m (Bolton Rd over the Nashua), 46146 3 m
  (Boundary St over the Assabet), 834 200 m (Grove St); the autopilot's 36 and 31 m were to road points, not lines; (3) selftest: one
  piece gives the same result as before, and a gap between pieces is not bridged. Reruns queued: bridge_start1_step0b, river_base1_step0d.
- Lead for the mend (the autopilot, read on 834 in the first readout, which is whole): 4 of its 6 wet cells are channel cells at
  107.33 m with the ground beside the road at 112 to 120 m, i.e. the river under a crossing read as road water; its nearest NBI bridge
  is 200 m away, so a mend must also use height (road crest several metres above a channel cell), not only NBI points.

## Step d2 result (aq1_d2_v1, 15 of 15, landed 11:42Z; v3 grid, start water on; reproduced)
- With the 15 swapped into base_v1: official 3 % rate 11/40 = 27.5 % (unchanged; bw0_v1 and d the same), red-line 1/40, flags 122 of
  291,105 (d 121), crowd 17.6 of 195 (d 16.4, bw0_v1 15.8). No gain. Recorded as: no gain, no live start water, unless the near-line
  share (still owed) changes that.
- River peaks at 16 gauge-storms: median 20 % of measured (d 6 %), best 71 %. Start water helps river flow, but the rivers are still far
  too low; these boxes take no upstream inflow.
- The autopilot reports two roads at P 1.00 in d2 and not in d, both Framingham, ev20180302: 161 (unnamed) and 26359 Queens Way. Their
  closing frame, channel cells and road height are owed (need the run folders on Turing), as are the frame 1-2 counts per storm.

## Per-road table after ROAD_LINES1 (river_base1_step0d, replaces step0c's)
- Class (c) start water within 100 m at 0.318 m (the start depth at 377 km2): 300 (93 cells), 302 (48), 15393 (16), 16329 (22, 0.307 m),
  28034 (15), 33711 (112), 45459 (77), 45501 (25), 45502 (1), 46341 (41), 46356 (27): 11 of the 17 roads found in network.json, not 8.
  None near: 13823, 20776, 27813, 46350, 52428, 52497. (3 of the 20 ids are not in network.json.)

## BRIDGE_START1 step 0 result after ROAD_LINES1 (bridge_start1_step0b, landed 11:11Z)
| road | cells within 30 m | wet (>= 30 cm) | wet on channel cells | wet within 60 m of an NBI bridge | highest ground on the road |
|---|---|---|---|---|---|
| 50340 Route 117 | 225 | 41 | 39 | 10 | 84.13 m |
| 45406 Water St | 95 | 9 | 5 | 9 | 92.63 m |
| 46146 Boundary St | 140 | 8 | 6 | 8 | 78.58 m |
| 834 | 19 | 6 | 4 | 0 | 119.95 m |
- So a mend at NBI bridge points alone can't work: on Route 117, 31 of the 41 wet cells are away from the bridge (a channel beside
  the road). The autopilot adds, not reproduced here: at every one of the 64 wet cells another cell of the same road within 45 m is dry
  and stands 0.9 to 12.1 m above that water.
- Mend to test (road reading, not the solver), marks fixed now before any code: a road point on a channel cell, or on a cell at channel
  level, counts only if the water surface reaches the lidar height of the road itself at that point. Pass: 0 of the 4 close in c1 with
  no rain; no road point off a channel or its level neighbours changes in one saved storm; Route 117 may still close when water reaches
  its own surface. Caveat: 'dry and higher within 45 m' is from 20 m cells, not a surveyed deck. No 3 % gain claimed; 26.8 % untouched.

## Near-line share (step d mark; aqueduct1_near60, proto/aqueduct1_near.py; road lines with all pieces)
- 2,510 channel cells in District 3 are in channels30 and not in v3; 227 roads lie within 60 m of them, 1,796 in a 300-1500 m ring.
  Over the 15 practice storms (266 near road-storms, 2,318 ring road-storms), share inside each run's top 3 %:
  base_v1 42.1 % (ring 4.1 %), bw0_v1 21.1 % (4.7 %), d 15.4 % (4.9 %), d2 15.0 % (4.9 %). Saved: aqueduct1_near60/share.json.
- The step d mark (9 % or less) FAILS: the v3 grid halves the near-line share again, but those roads are still about 3 times as likely
  to be in the top 3 % as roads farther away. Possible reasons, not tested: real low ground along the aqueduct routes; or the road-stream
  crossings file (docs/network/crossings_all.json) was built from flowlines that include the aqueducts, so notches are still cut where
  roads cross an aqueduct line (w9 opens a notch at every crossing). v3 stays off live. No gain: d and d2 are 11/40.
- First look at the crossings lead (31 Dec 13:10Z): docs/network/crossings_all.json holds at least 95 road crossings named on an
  aqueduct (Quabbin 64, Springfield 17, Cosgrove 10, Wild Cat 3, plus 1 'Aqueduct Trail'); crossings on the unnamed 377 / 507 km2
  aqueduct lines can't be picked out by name (their drainage area field is empty). w9 opens a notch at each, so v3 alone still leaves
  these cuts. Next: list the crossings within 20 m of a dropped line (from the grid difference) and run b once more without them.

## Amendment 2 (31 Dec 14:10Z): control by crossing class, and the crossings lead
- The autopilot's 14:00Z read sets a fairer control: roads near the dropped lines have more stream crossings. With the ring's own top 3 %
  rate per crossing class (aqueduct-named, named stream, unnamed or unknown, none) one expects 30.0 of 266 near road-storms (11.3 %);
  d has 41 (15.4 %), d2 40, bw0 56 (expected 28.7). About 11 road-storms are left unexplained in d (27 in bw0). Post hoc and small;
  roads repeat across storms. The 9 % mark stays FAILED as written; it is not moved.
- Step f (read only, Turing job aqueduct1_xing20): list the District 3 crossings within 20 m of a dropped cell, with the distance to the
  nearest channel kept in v3 and the stream class (proto/aqueduct1_near.py crossings). The lead = unnamed, aqueduct-named or unnamed-less
  crossings more than 60 m from any kept channel.
- Marks, fixed now, for any later run that removes the lead crossings' notches (none queued; it needs its own opt-in first):
  no named-stream crossing removed; the Clinton and Framingham no-rain boxes keep 0 new closures; the near-line share is compared with
  the ring by class (the expected count above), not with a flat 9 %; the practice set keeps 11 of 40 or better, red-line 1 of 40 or
  better, 122 or fewer roads flagged. No 3 % gain is claimed from it; the 26.8 % held-out number is untouched.

## Step f result and Amendment 3 (31 Dec 16:05Z)
- aqueduct1_xing20b: 127 District 3 crossings lie within 20 m of a dropped cell; 103 are the lead (over 60 m from any channel kept in v3):
  78 with no stream name, 25 named as aqueducts, no named brook. All 103 are from the USGS crossings list (no NAACC survey, no drainage
  area). Read as roads passing over the buried aqueduct, not stream crossings (inferred).
- The autopilot's 16:00Z read (aq1_d_v1, 15 storms, post hoc): near roads with a lead crossing 23 of 130 road-storms in the top 3 % (9.0
  expected from the ring by class); near roads without one 18 of 136 (13.3 expected); roads whose only crossing is a lead one 12 of 99,
  against 1.3 % for ring roads with no crossing. Nine distinct roads, nearly all from ev20150531 and ev20180302; depths 1-12 cm, P at most
  0.04: ranking places, not closures. About 14 of 1,850 top 3 % places; no 3 % gain expected.
- Opt-in LF_XING_SKIP=<json> (sim/colab/w9_lisflood.py): no notch at the listed crossings. List: docs/proto/calib/aqueduct1_lead_xings.json
  (103 ids, fixed now). Not live. It rides with the next practice batch as its own arm (no separate batch), apart from any other change.
- Extra mark, fixed before any run: roads whose only crossing is a lead one at 4 or fewer of 99 road-storms in the top 3 %. The Amendment 2
  marks stand; the failed 9 % mark stays failed.

## BRIDGE_START1 road-height mend, code (31 Dec 16:40Z)
- Opt-in PROTO_CHAN_CREST=1 in proto/prototype.py (default off; post-processing only, no solver change): a road point on a cell that
  touches a water / channel / carved cell and stands at most PROTO_CHAN_LEVEL_M (default 1.0 m) above the lowest such neighbour reads
  depth above the road's own 10 m lidar crest (z_raw_max10), as Interstates already do. Points on water / channel cells stay dropped.
  Selftest of chan_level_cells passes. Every other road point is read as before by construction.
- Re-reads queued on Turing, no new solve (run_storm POST_AS opt-in): bs1_cc_c1 (Clinton no-rain, the c1 run) and bs1_cc_b (Framingham
  no-rain, the b run). Marks as fixed above: 0 of the 4 (50340, 45406, 834, 46146) close in c1; Ash Street open; Framingham 0 of 20;
  no practice storm before these pass. Known risk, written now: the documented culvert failures sit beside channels, so the practice
  batch may lose sites; that is what its arm will show. No 3 % gain claimed; 26.8 % untouched.

## BRIDGE_START1 mend: no-rain re-reads (31 Dec 17:05Z) and the practice arm marks
- bs1_cc_c1 (Clinton no-rain, c1 run re-read): roads at P >= 0.5 go from 4 to 0 (50340, 45406, 834, 46146); P lowered on 314 roads,
  raised on none (reproduced from seg.json; the autopilot read the same). bs1_cc_b (Framingham no-rain): 0 of 7,144 before and after, so
  that box could not fail. The written marks pass, with two limits the autopilot raised: the mend covers 13 % of the Clinton road points
  and 17 % of Framingham's (far wider than 4 roads), and a dry run can't show whether it hides real floods. Code read, not tested: it
  counts ponds and carved cells as well as channels, uses a 1.0 m level tolerance, and the 10 m crest may be a bank, not the road.
- Practice arm, re-posts of kept runs, no solve: cc_base_v1 (open_base_v1, live setting), cc_bw0_v1 (the 15 start-in-rain storms, live
  setting), cc_d2_v1 (aq1_d2). Scored like the 11 / 40 practice number: base storms from cc_base_v1, the 15 swapped from cc_bw0_v1.
  prototype.py, score_v2.py and segpd_dump.py differ from the pins only by opt-ins that are off here, so the parents need no re-post.
  Each storm also writes chan_crest.json (covered points, median and 90th percentile of the 10 m crest above the 20 m ground).
- Marks, fixed before reading: the live-setting arm keeps 11 of 40 official or better and red-line 1 of 40 or better, with 121 or fewer
  roads flagged; no official place held at 3 % is lost through this rule alone; if the median crest offset on covered points is over
  0.5 m, compare with a road-line height (rebuild branch, road_heights.npz) before any further step. The d2 arm is read the same way
  against d2 (11 of 40, red-line 1, 122 flags) and for roads 161 and 26359 (ev20180302). No 3 % gain claimed; not live; 26.8 % untouched.

## BRIDGE_START1 practice arm, first read (31 Dec 19:10Z; cc_base_v1 still running)
- The 15 start-in-rain storms: official 3 % hits 4.0 to 2.4 (live setting, cc_bw0_v1) and 4.0 to 2.2 (cc_d2_v1); flags 1 to 0 and 2 to 0;
  crowd 4.6 to 6.8 and 6.4 to 6.2. With base_v1 unchanged that is 9.4 of 40 against the mark of 11: the mark FAILS unless cc_base_v1 gains
  1.6 hits on the other storms. Lost through the rule: EV20150531-003 (a wrong pin, LABEL_AUDIT1) and EV20150531-004 Bent Road (road only
  on the frozen key). The autopilot adds: the rule replaces about two thirds of the 3 % list, mostly with roads under 1 cm.
- Recorded as failing; off; no more runs on it once cc_base_v1 is read. Note for any later try: the crest only for the closure chance,
  the ranking left on the old depth, with new marks.

## BRIDGE_START1 closed (31 Dec 22:10Z)
- Full arm (cc_base_v1, 62 storms, with cc_bw0_v1 for the 15; reproduced with score_v2's own hits): old key official 11.0 to 5.8 of 40,
  red-line 1 to 0, flags 121 to 14; crowd 15.8 to 25.2 of 195 (not a registered measure). The mark (11 of 40 or better) FAILS.
- On the frozen A1-A2 key (LABEL_AUDIT1): 1 to 2 of 7 official places. The one gain is Route 9 at Route 126 (ev20150929), whose roads
  hold less water with the rule (17 to 10 cm) and rise only because the rule empties the top 3 % list of other roads; not better physics.
- BRIDGE_START1 is closed and off. No more runs and no variant. 26.8 % untouched.
- Note (1 Jan 08:05Z, RISE_RATIO1): the river figures above (modelled peaks a median 6 % / 20 % of measured) are top over top in flow.
  Where a river already ran high before the rain this flatters the model; later flow readouts print rise over rise beside it
  (proto/score.py top_and_rise_ratio).

## Arm ready, not queued (2 Jan 2027 08:15Z)
- Plans: proto/turing/plans/open_base_v1_xs.json (73 tasks) and open_bw0_v1_xs.json (15 tasks): each parent's settings exactly, plus
  LF_XING_SKIP=docs/proto/calib/aqueduct1_lead_xings.json (103 ids, fixed 31 Dec). Results go to events_open/base_v1_xs and bw0_v1_xs;
  scored like the 11 / 40 practice number (base storms from base_v1_xs, the 15 start-in-rain storms from bw0_v1_xs).
- No-rain boxes on the live grid and live start-water setting: Clinton = aqueduct1_c0 (kept run) against aqueduct1_c0_xs; Framingham
  has no live-grid no-rain run yet, so aqueduct1_blive (parent) and aqueduct1_blive_xs are both in the draft.
- Queue entries: docs/proto/calib/aqueduct1_xs_jobs_draft.json (14 jobs). PIN is set at submission to a main commit that holds the
  opt-in and the list. It goes with the next practice batch, as Amendment 3 says, not as a batch of its own.
- Marks, as fixed on 31 Dec and unchanged: no named-stream crossing removed (the 103 hold none); the two no-rain boxes keep 0 new
  closures (P >= 0.5) against their parents; the practice set keeps 11 of 40 official or better, red-line 1 of 40 or better, 122 or
  fewer roads flagged; roads whose only crossing is a lead one at 4 or fewer of 99 road-storms in the top 3 %; the near-line share is
  read against the ring by class, not a flat 9 %. Reported at 3 % of roads with the red-line rate and share flagged beside it. No 3 %
  gain claimed; held-out 26.8 % (33 of 123) untouched.

## HELD (2 Jan 2027 12:55Z)
- Mo's rule of 2 Jan (no new ideas or model improvements until a working version is proven against the simplest baselines): the arm is not queued. Plans and draft stay as they are; nothing deleted.
