# Switching the public forecast to the whole-District 3 run: checks fixed before the switch (25 Dec 2026, 09:23Z)

Asked by Mo (25 Dec 09:21Z): drop the box system and run one area the size of the whole district. Plan: the whole-District 3 Turing run
(forecast_d3, 20 m, now a shadow) becomes the public forecast; the four GitHub boxes stay only as a fallback when Turing stalls. Aim: live
before the 28 Dec storm, only if every check below passes. Nothing switches while the 24 Dec storm is on, and the frozen 24 Dec test files
are not touched. This changes coverage, not ranking: no gain on the 3 % headline (26.8 %, 33/123) is claimed from it.

Written before any flood report of the 24 Dec storm is read. The coverage counts in the table were seen before writing (they are
reproduced, not new), so check 1 is a consistency check, not a test.

## What is known now (thread check, switch_d3_equal_area.json)

| Cycle | Public likely | District likely, whole district | District likely inside the public boxes | Public likely also District likely |
|---|---|---|---|---|
| 23 Dec 18Z | 37 | 185 | 55 | 36 of 37 |
| 24 Dec 00Z | 114 | 299 | 146 | 109 of 114 |
| 24 Dec 06Z | 90 | 611 | 145 | 88 of 90 |
| 24 Dec 12Z | 251 | 697 | 298 | 240 of 251 |

So the District-wide gap is mostly area. Inside the same boxes the District run flags 1.2 to 1.6 times as many roads and holds 96 % of the
public likely roads. Likely reasons for the extra (not yet measured): water entering the box area from upstream outside the box, which a
20 km box run cannot see (same settings otherwise: forecast.yml and forecast_d3.slurm); and the 20 km / 90th-percentile rain spreading near
box edges, if the box run spreads only within its own area. Check 2 measures both.
The "about 3 times too many" line in DISTRICT.md compares the District run on spread HRRR rain with a run on radar rain (Sept 2023: 888 vs
276); the boxes use the same 20,90 spreading, so it is not a comparison of District against boxes.

## Checks (all must pass; any failure keeps the boxes as the forecast)

1. Coverage (consistency): for every 24 Dec cycle, the District run holds at least 90 % of the public likely roads inside the public boxes.
2. Cause of the extra inside the boxes: for the 24 Dec 06Z and 12Z cycles, split the District-only likely roads inside the public boxes into
   (a) within 1 km of a box edge or on a stream entering the box, and (b) the rest. Reported; no pass line, but if (b) is more than half,
   state that the difference is not mainly edge inflow.
3. Reports caught (after the 24 Dec score, located reports only, matched by segment geometry, Op note 35): inside the public boxes, at equal
   roads flagged (the District list cut to the public count by its own ranking), the District run catches no fewer located report sites
   than the public forecast; District-wide, give located report sites caught and % of roads flagged side by side. Under 5 located reports
   inside the boxes: counts only, and the check is "not failed" rather than passed.
4. On time: for each of the last 4 cycles before the switch, the District map is complete (8 of 8 members, MAP_RACE1 check: map cycle =
   meta cycle and kn max = finished members) within 4 h of the cycle's f48 posting on AWS. A cycle with a failed member counts as late unless
   7 of 8 is labelled so on the map.
5. Fallback: if Turing's health file says needs_mo, or no complete District map exists 5 h after f48, the box forecast publishes as today,
   labelled as the fallback. Tested by a dry run with the District status forced missing; the site must show the box map and the label.
6. Display: PARTIAL_HEAD1 fixed (no "0 likely" headline under 2 finished members); the whole-district map opens on an iPhone-size screen
   and on desktop with the current cycle, and towns outside nothing (all of District 3 is computed) need no "not computed" label.
7. Alert volume: the public headline would rise from 90-251 to 300-700 likely roads on these cycles. Before the switch, report it to Mo
   with the 24 Dec reports-caught and flagged-with-no-report counts side by side, so the larger count is a known choice, not a surprise.

## If the switch cannot be ready before 28 Dec
FC_ALLBOXES1 ships as agreed with Mo (all boxes on the map, towns outside the boxes labelled not computed), so the map is fixed either way.
BOX_PLACE1 then matters for the fallback.

## Amendment 1 (25 Dec 09:49Z, before any 24 Dec flood report is read; the seven checks are unchanged)
- Descriptive line added for every cycle, public and District: likely roads split into "the newest run also closes it" and "older runs
  only". On the public 25 Dec 00Z cycle, 7 of 160 likely roads are closed by the newest run (autopilot read, to reproduce).
- SPINUP_LONG1 becomes a dependency: the switched forecast would show the same lost-soil-memory fault in any storm longer than 12 h, so
  its arm A (starting cumulative rain from observed Pass2 since storm onset, opt-in) is replayed on the 25 Dec 06Z and 12Z District cycles
  with its five fixed checks before the switch is reported as ready. If it is not ready, the switch report says so, with the 25 Dec 06Z/12Z
  sizes of Op note 63.

## Results so far (09:49Z; no flood report read)
- Check 1 (coverage, consistency): passes on all four 24 Dec cycles: the District run holds 36 of 37, 109 of 114, 88 of 90 and 240 of 251
  public likely roads (95.6-97.8 %).
- Check 2 (cause of the extra inside the boxes; switch_d3_check2_edge.json): District-only likely roads inside the public boxes within 1 km
  of the boxes' outer edge: 9 of 19 (18Z), 6 of 37 (00Z), 16 of 57 (06Z), 14 of 59 (12Z). The outer 1 km of a 20 km box is about 19 % of its
  area, so edges hold somewhat more than their share but most of the extra (53-84 %) is away from the edges: the difference is not mainly
  edge inflow by this measure. Not yet split out: streams entering a box from upstream reach further than 1 km, so a stream-entry measure
  follows; the rain spreading near box edges is the other candidate.

## Amendment 2 (25 Dec 23:10Z, before any 24 Dec flood report is read; adds check 8, the switch waits for it)
Found on the 25 Dec 18Z District run: with a District 48 h forecast maximum of 0.0 mm (HRRR 18Z), the finished run (8 of 8 members) lists
9 likely and 16 possible, while the public forecast says no closures. As the public headline it would read "9 road segments likely closed in
the next 48 h" on a dry forecast. The 9 likely: closed hollows (HOLLOW1) Ash St Clinton x2 (25330 k5, 25331 k3) and East Park Terrace
Worcester (24147 k2); read as storm water still standing (all next to streams or rivers that were still high): Boundary St Marlborough
(46146 k5), Route 117 Lancaster (50340 k5), Gilboa St Douglas (46789 k2), Bridge St Southborough (32705 k2), Rogerson Crossing Uxbridge
(32147 k2), unnamed Framingham segment (235 k2). Water from the model start-up alone cannot be told apart from roads.json; the per-member
maps are needed for that (KOFN_FULL1).

8. Dry-cycle check. On a cycle whose District 48 h forecast maximum is under 2 mm, the public headline must not announce new closures.
   Roads still closed by water from the last storm are shown under their own label ("water from the last storm"), not as forecast closures;
   roads wet only from model start-up water or in closed hollows (HOLLOW1) are not shown as closures. Pass: on the 25 Dec 18Z cycle replay,
   the headline announces no new closures, the 6 storm-water roads appear under their own label, and the 3 hollows do not appear; p, k and
   the frozen 24 Dec files are unchanged. The switch to the District run as the public forecast waits for this check.

## Amendment 3 (26 Dec 06:10Z, before any 24 Dec flood report is read and before any code for it runs; how check 8 is met)
Second dry example (autopilot read, to confirm from kofn.json): the 26 Dec 00Z District run, 8 of 8 members, lists 4 likely and 5 possible on
0.0 mm of forecast rain; all 9 come from the two oldest members (25 Dec 06Z and 12Z), whose 12 h start-up plus lag still hold the storm's rain
(District max about 9 mm); the 6 newer members close no road. Likely: Ash St Clinton (2 segments), Route 117 Lancaster, Boundary St Marlborough.
Rule (DRY_CYCLE1), in the k-of-n step of the District run only (forecast_d3.slurm; the GitHub box forecast is not changed): a member's closure
counts toward k only if (i) that member's District rain from the issue time on is 2 mm or more at some town (max over the District mask of the
member's forecast total after the issue time), and (ii) the segment first reaches P >= 0.5 depth after the issue time. Closures failing (i) or
(ii) are kept in kofn.json under "left_over" (with the member list) and shown under their own label "water from the last storm", never in the
likely or possible counts or the headline.
Checks, fixed now: (a) 26 Dec 00Z replay gives 0 likely and 0 possible; (b) 25 Dec 18Z replay gives 0 likely; (c) every District cycle issued
before the 24-25 Dec rain (from 23 Dec 12Z to 24 Dec 06Z) keeps the same likely and possible lists, segment for segment. Pass needs all three.
Nothing in the frozen 24 Dec or 28 Dec files changes; the replays write to docs/proto/forecast/dry_cycle/ only. The switch waits for this.
Amendment 3, note (26 Dec 06:51Z, before any replay output exists): rule (i) is measured as the sum, over the hours ending after the issue
time, of the member's District hourly maximum rain (rainstats.npz hourly_max), an upper bound on any town's total after the issue, so the rule
leaves a closure in when in doubt; where that file is gone from scratch, the member's District hourly mean is used and the basis is printed.
Code: proto/forecast_kofn.py (ensemble --issue, off unless given; the GitHub box forecast never passes it), replays proto/dry_cycle.py
(site_readout SCRIPT=dry_cycle). The live District shadow keeps its present k-of-n until checks (a)-(c) pass.

## Amendment 4 (26 Dec 07:51Z; after the Amendment 3 replays, before any replay of the rule below and before any 24 Dec flood report is read)
Amendment 3 replays (docs/proto/turing/dry_<cycle>/kofn_dry.json, code c9ab43e48), reproduced here: (a) 26 Dec 00Z 4 likely / 5 possible to
0 / 0; (b) 25 Dec 18Z 9 / 16 to 0 / 0; (c) 23 Dec 12Z, 18Z, 24 Dec 00Z, 06Z unchanged segment for segment (81/120, 185/512, 299/399,
611/124). All three pass. Two gaps found (autopilot 07:55Z lead, checked): the left-over list of 25 Dec 18Z holds the three HOLLOW1 roads
(25330, 25331, 24147), which check 8 says are not shown; and rule (ii) also drops, in a cycle issued DURING a storm, a road already at 30 cm at
the issue hour in a member that still has rain to come (autopilot estimate: 25 Dec 06Z would fall from 68 likely to about 12-22).
MID_STORM1: in a member with 2 mm or more after the issue, a closure that fails only (ii) and is at 30 cm or more at the issue hour is
"under water at issue", not left over. Per segment, the members with a new closure and the members with it under water are counted
together; a segment not likely that reaches 2 that way is "may already be under water" (class under_water), listed apart and named in the
headline beside new closures; 1 is under_water_possible. Members with under 2 mm after the issue keep the Amendment 3 rule. Left-over
entries carry hollow=True for HOLLOW1 roads, which the site does not show.
Checks, fixed now: (a)-(c) unchanged; (d) on 24 Dec 12Z, 18Z, 25 Dec 00Z and 06Z every segment likely before is likely or under_water after
(likely_lost empty); (e) 25 Dec 18Z and 26 Dec 00Z stay at 0 likely and 0 under_water. p, k (new closures), the frozen 24 and 28 Dec files and
the GitHub box forecast are unchanged. If this is not ready before the 28 Dec issue run, the all-boxes fallback (FC_ALLBOXES1) ships instead.

## Amendment 5 (26 Dec 08:51Z; after the Amendment 4 replays, before any replay of the changes below)
Amendment 4 replays (docs/proto/turing/dry_<cycle>/kofn_dry.json, code 3971d549f), checked here: (a)-(c) pass (23 Dec 12Z to 25 Dec 00Z keep
identical lists); (e) passes (25 Dec 18Z and 26 Dec 00Z: 0 likely, 0 under_water). (d) FAILED on 25 Dec 06Z: 68 likely became 17 likely, 48
under_water and 3 lost (2787 Bellingham, 45619 West St Wrentham, 45626 Wrentham Rd Bellingham). 25 Dec 12Z (not on the check list) loses 655
Bellingham and 45628 Grove St Franklin. Pattern in all five (autopilot 08:55Z read): one member has the road under water at issue, the other
(24 Dec 18Z) reached 30 cm before the issue and is under 30 cm at it, so it went to left over. Also: 6 of the 17 likely on 25 Dec 06Z are
HOLLOW1 roads, and 42 of the 48 under_water roads are also in possible, so the page would list them twice.
Changes: (i) any upward crossing of 30 cm after the issue hour, in a member with 2 mm or more to come, is a new closure (Amendment 3's "first
reaches 30 cm" missed flood, drain, flood again). (ii) The replay prints each lost road's depth series in every member from 6 h before the
issue. (iii) A closure before the issue that has drained below 30 cm by it, in a member with rain still to come and no new crossing, is
"drained": such a road, if it reaches 2 members that way with the others, is shown as under_water_possible with that reason. This changes
check (d) after its result was seen, and is said so here: the strict (d) is still printed (likely_lost_strict) beside the changed one
(likely_lost_after_drained). (iv) hollow is tagged on likely, possible and under_water entries, display only. (v) A segment shown as under
water is not shown again under possible (display only). Lists, k, p and check (c) are unchanged by (iv)-(v).
Checks: (a)-(c), (e) unchanged; (d) on 24 Dec 12Z, 18Z, 25 Dec 00Z, 06Z and also 12Z, strict and changed both printed, pass on the changed one
only if each road it saves shows its drained series; no segment shown in two classes; selftest has a flood-drain-flood road and a drained
road. Go/no-go for the switch: 27 Dec 18Z; otherwise FC_ALLBOXES1 ships for Monday, as Amendment 4 says.

## Result of the Amendment 5 replays (26 Dec 09:52Z; docs/proto/turing/dry_<cycle>/kofn_dry.json, code 9ecaa99cb; reproduced here)
- (a) 26 Dec 00Z: 0 likely, 0 possible. (b) 25 Dec 18Z: 0 likely. (e) both: 0 under_water. (c) 23 Dec 12Z to 25 Dec 00Z (7 cycles): lists
  identical. Pass.
- (d) strict: FAILS (25 Dec 06Z loses 2787, 45619, 45626; 12Z loses 655, 45628). (d) as changed after the result (Amendment 5 iii): no road
  lost; all five are under_water_possible with a drained member, and their depth series agree (in the 24 Dec 18Z member they peak at 30-33 cm
  before the issue, are at 24-29 cm at it, and do not reach 30 cm after; autopilot read of lost_depths). Recorded as: strict failed, changed
  passed, change made after seeing the result.
- No road in two shown classes; every road in the old likely or possible list is in some class after (746 of 746 on 25 Dec 06Z, 68 of 68 on
  12Z). 25 Dec 06Z becomes 18 likely (6 of them HOLLOW1), 47 under water, 135 possible, 590 under_water_possible. Display rule fixed now:
  the headline names likely and under_water counts only; under_water_possible is a map layer, never a headline number.
- The switch itself: check 3 needs located reports from label read 1, which is due from 31 Dec 03Z (Op note 76). So SWITCH_D3 cannot pass
  before the 28 Dec storm as written, whatever checks 1-2, 4-6 and 8 show. The District run stays a shadow for 28 Dec, with the dry-cycle
  rule wired into it, and FC_ALLBOXES1 ships for Monday as "If the switch cannot be ready before 28 Dec" says. Check 7 (alert volume) will
  carry the D10 counts (Op note 78: 10 roads on radar rain against 299-697 likely) when the switch is reported to Mo.

## Note (26 Dec 15:56Z): the District run is not the whole District
Its box (128-206 km by 856-946 km, EPSG:26986) stops at x = 206 km, so Natick, Wayland, Millis and Sherborn (wholly) and parts of Framingham,
Franklin, Holliston, Medway, Sudbury, Westford and Ashland are not computed. Corrected 26 Dec 16:57Z: 5,522 of 48,350 District roads (11.4 %) are not computed; the box holds 45,099 roads, but 2,271 of them
are in towns outside District 3, so only 42,828 District roads are computed. The 3 % list of 1,353 roads is 3 % of all 45,099, outside towns included. Check 6 ("towns
outside nothing, all of District 3 is computed, need no 'not computed' label") does not hold as written: either the box is widened
(DISTRICT_EAST1, after the 28 Dec test, whose frozen lists use the present box) or those towns are labelled "not computed" on the District map.

## Note (27 Dec 07:53Z): unequal run length (TAIL_D3)
The District run stops at hour 48 (721 frames) while the public boxes run 6 more dry hours (793), so every District against box comparison in
this file, including the "20-60 % more in the same boxes" line, compared runs of unequal length; roads that close in the last 6 hours count only
for the boxes. To be redone with equal lengths after the 28 Dec test.
