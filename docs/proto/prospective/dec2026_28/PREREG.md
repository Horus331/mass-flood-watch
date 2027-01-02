# 28-29 Dec 2026 storm: third cold-season forward test, wet start (written 21 Dec 2026, ~03:30Z, before any HRRR cycle covers it)

From the autopilot hand-off of 20 Dec 20:45Z, checked by the thread. At writing, the ECMWF 00Z ensemble of 20 Dec gives a 34 % chance of
25 mm or more in 24 h on 28 Dec (Ashland) and 16 % of 50 mm or more; 32 % and 15 % on 29 Dec (Bolton). No HRRR cycle reaches 28 Dec.
If no HRRR cycle up to 27 Dec 18Z meets the forecast gate for 28-29 Dec, this test lapses and is recorded as "no storm".

Nothing here changes the live model, the map or any setting.

## Why

It follows the 24 Dec storm by four days, so the ground will be wetter than the model's fixed normal start (AMC II). The model already
runs low on water at gauges (DEPTH1). This is a clean, forward test of whether a wet start (AMC III) ranks roads better.

## Rules (the 24 Dec rules, docs/proto/prospective/dec2026_24/PREREG.md with its amendments, unless stated)

1. Issue cycle, ranking run, top 3 % list, CRITICAL.csv lists (a)-(d), scorer, 30 m match, report sources and crowd tiers: as for 24 Dec,
   written to this storm's own archive folder.
2. Storm period and report window: from the issue cycle to 12 h after the last hour with radar over 2 mm anywhere in District 3.
   Reports dated after the 24 Dec window closes and before this window opens count for neither storm. The 24 Dec end time is copied here
   when that storm is scored.
3. Wet-start arm: the live box forecast's issue member already runs a wet band (AMC III) beside normal (AMC II). Both are scored on the same
   located reports inside the boxes: the 3 % rate and the red-line rate, with the share of roads flagged beside each.
4. Ground at the issue cycle (descriptive): 5-day radar rain, NWM top-soil percentile, CFGI, SNODAS snow water.
5. Labels read twice, as for 24 Dec: storm end + 5 days, and when NCEI Storm Events publishes December.

## What it can decide

Nothing on its own. Fewer than 5 located reports: counts only. One storm never adopts a wet start; this storm joins the CAL1 tuning set as
a wet-start storm, and AMC III is judged only through CAL1 under docs/proto/scoring/MEASURE.md.

## Operations notes

Operations note 1 (25 Dec 17:50Z; before any rain of this storm; descriptive additions, no change to rules 1-5):
- NWS (forecast discussion 25 Dec 06:32Z, autopilot read): rain Sunday night into Monday, 4-8 h of heavy rain, 1-3 in, locally more on
  the east slopes of the Worcester Hills, on rivers already high. Outlook 25 Dec 13:51Z: District mean 37.4 mm on 28 Dec, town max 46.0.
- Member coverage (descriptive, as D3 of the 24 Dec test): for each issue cycle, the number of the 8 members whose window holds at least
  80 % of that cycle's own storm rain is written before the storm, from each cycle's rain files. A first read from the outlook's 6 h means
  (autopilot): issue 26 Dec 18Z 1; 27 Dec 00Z 2; 06Z 3; 12Z 4; 18Z 4; 28 Dec 00Z 4-5. So the likely count can rise through the weekend
  from coverage alone.
- Frozen lists for every candidate issue run (27 Dec 12Z, 18Z and 28 Dec 00Z, and any later cycle that rule 1 could pick), each copied
  to this storm's archive folder when its run finishes, as Op note 33 of the 24 Dec test: rule 1 picks the cycle by radar onset.
- Wet-start arm (rule 3): the issue member's existing wet-band (AMC III) road list is frozen beside the normal list. Scored for both:
  sites caught at 3 %, the traffic-fair score (top 3 % inside each of ten traffic groups), red-line rate and % of roads flagged.
- Labels: the reading and location rules of docs/proto/rank/LABELS_OPEN_AUDIT.md Amendments 1-2 apply (a seeclickfix.com link is crowd;
  NWS reports of flood types only; no main breaks; no road-centre placement). The 24 Dec reports end where that window ends (rule 2).
- Closed hollows: likely counts are reported with and without HOLLOW1 segments beside each other; nothing is removed from scored lists.

Operations note 2 (25 Dec 18:51Z; before any rain of this storm):
- Freeze files (rule 1, Op note 1): .github/workflows/freeze28.yml writes, for every District readout top3pct_<cycle> of 26-28 Dec, a dated
  folder docs/proto/archive/dec2026_28_freeze/<cycle>/ with top3pct.csv, CRITICAL.csv and FREEZE.json; list (a) and gate towns are read
  from this storm's archive folder once storm_archive.py makes it (FREEZE.json names the source; before that, list (a) is empty and says
  so). The 26 Dec cycles are a dry run. The git commit time of each folder is its freeze time.
- Rule 4 ground line also records each gauge's flow at the issue cycle against its pre-24 Dec flow (rivers may still be high).

Operations note 3 (25 Dec 19:50Z; before any rain of this storm; descriptive):
- NWS Boston forecast discussion, 25 Dec 2:15 PM EST (autopilot read): rain from late Sunday night, steadiest Monday morning to afternoon.
  NBM chances for 28 Dec 12Z to 29 Dec 12Z: over 90 % for 1 inch, 35-60 % for 2 inches, up to 30 % for 3 inches. WPC marginal risk for
  most of southern New England. Soils will not dry out and some rivers may still be in flood when rain starts.
- Our outlook (25 Dec 13:51Z): District mean 37.4 mm on 28 Dec, at most 48 mm in 24 h, 31 towns over the gate, so the gate should trip.
- Rule 4 ground line: ground.json read "dry, P5 3.1 mm" on 25 Dec with a 5-day window ending 24 Dec 12Z (GROUND_LAG1). Its first reading
  whose window holds the 24 Dec storm is checked to read wet before it is quoted at the issue cycle.

Operations note 4 (25 Dec 20:48Z; before any rain): as Op note 73 of the 24 Dec test, every list also reports the share of road length it
flags and its hit rate at 3 % of road length, beside the 3 %-of-segments headline (LEN_BUDGET1).

Operations note 5 (25 Dec 22:00Z; before any rain; descriptive): the outlook issued 21:18Z has risen to a District mean of 48.6 mm, at most
54.3 mm in 24 h and 73 towns over the gate (Op note 3: 37.4 mm, 48 mm, 31 towns); WPC marginal; ECMWF 12Z chance of 25 mm up to 98 %, of
50 mm up to 56 % (autopilot read). HRRR reaches only Sunday 1 PM so far. Ground reads wet in ground.json (AMC III, 76.5 mm in 5 days,
window to 25 Dec 12Z), so the Op note 3 ground check is met at this reading; rechecked at the issue cycle.

Operations note 6 (26 Dec 16:59Z; before any rain; adds numbers beside the headline, no list change): the 24 Dec Op note 79 rule for roads the
model never computed applies here too: beside each headline, (i) all located District 3 reports, a report on an uncomputed road counted as a
miss, and (ii) only reports on computed roads, with the same reports and roads for every list, the static list included. For the District run
the uncomputed roads are the 5,522 east of x = 206 km; for rule 3 (box arms) a report outside every box is already outside the scored set, and
the count of located reports outside the boxes is stated beside it. If the public box limit changes before the issue cycle (EAST_BOX1), it is
logged here first.

Operations note 7 (26 Dec 19:58Z; before any rain; descriptive): the outlook issued 19:07Z is lower: District mean 39.7 mm on Mon 28 Dec (50.4 at
14:19Z), wettest town Natick 47.8 mm, 49 towns over the gate (73 before); NWS Flood Watch unchanged, 28 Dec 12Z to 29 Dec 12Z. Natick is one of
the four towns east of the box limit; the public box limit is unchanged (EAST_BOX1 passed its checks but is not live), so a report in Natick,
Wayland, Millis or Sherborn falls outside every box unless EAST_BOX1 is logged here before the issue cycle.

Operations note 8 (26 Dec 21:50Z; before any rain; descriptive): the outlook issued 21:32Z is up again: District mean 55.1 mm on Mon 28 Dec (39.7 at
19:07Z), wettest town Wayland 61.3 mm (Natick about 58 by 2-hourly sums), at most 35.1 mm in 6 h (28 Dec 18Z to 29 Dec 00Z), 73 towns over the
gate; WPC slight; NWS Flood Watch 28 Dec 12Z to 29 Dec 12Z and a High Wind Watch. Wayland and Natick are among the wettest towns and lie
outside every public box while the box limit is unchanged (EAST_BOX1 not live). For each frozen cycle of this storm the count of roads with
P(close) >= 0.5 but ranking score 0 (deep already at rain onset, 24 Dec Op note 81) is also given, with the score when they are put at the top.

Operations note 9 (27 Dec 03:53Z; before any rain; descriptive, no list or rule change):
- District shadow run, cycle 27 Dec 00Z (landed 03:38Z): 0 likely, 33 possible, no missing hours, 73 towns over the gate, rain mean total 64.8 mm,
  max 81.9 mm (autopilot's direct HRRR read: mean 59.7 over a wider box, max 81.9 near Webster/Oxford, up to 53 mm in the run's last 6 h).
  The run ends 29 Dec 00Z while the rain is at its heaviest: closed roads per hour are 0 until hour 45, then 1 (h46), 8 (h47), 34 (h48), and the
  hourly mean rain is highest in the last hour (9.9 mm). So the 33 is a floor for this storm, not its forecast.
- For each later cycle of this storm the same three numbers are given: roads closed in the last frame, one hour before it, and the last
  hour's mean rain. Op note 8 check for this cycle: all 33 roads at P >= 0.5 are in its top 3 % list, so none is deep at onset with score 0
  (20 of the 33 are in Worcester). HRRR was about 1.5 times the radar on 24 Dec; the NBM outlook of 01:31Z reads 55.1 mm mean, Wayland 61.3.
- The 00Z public box run and the freeze job for 2026122700 were still queued on GitHub at this time (runner backlog); checked when they land.

Operations note 10 (27 Dec 04:55Z; before any rain; a file added beside the freeze, no list or rule change):
- The 2026122700 freeze is complete for lists (c) and (d) (1,353 listed, lowest score 9 cm, onset frame 504 = 28 Dec 06Z after the 12 h spin-up),
  but lists (a) and (b) are empty (a 0, b 0, gate towns 0) because no 28 Dec storm archive exists yet, and a freeze is never rewritten.
  List (a) is already kept beside the freeze folders by critical24.py extras (list_a_upto_<cycle>.csv). FREEZE_B1: extras now also writes
  list_b_upto_<cycle>.csv (the MassDOT repeat-flood sites in the archived gate towns), new files only, for this test only. Where the ranking
  run's freeze has an empty list (a) or (b), the scorer uses the newest list_a_upto / list_b_upto snapshot written before the first report,
  and says so. Checks: selftest passes; the three existing freeze folders are unchanged.
- Public 00Z box run: its flood jobs started about 03:53Z, 1.5 h after its gate job (02:26Z); GitHub runners were shared with rebuild jobs
  (6 running at 04:55Z beside 12 forecast flood jobs). See SLOTS1.

Operations note 11 (27 Dec 07:53Z; before any rain; descriptive, no list, rule or setting change for this storm):
- TAIL_D3: the District run and the public boxes do not run the same length. The District job exports HOURS=48, and w9_lisflood.py adds the
  6 dry drain-down hours only when HOURS is unset, so the District run has 721 frames (12 h spin-up + 48 h) and the boxes 793 (+ 6 h). Same in
  the 26 Dec 12Z and 18Z cycles. For 27 Dec 00Z, same member, inside the four public boxes (autopilot read): public 39 roads at P >= 0.5, District
  4, shared 3; 36 of the 39 first close after frame 720, after the District run has ended. So District counts are low partly for this reason,
  most for members whose rain is still falling at hour 48.
- Not fixed for this storm: forecast_d3.slurm is not changed mid-test, and a fix needs its own checks (frames up to 720 identical, nf 793,
  run time). Every District against box comparison for this storm states the unequal length. Earlier comparisons of the two (SWITCH_D3,
  the "20-60 % more in the same boxes" line) also compared runs of unequal length and are marked so in SWITCH_D3_PREREG.md.
- Public 00Z box run landed 07:20Z: 0 likely, 39 possible, no missing hours, 73 towns over the gate. Mean box rain by member (autopilot read):
  00Z 81.9 mm, 26 Dec 18Z 15.9, 12Z 2.5, the other five 0.0. Only 1 of 8 members reaches the storm, so "likely" (2 of 8) cannot be above 0 in
  this cycle whatever the water does (Op note 1 expected 2 covering members).

Operations note 12 (27 Dec 08:50Z; before any rain; descriptive, no list or rule change):
- HRRR 27 Dec 06Z (autopilot's direct read): 65.7 mm District mean to 29 Dec 06Z, max 106.5 mm near 42.00 N 71.79 W (Webster/Dudley); about
  half fallen by 28 Dec 22Z, heaviest hours 22Z to 00Z at about 7 mm/h. Over the hours both cycles cover (to 29 Dec 00Z) 06Z is lower than 00Z,
  51.8 against 57.8 mm mean; the higher 06Z total comes from its longer window, not from more rain in the same hours.
- Reading rule for this storm: results of the 00Z and 06Z cycles are floors for roads fed by rivers, because they end only hours after half the
  rain (in the rebuild's 24 Dec run, 66 % of basins had not reached 90 % of peak outflow by then); together with TAIL_D3 (Op note 11), cycles are
  compared only over the same valid hours. Where the heaviest hour falls is not stable between cycles (top 3 % of the 1 km grid by heaviest hour:
  6 % shared between 00Z and 06Z over the same hours; by storm total 52 %), so a road flagged in one cycle only is weak evidence.
- The 06Z public run's gate finished 07:59Z and its first flood job started 08:01Z (SLOTS1 eased: the rebuild is on 4 machines since 08:44Z).

Operations note 13 (27 Dec 09:52Z; before any rain; two control lists added, no existing list or rule changed) (MAP10_28):
- Why: the District top 3 % is mostly the same map whatever the storm (autopilot 10:00Z: 27 Dec 06Z shares 1,068 of 1,353 with the 24 Dec
  06Z issue list and 1,022 with this storm's own 00Z cycle; chance about 41). So the storm run is judged against fixed lists too.
- List (e): the top 1,353 roads of docs/proto/design/roads_10yr.csv (version on main since 20 Dec, commit ee22933f4) by peak_depth_m, inside the
  45,099-road District roster, ties broken by lowest segment id (7 roads tie at the cut, 0.216 m): controls/list_e_map10_top3.csv.
  List (f): the 24 Dec 06Z issue top 3 % list reused unchanged (freeze/2026122406/top3pct.csv of the 24 Dec archive, sha256 f04aa62e749128f4):
  controls/list_f_dec24_06z_top3.csv. Both 1,353 unique roads in the roster; (e) and (f) share 1,127. The 10-year map has no eastern tiles,
  like the District run box.
- Both are scored on the same located reports and the same computed roads as the ranking run: all roads, similar traffic, by length, red-line
  rate and share of roads flagged. The ranking run's hits are also split into roads shared with (e) and roads only the storm run lists.
- Reading, fixed now: descriptive for one storm. The storm run adds value over a fixed map only if its hits minus list (e)'s hits have a range
  above 0, pooled over fresh storms. Fewer than 5 located reports: counts only.

Operations note 14 (27 Dec 11:56Z; before any rain; a list named, no list or rule changed):
- The rebuild task's frozen forecast for this storm: branch claude/mfw-rebuild-m4iag0, commit a581a739f (27 Dec 10:57Z), file
  flood/results/fc2026122706/order.csv (52,470 roads with rank_score, water, deepest_cm; sha256 of the file 9f38a0fa5bae879a). Its 3 % list is
  1,574 roads (of its own 52,470-road roster). It is scored beside lists (a)-(f) on the same located reports, with all roads, similar traffic,
  by length, red-line rate and share flagged. The autopilot rebuilt its scores from the committed water files (largest difference 0.00005).
- Expect no verdict from this storm alone: with the same weights, 73 % of the rebuild's 3 % list stays if the fixed 10-year water replaces
  Monday's water, and 69 % with the 24 Dec water, so only about a quarter to a third of its roads can tell the lists apart.

Operations note 15 (27 Dec 12:55Z; before any rain; descriptive, no list or rule changed):
- Public 27 Dec 06Z cycle (landed 12:33Z): 9 likely, 44 possible, no missing hours, the first likely roads for this storm. 2 of 8 members reach
  the storm (box mean rain: 06Z 90-112 mm, 00Z 75-87, 18Z 14-19, 12Z 2-5, the four short hourly members 0), so "likely" here means both agree.
- Public against District: the four boxes cover about 4 % of Worcester, where the District trial has 20 of its 28 likely roads; inside the
  boxes the two agree (42 of the District's 46 flagged roads there are on the public list), so 9 against 28 is mostly coverage. All 9 public
  likely roads are on control list (e) (51 of all 53 flagged).
- NONROAD1: 672 segments of the 52,698-road network (571 km) are bicycle or pedestrian paths by MassDOT's Road Inventory (Route_System B;
  tools/nonroad.py, docs/proto/curbs/nonroad.json). In this storm's lists: District 06Z top 3 % holds 40, list (e) 48; two public likely roads
  are footpaths by name (Midstate Trail, Douglas, 3676; Chasm Loop Trail, Sutton, 11183) that the inventory files as local roads. The frozen
  lists stay as they are; before rain (28 Dec 15Z at the latest) named extra lists may be added: the District top 3 % and list (e) without the
  path ids, refilled. No located report in the open key (90 sites) or the two building storms (141 sites) lies only on path segments.

Operations note 16 (27 Dec 13:55Z; before any rain; descriptive):
- HRRR 27 Dec 12Z (autopilot's direct read, mean over the middles of all roads): to 29 Dec 00Z 68.3 mm (06Z cycle 57.9), to 29 Dec 06Z 81.5 mm
  (06Z cycle 71.4), to 29 Dec 12Z 87.7 mm. Highest road 112 mm to 29 Dec 06Z and 123 mm to 12Z, near Ashburnham (42.67 N, 71.91 W); the 06Z
  high was near Webster/Dudley. Over the same hours 12Z is 14-18 % wetter than 06Z, and its peak is in the north of the District.
- NBM (outlook of 12:37Z, run 07Z) still reads 55.9 mm on Monday, wettest town Natick 64.2. HRRR was about 1.5 times the radar on 24 Dec. Both
  are logged; neither changes a list. The 12Z public run's gate started 13:54Z.

Operations note 17 (27 Dec 14:21Z; before any rain and before the issue cycle; Mo said yes at 14:20Z; where public boxes may sit, no rule change):
- EAST_BOX1 goes live: public 20 km box centres may sit up to x = 214 km (box edge 224 km), so Natick, Wayland, Millis, Sherborn and the east of
  Framingham, Franklin, Holliston, Medway and Sudbury can be inside a box. Before, every box ended at x <= 206 km. D3_BOX, the gate area, the
  number of boxes (4) and the whole-District run are unchanged; archive boxes (storm_archive.py) and the observed-rain trigger use the same limit.
- Checks (BACKLOG EAST_BOX1, written before the runs): (a) a Wayland peak gets a box containing it: pass; (b) replay of the 8 cycles 23 Dec 00Z -
  25 Dec 00Z: the 3 cycles with every peak west of x = 196 km give identical boxes, the other 5 move east: pass; (c) GitHub test run, 24 Dec 18Z,
  one member, box x 193-213 km: elevation, land cover and roads present, no missing edge cells, 105 shared roads within 1 cm at the 95th
  percentile, 13 of 13 live likely roads kept: pass (the water-balance file was not read); (d) town notes stop listing covered towns: pass.
- Effect on this storm so far: the 27 Dec 06Z and 12Z cycles give the same boxes with or without the change (every peak west of 196 km). Boxes
  reach the eastern towns only in a cycle whose rain peak lies there. Rule 3 scores reports inside the boxes, as before.

Operations note 18 (27 Dec 15:54Z; before any rain; descriptive, no list or rule change):
- District shadow 27 Dec 12Z: 114 likely, 229 possible (06Z: 28 and 128); freeze 2026122712 present. Do not read the rise as only a worse storm:
  3 of the 8 members (12Z, 06Z, 00Z) reach the storm by their windows, 2 did at 06Z, and the rule stays "at least 2 of 8"; no road is above 3 of
  8, and the 28 roads at 3 of 8 are the firm core. The count may rise again at 18Z for the same reason, so every count of this storm is given
  with the number of members that reach it.
- 8 of the 114 are bicycle/pedestrian paths (NONROAD1: 43, 179, 182, 195, 235, 451, 655, 673; 235 Framingham is at 3 of 8). 14 lie in the Mill
  Brook low-confidence zone. On the 12Z member 29 of the 114 still rise by more than 5 % of their peak in the last 3 h (TAIL_D3 cuts depths);
  first 30 cm comes 28 Dec 18Z-24Z for 62 roads and 29 Dec 00Z-06Z for 48. Rain on the model grid 115 mm against 90 mm mean in the HRRR gate
  table (1.28 times, the 20 km / 90th percentile spreading). Its top 3 % shares 989 of 1,353 roads (73 %) with the 06Z list (autopilot read).
- Map switch for Monday (decision due 27 Dec 18Z): no switch. The one-box District map cannot pass its pre-registered checks before Monday
  (SWITCH_D3 result, 26 Dec), and the points above (members reaching the storm, paths, unequal run length) stand; the public boxes stay the
  forecast and the District run stays the shadow.

Operations note 19 (27 Dec 16:51Z; before any rain; descriptive): NBM 27 Dec 13Z read directly at the 73 town label points (autopilot): about 51 mm
to 29 Dec 06Z (07Z run 56.5), then about 5 mm to 12Z; 18Z-00Z about 32 mm, the evening part 9.3 mm (13.9 before). HRRR 12Z about 82 mm to
29 Dec 06Z. The outlook page's 84.5 mm Monday mean / 98 mm town figure (12:37Z) was a display fault (OUTLOOK_SEAM1) and is not a forecast.

Operations note 20 (27 Dec 17:51Z; before any rain; descriptive):
- NBM 27 Dec 17Z (autopilot's direct read at 1,318 road midpoints): mean 51.6 mm, highest 61.5 mm to 29 Dec 06Z, then 5.1 mm to 12Z; by 6 h
  block 0.3 (to 28 Dec 12Z), 9.6 (to 18Z), 32.2 (18Z to 00Z), 9.5 (to 29 Dec 06Z). Same as the 13Z run (Op note 19).
- Public run timing: with about 4.5 h of flood jobs after each gate (6.5-7.3 h after the cycle), the 27 Dec 12Z public run lands about 18:30Z,
  18Z about 00:30Z, 28 Dec 00Z about 06:30Z, 06Z about 12:30Z and 12Z about 18:30Z on Monday. So the 28 Dec 06Z run is probably the last public
  map before the heaviest block (28 Dec 18Z to 00Z). At 17:50Z the 12Z run had 42 of 45 jobs done. Each run is checked to start right after the
  one before it; a slip of more than 2 h is logged here.

Operations note 21 (27 Dec 18:56Z; before any rain; descriptive):
- Public 27 Dec 12Z run landed 18:18Z (autopilot read): 21 likely, 45 possible (06Z: 9 / 44); no missing hours; 3 of 8 members reach the
  storm (14 of the 21 close in all 3, 7 in 2); freeze 2026122712 present. First public run holding the whole storm.
- 4 of the 21 are paths: 2 are in nonroad.json (Leominster, Holden); 2 trails are not and go on the NONROAD1 hand check. The other 17 sit at
  about 13 places; three Gardner roads share one pond.
- Against the District 12Z run, 11 of the 21 are only 'possible' there and 1 is absent; the shorter District run (TAIL_D3) is the likely
  reason, not proved.
- 5 of the 9 roads likely at 06Z are in no list at 12Z because the boxes moved north with the rain. A road outside every box is not computed,
  not 'no longer at risk' (rule on uncomputed roads, Op note 6).
- The outlook page was re-stamped 18:17Z but still holds the NBM 07Z run (with OUTLOOK_QUEUE1). OUTLOOK_SEAM1 still waits for Mo.
- SPREAD_ARM1: a spreading-off District member (raw HRRR rain, PUBLISH=0, own prefix) was queued for the 27 Dec 12Z cycle at 18:56Z, and goes on
  each later cycle as it lands, so a no-spreading list exists before radar first shows 2 mm, whichever cycle rule 1 picks. Its checks (i)-(iii)
  stay as written. Nothing live changes before or during this storm.

Operations note 22 (27 Dec 19:53Z; before any rain; descriptive):
- HRRR 18Z (autopilot read, complete to f48): raw mean over District road cells to 29 Dec 12Z 93.5 mm (12Z: 88.7), highest cell 129 mm on the
  Hubbardston/Templeton side; heaviest hours 28 Dec 21Z to 29 Dec 00Z, about 8-10 mm/h mean; pattern correlation with 12Z 0.80. NBM stays near
  50 mm for Monday (outlook 19:10Z: mean 50.3, Natick 60.6). Flood Watch to 29 Dec 12Z; the High Wind Watch became a Wind Advisory. No snow on
  the ground, so no melt.
- More members reach the storm at 18Z than at 12Z, so the likely count can rise from that alone.
- Reading note for SPREAD_ARM1: the ground reads wet (AMC III by 5-day rain), and the model starts every run at a normal AMC II. The autopilot's
  rough estimate of rain excess at 12Z: spreading on / AMC II (live) 33 mm, spreading off / AMC II (the arm) 17 mm, off / AMC III 31 mm,
  on / AMC III 53 mm. So the spreading-off arm alone may look too dry on Monday for a reason that says nothing against raw rain. An AMC III arm
  (WET_RAW1) needs a change to forecast_d3.slurm, which stays untouched during this test; it is not run for Monday.

Operations note 23 (27 Dec 20:49Z; before any rain; descriptive):
- The spreading-off 12Z District member landed 20:34Z. At p_close >= 0.5 it closes 82 roads against 301 for the live 12Z member, and all 82
  are among the 301 (autopilot count). It keeps 22 of the 28 roads at 3 of 8, 31 of 86 at 2 of 8 and 29 of 227 at 1 of 8; of the public 12Z
  list it closes 11 of 21 likely and 12 of 45 possible. By live peak score it keeps 3 of 163 roads at 30-40 cm, 40 of 93 at 40-60, 29 of 34
  at 60-100 and 10 of 11 above 100: spreading mostly adds marginal roads and the deep core stays. It starts at AMC II on wet ground, so 82 is
  likely low (Op note 22).
- No 3 % list of the arm existed (check iii needs one). proto/top3pct_dec2026.py now reads a shadow run by name (top3pct_spreadoff_<cycle>
  reads fcd3_spreadoff_<cycle>); plain top3pct_<cycle> names read the live run exactly as before (selftest). Queued at 20:49Z: the 3 % lists of the
  12Z and 18Z spreading-off runs, and the 18Z spreading-off member. These lists keep their own names and are not mixed with the frozen live
  lists; each gets a dated copy before rain. Checks before any report is read: the list names the spreadoff run, 45,099 segments and budget
  1,353; all closed roads are in it or the exceptions are explained; if fewer than 1,353 roads rise, the number is recorded.

Operations note 24 (27 Dec 21:51Z; before any rain):
- RIVER_LATE1 (descriptive, written before rain). NWS issued two river Flood Warnings at 21:29Z (Franklin/Holliston/Medway/Millis/Natick/
  Sherborn from 28 Dec 22:48Z; Framingham/Natick/Sudbury/Wayland from 29 Dec 03Z). The site's gauge file (20:54Z) has five gauges forecast to
  reach minor flood: Fitchburg (29 Dec 12Z), Northbridge (29 Dec 12Z), Woonsocket (30 Dec 00Z), East Pepperell (30 Dec 12Z), Maynard (30 Dec
  12Z). At least Maynard and Pepperell crest after the District run ends and after rule 2's window closes. Of 1,239 road segments within
  1.5 km of those gauges, 17 are in the live 12Z 3 % list (1.4 %) and 2 close (autopilot count; gauge distance is only a rough flood-plain
  stand-in). Added now, before rain: the headline window and all lists stay as they are. A separate count is kept of located road reports
  from the window's close until those gauges fall below minor stage (cap 96 h), tagged river or street by the blind readers, never mixed into
  the 3 % rate; inside the window, reports are tagged river/street too. Dated copy of the gauge file: river/gauges_20261227T2151Z.json; another at the
  issue cycle.
- SPREAD_ARM1 3 % list, 12Z: top3pct_spreadoff_2026122712 landed 21:18Z and passes its checks (run fcd3_spreadoff_2026122712, 45,099
  segments, budget 1,353, 1,353 listed, 3,192 positive scores, all 82 closed roads listed). Dated copy: spreadoff/. Reading note, written
  now: it shares 1,152 of 1,353 roads (85 %) with the live 12Z list, and 288 of the live run's 301 closed roads are in it. Spreading changes how
  many roads close far more than which rank high, so check (iii) rests on about 201 differing roads and will probably be a tie; a tie says
  nothing for spreading. The red-line rate with % flagged and check (i) are where this arm can speak. 46 of the live list and 39 of the off list
  are NONROAD1 paths.
- Rain range for the log (autopilot's GFS read over 4,000 road midpoints to 29 Dec 12Z): GFS 12Z 76 mm, 18Z 53 mm, 06Z 56 mm; HRRR by the same
  code 88 (12Z) and 92 (18Z); NBM about 50. The newest GFS sides with NBM; HRRR is the wet one. No list changes.

Operations note 25 (27 Dec 22:51Z; before any rain):
- District 18Z shadow: 313 likely / 74 possible (12Z: 114 / 229). Mostly the counting rule, not a worse storm. Closed roads per issue member
  (frozen top3pct files, p_close >= 0.5): 00Z 33, 06Z 151, 12Z 301, 18Z 356; these rebuild the k counts exactly (k=1 74, k=2 200, k=3 85,
  k=4 28). 12Z and 18Z share 293 closed roads. At 12Z one member held the whole storm, at 18Z two do, so 2 of 8 now means about "the two
  newest agree"; the members ending before the heavy rain cannot vote. Successive HRRR runs are all wet against NBM, so their agreement is not
  independent evidence. All 114 roads likely at 12Z stay likely. 14 of the 313 are NONROAD1 paths; 305 of 313 are on control list (e).
- Reading rule added now: each cycle's likely count is reported beside (a) the closed count of its issue member alone, (b) the number of
  members holding >= 80 % of the storm rain, (c) roads closed in all of those members. Cycles are compared on (a), not on likely. The same goes
  for the public 18Z run: a jump from 21 likely is expected from this alone.
- 3 % list 18Z vs 12Z: 1,259 of 1,353 shared; vs 06Z 999, 00Z 888; vs control list (e) 1,163, list (f) 1,153.
- Freeze gap: 2026122718/shadow_kofn.csv holds 311 of 313 likely, and 2026122712's misses the same two roads (227 of 229 possible).
  Segments 12583 (Westford trail) and 29143 (Gregory Road, Framingham) are closed in both issue members and are in both top3pct.csv files.
  They are named with k=2 in a dated addendum beside each frozen file (shadow_kofn_addendum_20261227T2251Z.csv); the frozen files are not rewritten.
  Cause not checked (both near the run's east edge). The same check runs on the 28 Dec 00Z freeze.
- SPREAD_ARM1 18Z (landed 22:43Z): 100 roads closed (12Z: 82; 73 in both), all inside the live 18Z closed set and the 313. Its 3 % list passes
  its checks (run fcd3_spreadoff_2026122718, 45,099 segments, budget 1,353, 1,353 listed, 3,481 positive scores, all 100 closed roads listed;
  1,154 shared with the live 18Z list). Dated copy in spreadoff/.
- NBM 19Z-21Z at the 1,447 roads on the 12Z or 18Z 3 % list: 46.6 mm mean to 29 Dec 12Z, 68 max, heaviest block 28 Dec 18Z-00Z (22 mm).
  Range unchanged, about 50 to 90 mm.

Operations note 26 (27 Dec 23:55Z; before any report of this storm was read): LABEL_WORDS1, report labels only. In proto/storm_archive.py (lab_massdot,
lab_scf) and massdot_check.classify: (1) the not-flood word 'ice' had no word start, so police, service, office, notice and advice counted as ice
and real flood reports were dropped; now ice, icing and frozen match as whole words only. (2) A report whose only flood word is 'impassable'
and that names a tree, limb, branch, wire, pole or power line is not a flood report; with a real water word as well it stays a flood report and
is tagged wind+water. This changes which reports count as flood labels, not any frozen list. Labels are counted under the old and the new
rule side by side when the reports are read. Checked: the example sentences come out right (selftest); none of the 3 saved MassDOT flood rows
since October changes. Not checked here: the autopilot's count over the 1,139 saved SeeClickFix issues (19 come back), because that file set
includes protocol-locked storm windows that this thread does not open.

Operations note 27 (28 Dec 00:53Z; before any rain; descriptive):
- Public 27 Dec 18Z run landed 00:34Z, no missing hours: 66 likely / 13 possible (12Z: 21 / 45). HRRR District mean 94.9 mm, wettest 130 mm
  (Hubbardston). Not a three times worse storm: 32 of the 55 new likely roads were already possible; 49 of the 66 sit at exactly 2 of 8
  (17 at 3 or more, 10 at 4); Op note 25 expected the jump. The issue-member-only counts of the public 12Z and 18Z runs are still to be added
  (reading rule of Op note 25).
- 11 of the 21 roads likely at 12Z stay likely. The other 10 are all outside the new boxes, none computed dry (Leominster 5, Oxford 2,
  Sutton 2, Douglas 1); all 10 are still likely in the District 18Z shadow.
- Coverage: the boxes cover 1,388 km2; only 19 % of Leominster and 12 % of Worcester are computed, and 46 towns not at all, including
  Natick, Wayland, Sherborn, Millis, Framingham and Franklin (under river Flood Warnings). In the same boxes, 65 of the 66 public likely roads
  are also likely in the District run (exception: 23031 Mill Street, Holden); 72 of the District's 311 located likely roads lie inside the
  boxes and 239 outside. So the two agree where both ran; the gap is coverage. The status text "flags 20-60 % more inside the same boxes" is
  about 9 % on this cycle.
- 4 of the 66 are NONROAD1 paths; the known-doubtful Clinton Water/Ash Street segments and Route 117 Lancaster are among the 66 and also close in
  the dry band. Segment 475 shows an empty box and n = 0 of 8 with k = 3 (kofn merge fault, logged; nothing changed mid-test).

Operations note 28 (28 Dec 01:50Z; before the 00Z District run landed; before any rain):
- Rain (autopilot's read at all road midpoints, totals to 29 Dec 12Z): HRRR 00Z 74.1 mm mean, max 121 (18Z 92.2, 12Z 87.7); the loss is
  mostly 28 Dec 12-18Z (10.4 vs 24.7 mm), the 18Z-00Z block is unchanged (44.9 vs 45.8). NBM 00Z 64.1 mm (18Z run 56.8). Range now about 65-75.
- The likely count cannot show a drier run: the 12Z and 18Z members close the same 293 roads and both stay among the 8 members for the 00Z and
  06Z cycles, so District likely should stay at about 293 or more however dry the new member is (small exceptions from the left-over rules).
  The public count carries the same bias inside its boxes. Cycles are compared on the newest member alone (Op note 25).
- Expectation written before it lands: the 00Z member alone closes well below 18Z's 356, roughly 100 to 200 roads (autopilot's rough
  curve-number estimate, one soil mix, storm totals). If it lands far outside that, the estimate is wrong, not the run.
- SPREAD_ARM1: the 00Z spreading-off member and its 3 % list were queued at 01:50Z (rule 4: the scored ranking run must finish before radar first
  shows 2 mm; 06Z may not land in time). On landing: newest member alone, all whole-storm members, then likely; FREEZE_GAP1 check on 00Z.

Operations note 29 (28 Dec 02:54Z; before any rain; descriptive):
- Correction to Op note 25 (dated, Op note 25 is not rewritten): its NBM 19Z-21Z figure of 46.6 mm mean / 68 max at the 3 % list roads was a
  decoding slip in the autopilot's read. NBM GRIB files store every second row right to left (alternativeRowScanning=1); read without turning
  those rows, the 19Z file gives 47.3 mm in a fixed box and Natick 25, with them 63.3 and Natick 68. The NBM figures in Op notes 19, 20 and 28
  fit the correct decoding. outlook.py is not affected (its 28 Dec 18Z-00Z mean 36.2 matches the corrected 36.3); HRRR is not affected.
- NBM by run, fixed box (42.02-42.72 N, 72.10-71.35 W; compare only within this list), sum of five 6 h blocks ending 28 Dec 12Z to 29 Dec
  12Z: 07Z 63.7 mm; 13Z/17Z/18Z 55.2 (identical fields); 19Z/00Z about 63 (identical fields); 02Z about 67 on four blocks from 12Z (00Z on the
  same blocks 62.9). Highest cell about 75 near Natick. Block 28 Dec 18Z-00Z 39.1 (00Z 36.3). HRRR 00Z in the same box 76.7 mean, 121 max.
  Range stays about 65-75 mm.

Operations note 30 (28 Dec 03:53Z; before any rain; descriptive):
- District 28 Dec 00Z shadow, all 8 members (03:44Z): 332 likely / 57 possible. The 222 / 142 shown at 03:21-03:29Z had only 5 of 8 members
  (without 27 Dec 18Z, the wettest) and is not compared with 313. Closed per member (top3pct p_close >= 0.5): 00Z 211, 18Z 356, 12Z 301,
  06Z 151; these rebuild the counts exactly. Op note 28's expectation for the 00Z member (100-200) is a miss at 211; its other one, likely
  stays at 293 or more, held. Of the 332, 125 do not close in the newest member; 188 close in all three whole-storm members; 19 are NONROAD1
  paths. Of the public 18Z 66, 58 close in the 00Z member and 65 are in the District 332. The 00Z 3 % list shares 89 % with the 18Z and 12Z
  lists, 80 % with control list (e), 76 % with the 24 Dec 06Z list.
- Freeze: at 03:53Z the 2026122800 folder has FREEZE.json, top3pct.csv and CRITICAL.csv but no shadow_kofn.csv yet (the map is still pending;
  freeze28 runs every 30 min and writes it once the full k-of-n is on main, from the Turing dump or the status). FREEZE_GAP1 check and the 00Z
  spreading-off 3 % list follow when they land.
- Rule-4 clock, written now: HRRR 02Z is earlier and wetter than 00Z up to 28 Dec 20Z (31 vs 23 mm in the fixed box); its highest cell
  reaches 3 mm in the hour ending 11Z and 4 mm by 12Z, so radar may first show 2 mm about 11Z on 28 Dec. The 00Z ranking list took about
  1 h 41 min from request; a 06Z ranking list requested on time should finish before then. Whichever cycle rule 1 picks is logged with the time
  radar first shows 2 mm.

Operations note 31 (28 Dec 04:52Z; before any rain):
- River: a new river Flood Warning (03:01Z) covers Fitchburg, Leominster, Lancaster, Lunenburg, Sterling, Westminster, Ashby and Townsend,
  29 Dec 02:43Z to 30 Dec 00Z. Gauge forecasts moved (frozen 20:54Z file vs 03:58Z file): Fitchburg 6.6 to 7.1 ft, crest now 29 Dec 06Z;
  Northbridge 9.2 to 9.5, crest 29 Dec 06Z; East Pepperell 8.6 to 9.5, crest 30 Dec 18Z; Maynard 5.9, 30 Dec 18Z; Woonsocket 10.3, 29 Dec 18Z.
  Fitchburg and Northbridge now crest very likely inside rule 2's window, so reports there are tagged river or street too (Op note 24).
- Rain, fixed box of Op note 29: NBM 01Z-03Z (identical 6 h fields) 67.4 mm to 29 Dec 12Z, max 75; HRRR 03Z wetter early than 00Z (37.4 vs
  30.7 mm to 21Z). Range stays about 65-75. Rule-4 clock: the box's highest cell first passes 2 mm in the hour ending 12Z in HRRR 03Z (ending
  11Z in 02Z); 11Z stays the safe deadline.
- SPREAD_ARM1 00Z: landed 03:55Z; its 3 % list passes the checks (45,099 segments, budget 1,353, 1,353 listed, 2,097 positive scores). It
  closes 35 roads against 211 for the live 00Z member; all 35 are inside the live 211 and close in all three live whole-storm members. Off/live
  by cycle: 12Z 82/301, 18Z 100/356, 00Z 35/211; 3 % list shared with live 1,115 of 1,353. The drier run cuts the off count by about 65 % and
  the live count by about 41 %. Both arms start at normal ground wetness while the ground reads wet, so neither count is shown right.
  Dated copy in spreadoff/.
- Reading of check (i), written now (adopts nothing): with off and live closed counts and the radar-rain run's count n (same AMC II start),
  off passes (|ln(off/n)| at most half of |ln(live/n)|) only for off^2/live <= n <= (off^2 x live)^(1/3); live is nearer on a log scale above
  sqrt(off x live). For the 00Z pair: off passes for n from 6 to 63; live is nearer above about 86. Recomputed for the cycle rule 1 picks.
- FREEZE_GAP1, 00Z: shadow_kofn.csv holds 330 of 332 likely; missing are the same two roads (12583, 29143). A dated addendum names them
  (shadow_kofn_addendum_20261228T0452Z.csv); the frozen file is not rewritten. Rebuilding from the frozen per-member top3pct files gives exactly 332.
- 06Z: the spreading-off 06Z member and its 3 % list are queued to start after the live 06Z member 0 solve, so a like-for-like arm exists if
  rule 1 picks 06Z.

Operations note 32 (28 Dec 06:54Z; before any rain; descriptive):
- Public 28 Dec 00Z landed 06:08Z, no missing hours: 70 likely / 6 possible (18Z: 66 / 13); 50 roads in both lists, 20 new, 16 gone; 52 of
  the 70 at k >= 3 (17 at 18Z). 58 of the 70 close in the newest District member; Mill Street, Holden is not in the District list. 4 of the
  70 are NONROAD1 paths.
- Over the five public cycles 101 roads were likely at least once; 31 are not likely at 00Z: 30 lie outside today's boxes and one (Route 31,
  Paxton) is inside and now possible. All 31 are still likely in the District 00Z shadow. No road that left the list was shown dry.
- Reading rule, written before 06Z lands: 06Z holds four whole-storm members (12Z, 18Z, 00Z, 06Z) and likely still needs 2, so a higher count
  alone does not mean a wetter storm; compare the newest member alone (Op note 25).
- HRRR 05Z (fixed box) 55.4 mm to 23Z against 48.9 in 00Z; it ends at 23Z. Highest cell first passes 2 mm in the hour ending 12Z in both; 11Z
  stays the safe rule-4 deadline.
- Display fault found (LEFT_ALL1): the page line for roads that left the boxes looks back one cycle, so at 00Z it names 16 roads in 8 towns,
  including Winchendon whose road is likely in the same forecast, and leaves out Leominster 5, Oxford 4, Douglas 2, Sutton 2, Spencer 1 and
  Charlton 1. A fix (whole storm, never a road likely now; replay of 00Z gives 30 roads) is built and tested but not live: it waits for Mo's
  yes. It changes no count, box or list.

Operations note 33 (28 Dec 07:50Z; written as rain reaches the area, before any report was read):
- Onset (autopilot's read, box 41.98-42.75 N, 72.35-71.25 W, not town-masked): at 07:44Z MRMS PrecipRate shows up to 5.8 mm/h inside the box
  and rain over about 46 % of CT/RI; RadarOnly 1 h there was still 0.4 mm at most. The 07:38Z nowcast gives up to 2.1 mm in the first hour near
  Blackstone; HRRR 06Z first passes 2 mm in the hour ending 10Z. So rule 1's first reading may come between about 08:15Z and 10Z, earlier than
  the 11Z deadline of Op notes 30-32. The exact minute and clock-hour reading over the town mask are logged from the sentinel's own radar
  read when it fires (not read here).
- Expected reading, written now: issue cycle 28 Dec 06Z, ranking run 28 Dec 00Z under rule 4, because the 06Z District run had not been
  requested at 07:50Z (the forecast workflow last ran 03:26Z; the scheduled 04:10Z and 05:50Z runs did not start; a run was started at 07:49Z for
  the 06Z cycle). If 06Z finishes after onset it is labelled late and not swapped in. The second reading (District mean 1 mm/h) is about the hour
  ending 13Z in HRRR 06Z, so 06Z may still be on time for that one. The 00Z freeze folder is complete (top3pct, CRITICAL, shadow_kofn with its
  addendum, list a and b snapshots, controls, river file).
- Rain went back up, so the range in Op notes 29-31 no longer holds. Fixed box of Op note 29, 28 Dec 06Z to 29 Dec 12Z: HRRR 27 Dec 12Z
  89.8, 18Z 94.3, 28 Dec 00Z 76.7, 06Z 95.3 mm mean (max 123); NBM 00Z 63.3, 06Z 67.8 (max 76). About 68 to 95 mm. The gain is mostly south of
  42.25 N (93 vs 66 mm in 00Z). Heaviest 28 Dec 18Z to 29 Dec 00Z in both.
- Expected counts, written before 06Z lands: the 06Z member alone about 300-400 closed roads (rough line through 00Z 211 at 77 mm, 12Z 301 at
  90, 18Z 356 at 94). District likely cannot be below 312: that many roads close in two or more of the 27 Dec 12Z, 18Z and 28 Dec 00Z members
  (rebuilt here from the frozen top3pct files at p_close >= 0.5: 312 in two or more, 56 in exactly one, 368 in any).

Operations note 34 (28 Dec 08:51Z; written before any 06Z District list was looked at):
- Correction to Op note 33: onset is read over the District 3 town mask, not from the sentinel. The sentinel's max_1h_mm (2.6 mm at 08:32Z)
  takes the maximum over its whole box (SENTINEL_MASK1, open), and that cell was on the Rhode Island side (42.015 N, 71.465 W). Op note 33's
  line that onset would be logged from the sentinel's own radar read is withdrawn.
- Masked reading so far (proto/prospective_dec2026_radar.py, RadarOnly 1 h, 73 towns): hour ending 08Z District max 0.9 mm (Blackstone),
  mean 0.01; hour ending 09Z not yet posted at 08:51Z. The autopilot's read of the 2-min files with the same polygons: District max 1.7 mm at
  08:46Z (Millville, Bellingham), mean 0.25, while the unmasked box first passed 2 mm at 08:24Z. So rule 1's line has not been crossed as of
  08:46Z.
- Deadline under each reading, fixed now: by the 24 Dec precedent (24 Dec Op note 38) the primary is the clock-hour reading, so the deadline
  is the end of the first clock hour whose masked District maximum is over 2.0 mm; the 2-min reading (first 2-min file whose masked maximum
  is over 2.0 mm) is the sensitivity.
- Rule 4 as written: if the 06Z District map is finished before the deadline, it is the ranking run; otherwise 00Z. Op note 33's expectation
  (00Z) is replaced by this rule. The 06Z District solve was requested at 07:51:12Z; its start and finish times are logged when they land.
  Forecasts put the onset anywhere from about 09Z to 14Z (HRRR 06Z District max 2.0 in the hour ending 10Z and 2.5 ending 12Z; HRRR 07Z 1.9 or
  less until 3.1 ending 14Z; 08:34Z nowcast 1.4 in the first hour). Second reading (District mean 1 mm/h): hour ending 13Z in both HRRR runs.
- The public forecast workflow for the 06Z cycle was started at 07:49Z and was still waiting for a runner at 08:51Z (the 04:10Z and 05:50Z
  schedule slots did not start).
- HRRR 07Z, 28 Dec 07Z to 29 Dec 01Z over District towns: 70.5 mm mean (06Z 74.8); heaviest 18Z-00Z unchanged. 68-95 mm stands.

Operations note 35 (28 Dec 09:50Z; written before any report was read):
- Onset over the town mask (prospective_dec2026_radar.py, RadarOnly 1 h): hour ending 08Z max 0.9 mm, hour ending 09Z 1.6 mm (Franklin;
  mean 0.36); the hour ending 10Z was not yet posted at 09:50Z and is logged when it is. 2-min files (autopilot's read, same mask): 09:12Z 2.0
  (not over), 09:14Z 2.2 (first over), 09:40Z 2.5 (West Boylston, mean 0.57). So the primary clock-hour deadline cannot be before 10:00Z.
- Ranking run under rule 4, both readings reported: primary (clock hour) 28 Dec 06Z, on time (member finished 09:13:53Z, map 09:26:56Z,
  top3pct committed 09:27:27Z, freeze folder 2026122806 09:29:26Z with 1,353 listed and its checks ok) if the hour ending 10Z is the first over
  2.0 or later; sensitivity (2-min, 09:14Z) 28 Dec 00Z, since 06Z's list and freeze came after 09:14Z. Op note 33's expectation of 00Z does
  not hold on the primary reading.
- Not on time at 06Z: only 1 of 8 members was finished when the 06Z District status was published, so its k-of-n (0 likely / 336 possible) is
  partial and no 06Z shadow_kofn.csv exists. The on-time red-line list is 00Z's frozen shadow_kofn.csv with its 2-road addendum (332 likely);
  06Z's full k-of-n is labelled late unless it lands before the deadline. Newest list (a) on time: list_a_upto_2026122800.
- Expected value: from the four frozen top3pct files (27 Dec 12Z, 18Z, 28 Dec 00Z, 06Z; p_close >= 0.5) 344 roads close in two or more and 175
  in all four, so the finished 06Z District likely count cannot be below 344; a rise from 332 to about 344 is the count rule, not a worse storm.
- 06Z member alone: 336 closed (Op note 33 expected 300-400: hit); 192 of 00Z's 211 are in it. Its 3 % list shares 1,152 of 1,353 with 00Z,
  1,242 with 18Z, 1,219 with 12Z, 1,164 with control (e), 1,162 with control (f): close to the fixed 10-year map, so a tie with it is likely.
- SPREAD_ARM1 06Z had not landed at 09:50Z; if it lands after the deadline it is labelled late and the on-time pair stays 00Z (35 / 211).
- Public 06Z forecast run: started 07:49:40Z (its flood jobs from 07:51Z); at 09:50Z 22 of 45 jobs were done.
- HRRR 06Z over District towns to 29 Dec 12Z: 95.7 mm mean, highest 122.8 (Paxton); 07Z and 08Z steady over the same hours.

Operations note 36 (28 Dec 10:48Z; before any report was read):
- Onset settled on the primary reading (prospective_dec2026_radar.py, RadarOnly 1 h over the 73-town mask, run here): hour ending 08Z max
  0.9 mm, 09Z 1.6, 10Z 2.7 (Holden; Leicester 2.6; mean 0.85). First clock hour over 2.0 mm ends 10:00Z, so the rule-4 deadline is 10:00Z.
  The 28 Dec 06Z ranking list (freeze 09:29Z) is on time and is the ranking run; the 2-min sensitivity (first over at 09:14Z) stays 00Z.
- Late for that deadline, reported beside the on-time ones and labelled late: the full 06Z k-of-n (built 10:31Z, frozen 10:32Z) and the 06Z
  spreading-off 3 % list (committed 10:17Z; copy in spreadoff/ marked LATE). The on-time red-line list stays 00Z's (332 with its addendum) and
  the on-time spreading pair stays 00Z (35 / 211).
- Second reading (District mean 1 mm/h): the hour to 10:44Z already averages 1.76 mm (autopilot's 2-min read); the hour ending 11Z was not
  posted at 10:48Z. If it confirms, that reading's deadline is 11:00Z and both 06Z late items are on time for that reading only.
- District 06Z in full: 345 likely / 49 possible (floor 344: the count rule, not a wetter storm); 325 shared with 00Z's 332; 34 of the 345 do
  not close in the 06Z member; 175 close in all four whole-storm members. FREEZE_GAP1 again: 06Z shadow_kofn.csv holds 343 of 345 likely,
  missing 12583 and 29143; dated addendum shadow_kofn_addendum_20261228T1048Z.csv, the frozen file not rewritten.
- Spreading-off 06Z (late): 74 closed against 336 live, all 74 inside; 3 % lists share 1,110 of 1,353. Check (i) for this pair: off passes for
  a radar-run count n from 17 to 122; live is nearer above about 157.
- Power, written before any report is read: this storm cannot settle list against list on its own. The 06Z list differs from control (e) by 189
  roads each way, from (f) by 191 and from spreading-off by 243; only reports on those roads count in a paired test, which needs at least
  6 to 0 (two-sided p 0.031). The autopilot's simulation with made-up rates (10 % of reports on live-only roads, 2 % on control-only): a clear
  answer has about 1 % chance with 20 reports, 11 % with 40, 44 % with 80. So every pair's disagreeing-road counts are reported, anything short
  of the bar is "not settled", and the counts are carried forward to pool with later storms. Changes no rule or list.
- River pre-rise reading: all gauges with a defined flood stage below it at about 09:30Z (nearest Maynard 4.29 ft against 5.0, forecast 5.9 on
  30 Dec 18Z). Dated copy of the gauge file: river/gauges_20261228T1048Z.json.
- Rain: HRRR 09Z matches 06Z over District towns (hours ending 12Z-00Z 69.2 vs 67.9 mm; to 03Z 78.6 vs 78.3); radar so far follows HRRR 06Z.

Operations note 37 (28 Dec 11:57Z; before any report was read):
- Second onset reading confirmed (autopilot's read, RadarOnly 1 h, 73-town mask): hour ending 11Z mean 1.71 mm, max 3.5 (Sturbridge); hour
  ending 10Z mean 0.85. The District-mean 1 mm/h deadline is 11:00Z; the full 06Z k-of-n (10:32Z) and the 06Z spreading-off list (10:17Z) are
  on time for that reading only. The primary ranking run (rule 4, first reading) stays 06Z with its on-time red-line list from 00Z.
- For the record, no rule change: the gauge-corrected products read much less. MultiSensor Pass1 District means 0.24 / 0.68 / 0.67 mm for
  hours ending 09 / 10 / 11Z against RadarOnly 0.36 / 0.85 / 1.71; Pass2 maxima 1.2 and 1.9 mm for 09Z and 10Z, so Pass2 had not crossed 2 mm by
  10Z. Rule 1 names RadarOnly, so 06Z stands; the result says so, as 24 Dec did. Rain totals are compared with Pass2, not RadarOnly (07-11Z:
  RadarOnly 2.9 mm, HRRR 06Z 1.8, Pass1 about 1.6).
- Rain, town mask: NBM 10Z and 11Z both 81 mm District mean for hours ending 28 Dec 13Z to 29 Dec 12Z, highest 96-97 (01Z and 07Z: 80). HRRR
  10Z vs 06Z, hours ending 13Z-00Z: 71 vs 68 mm. Peak hours ending 19Z to 00Z. Earlier NBM figures of about 68 were box means to 29 Dec 12Z,
  not the town mask, so 68 to 81 is not a rise.

Operations note 38 (28 Dec 12:55Z; before any report was read; descriptive):
- Public 28 Dec 06Z landed 12:50Z: 79 likely / 13 possible (00Z: 70 / 6). Not a worse storm: 44 roads shared with 00Z's 70, 35 new, only 1 of
  the 35 possible before; the boxes moved south (Spencer, Oxford, Charlton, Leicester). k of 8: 2 -> 16 roads, 3 -> 19, 4 -> 42, 5 -> 2. 77 of
  79 are also likely in the District 06Z run; two are NONROAD1 paths. 44 towns are not computed at all, holding 147 District-likely roads. It
  landed after the 10:00Z deadline, so its k-of-n and wet band are late; the on-time wet arm stays 00Z.
- LEFT_ALL1 re-applied to it at 12:55Z (it started before the fix): the line now names 42 roads likely in an earlier cycle of this storm and
  outside today's boxes (Worcester 6, Leominster 5, Clinton 4, West Boylston 4, Lunenburg 3, Northborough 3, others 1-2), none likely now; the
  run itself had named 22. Matches the autopilot's independent count (42).
- Rain, town mask (autopilot's decode): hours ending 07-11Z RadarOnly 2.9 mm mean, Pass1 1.6, Pass2 1.5, HRRR 06Z 1.8. HRRR 11Z vs 06Z, hours
  ending 13Z-05Z: 82.9 vs 82.4 mm; heavy block 19Z-01Z 62.9 vs 55.7, peak 1-2 h later (22Z-00Z).
- Where is not settled: HRRR 06Z and 11Z town totals correlate only r 0.39; of the 15 wettest towns in 19Z-01Z, 12 to 13 lie outside today's
  public boxes in the 06Z, 10Z and 11Z runs (2-3 in 08Z and 09Z), but the spread is small (11Z: 64 mm outside, 61 inside), so a quiet area on
  the public map is no sign of safety. The District 12Z run is frozen and logged when it lands, ahead of the public 12Z map.
- Two river warnings show an end of 15:15Z today (the message expiry) before their onsets (WARN_END1); checked after 15:15Z, no code change
  mid-storm.

Operations note 39 (28 Dec 13:54Z; written before the 28 Dec 12Z District run landed; descriptive):
- Radar (autopilot's decode, town mask): hour ending 13Z 1.9 mm mean (Pass1 also 1.9); 13:42Z 1.9 mean, highest 7.3. Rain for hours ending
  28 Dec 14Z to 29 Dec 12Z: HRRR 12Z 84 mm (06Z 92), NBM 12Z 79; block 18-00Z 51 / 51 / 47. HRRR 12Z peaks in the hours ending 22-23Z
  (10-11 mm/h mean) and puts the wettest 18-00Z towns in the east (Wayland 64, Sudbury 62, Maynard 62, Natick 60), where the District run box has
  no roads (x > 206 km); which towns the public 12Z boxes cover is logged when it lands.
- Freeze folder check: no file in dec2026_28_freeze was modified after it was first committed.
- Expected counts, written now (autopilot's LOOKUP1 estimate, unvalidated): the 12Z member alone about 368 closed roads (range 280-460); the
  12Z spreading-off member about 66 (45-90; queued at 13:54Z, late for the primary reading). Likely floor: 321 roads already close in 2 of the 3
  full runs that stay in (27 Dec 18Z, 28 Dec 00Z, 06Z). Expected likely about 430-560: the 08-11Z hourly members now reach 02-05Z on 29 Dec
  and hold most of the heavy block, which the 06Z cycle's short members did not. A jump from 345 is therefore coverage of the storm by more
  members, not a worse storm; the public 12Z count can jump the same way, and any status or note says so.

Operations note 40 (28 Dec 14:53Z; before any report was read; descriptive):
- Radar (RadarOnly 1 h, town mask, autopilot's read), mean mm for hours ending 09Z-14Z: 0.4, 0.9, 1.7, 1.4, 1.9, 1.8; sum to 14Z 8.0 mean,
  15.1 max; hour to 14:46Z 2.0 mean, 6.6 max (Worcester). For 07-14Z radar 8.0 against HRRR 06Z 5.5 and 00Z 4.8: radar ran ahead of the
  ranking run's rain by about 2.5 mm in light rain (gauge-corrected radar read lower earlier today), so nothing yet about the main block.
- HRRR 12Z, town mask, hours ending 16Z-08Z: 77 mm mean (06Z 84); block 18-00Z 52 (06Z 51); peak hours ending 22-23Z, 10-11 mm/h. Wettest towns in
  that block Wayland 65, Sudbury 62, Maynard 62, Natick 60; after 00Z 12 mm by 06Z (06Z run 19), wettest Gardner, Westminster, Ashburnham.
- Rule 2: in HRRR 12Z the last hour over 2 mm anywhere in the towns ends 29 Dec 10Z, so rule 2 would close about 29 Dec 22Z; set from measured
  radar when known (ARCH_WIN1). The later gauge pull is still needed for the Maynard and East Pepperell crests about 30 Dec 18Z.
- Gauges (13:54Z feed): every gauge with a flood stage is below it; nearest Maynard 4.24 ft against 5.0. Forecast peaks Fitchburg 7.1 and
  Northbridge 9.5 ft, both 29 Dec 06Z.
- MassDOT events log, the one source that cannot be fetched again later: polling about every 20 min; the last 6 raw files parse to as many
  events as they hold (counts only, no content read).
- Alert caveat until WARN_END1 is fixed after the storm: if the site shows ACTIVE tonight or tomorrow, it is checked against the newest message for
  that warning number before it is quoted (an older version of a warning drove about 13 h of false ACTIVE on 26 Dec).

Operations note 41 (28 Dec 15:55Z; before any report was read; descriptive):
- Radar (RadarOnly 1 h, 73-town mask), mean mm for hours ending 07Z-15Z: 0.0 0.0 0.4 0.9 1.7 1.4 1.9 1.8 1.9; sum 9.9 mean, 17.2 max; hour
  to 15:42Z 1.1 mean, 4.7 max (Millis). Main block not started.
- HRRR main block (hours ending 19Z-00Z), mean mm: 06Z 50.7, 12Z 51.5, 13Z 52.5, 14Z 53.7, steady. 14Z wettest towns Natick 72, Wayland 68,
  Framingham 66, Sherborn 65, Sudbury 63; peak hours ending 22-24Z, 10-11 mm/h.
- Written ahead of the 12Z District run (not landed at 15:55Z): the autopilot's rebuilt LOOKUP1 table gives 383 closed roads for the 12Z member
  alone; divided by its 28 Dec over-count (1.20-1.33) about 290-320, inside Op note 39's 280-460.

Operations note 42 (28 Dec 16:52Z; before any report was read; descriptive):
- District 28 Dec 12Z landed 16:16Z: 456 likely / 68 possible (06Z 345 / 49), inside Op note 39's 430-560. Not a worse storm: 101 of the 456
  do not close in two or more of the four 6-hourly runs (27 Dec 18Z, 28 Dec 00Z, 06Z, 12Z) and come in through the hourly 08-11Z members; by
  those four runs alone 355 close in two or more and 187 in all four. 342 of 06Z's likely roads are kept, 114 new (45 possible before), 1
  dropped. Late for the ranking run; the 06Z list stays the scored one.
- 12Z member alone: about 355-362 closed (exact number from its top3pct when it lands). Inside Op note 39's 280-460; above Op note 41's
  290-320, which is recorded as a miss (the raw LOOKUP1 table's 383 was nearer; its 1.20-1.33 correction is not used again).
- Spreading-off 12Z: 107 closed, all inside the member's closures; written ahead 45-90: a miss, too low. Its 3 % list shares 1,152 of 1,353
  with its 06Z list, 1,081 with the live 06Z list, 1,064 with control (e).
- Public map still 06Z (79 / 13); 77 of the 79 are in the new District list. 337 District-likely roads lie outside today's public boxes
  (Worcester 71, Leominster 16, Northborough 14, Framingham 12, Hudson 12).
- Radar (town mask): hour ending 16Z 1.1 mm mean, 6.9 max; sum 07-16Z 11.1 mean, 21.1 max. Hours ending 14-16Z radar about 6.6 against 8.5 in
  HRRR 12Z, so radar is no longer ahead of the forecast. HRRR 15Z main block (hours ending 19Z-00Z) 45.8 mm against 51-54 in 12Z-14Z: one run.
- Alerts: at 16:40Z the sentinel could not reach api.weather.gov and the site dropped every warning (NWS_HOLD1). A fix that holds the last
  good read for up to 12 h is built and tested but not live; it waits for Mo's yes. Until then the site's warning list is not to be trusted.

Operations note 43 (28 Dec 17:50Z; before any report was read):
- Correction to Op note 42: radar for the hours ending 14-16Z is 4.8 mm (town mask), not 6.6 (one reading was added twice), against 8.5 in
  HRRR 12Z; through 17Z 7.0 against 11.2.
- Radar, town mask: hour ending 17Z 2.1 mm mean, 9.1 max (Milford); hour to 17:42Z 4.2 mean, 9.8 max (Webster). Hours ending 12-17Z: radar
  10.3, gauge-corrected 9.7, the ranking run's HRRR 06Z 11.3, so the amount is on track for the frozen 06Z list but not the place (town rank
  correlation 0.03 in this light rain).
- Main block (hours ending 19Z-00Z), town mask mean: HRRR 06Z 50.7, 12Z 51.5, 15Z 45.8, 16Z 46.9; hours ending 18Z-09Z 79.1, 72.1, 67.4, 72.5.
  Two runs in a row about 5 mm lower in the main block: a small easing. Wettest in 16Z: Natick 64, Ashland and Framingham 61. Town rank
  correlation with 06Z: 0.26 (12Z), 0.18 (15Z), 0.68 (16Z).
- Rivers rose in the 17:38Z feed: Maynard forecast 6.1 ft, now moderate (threshold 6.0), 30 Dec 18Z; Fitchburg 7.7, 29 Dec 06Z; West Groton 7.2,
  now minor, 29 Dec 18Z; East Pepperell 10.2, 30 Dec 18Z; Woonsocket 10.6, 30 Dec 00Z; Northbridge 9.3, 29 Dec 12Z. All observed stages still
  below flood. RIVER_LATE1 (Op note 24) adds West Groton as a sixth gauge, written now before any report is read. Dated copy of this gauge
  file in river/.
- Alerts: the weather-service outage was one reading (warnings gone at 16:40Z, back at 16:55Z, 13 reasons at 17:41Z). Op note 42's "not to be
  trusted" applies to that gap only.

Operations note 44 (28 Dec 18:54Z; before any report was read):
- Radar (RadarOnly 1 h, 73-town mask, autopilot's decoder), mean mm for hours ending 08-18Z: 0.0 0.4 0.8 1.7 1.4 1.9 1.8 1.9 1.1 2.1 5.4; sum
  18.6 mean, 31.6 max (Pass1 17.4 / 26.4). Hour to 18:46Z 5.6 mean, 10.5 max (Charlton area): the main block is starting. Hours ending 13-18Z:
  radar 14.2, Pass1 15.0, HRRR 06Z 16.5, 12Z 16.4; amount close to the ranking run, slightly under; town correlation radar vs 06Z 0.39.
- Main block (hours ending 19Z-00Z): HRRR 06Z 50.7, 12Z 51.4, 16Z 46.9, 17Z 49.4 (the easing of Op note 43 mostly gone). Place still moves:
  wettest towns in 17Z Webster 65, Douglas 64, Oxford 62, Grafton 61, Shrewsbury 60 (16Z: Natick, Ashland, Framingham); town correlation with
  06Z 0.71 (16Z), 0.28 (17Z). Rivers (18:34Z feed): all observed stages below flood; forecast peaks as in Op note 43.
- Radar-rain run, carried over from 24 Dec by name (D10), written now; descriptive, no list or rule change: after the storm, one whole-District
  solve on MRMS Pass2 rain, starting at AMC II with all else as the 06Z ranking member, full 3 % list saved. Fixed reading: a located report
  caught by the radar-rain 3 % list but not by the 06Z list counts as a rain-placement miss; one missed by both counts as a ranking or
  water-routing miss. Beside each located report, its town's Pass2 storm total divided by the 06Z forecast total for the same hours. Counts only
  under 5 located reports. Checks: no missing radar hour; the window covers every hour over 2 mm (ARCH_WIN1); 1,353 roads listed; the number
  of roads with new water is stated, and under 1,353 the 24 Dec tie rule applies (24 Dec Op note 80); frozen files untouched. No 3 % gain claimed.
  The same run serves SPREAD_ARM1's checks (i)-(iii).

Operations note 45 (28 Dec 19:55Z; before any report was read):
- Radar (73-town mask, autopilot's decoder): hour ending 19Z 5.5 mm mean, 9.2 max; hour to 19:44Z 8.1 mean, 12.4 max (Boxborough); sum 07-19Z
  24.1 (Pass1 08-19Z 22.9). Hours ending 13-19Z: radar 19.8, Pass1 20.5, HRRR 06Z 24.2, 12Z 22.6, so radar is about 18 % under the ranking run;
  town correlation with 06Z 0.51.
- HRRR 18Z (to 48 h): main block (hours ending 19Z-00Z) 45.1 mm (06Z 50.7, 12Z 51.5); hours ending 20Z to 29 Dec 12Z 57.8 (06Z 69.0, 12Z 63.4).
  Radar so far plus 18Z gives about 82 mm by 29 Dec 12Z. Wettest 20Z-00Z in 18Z: Wayland 64, Natick 58, Sudbury 57 (back east; one run). Its
  last hour over 1 mm mean ends 29 Dec 09Z.
- Rivers (19:30Z feed): all below flood; peaks unchanged (Maynard 6.1 ft 30 Dec 18Z; Fitchburg 7.7 ft 29 Dec 06Z). French River at Webster 6.95
  ft, just under action stage 7.0 (minor 8.5), no current forecast.
- Scoring definitions, fixed now (FWD_SCORER1), before any report is read:
  (a) Similar-traffic groups use the rebuild's fixed cuts (flood/truth/traffic_groups.json, sha256 a90f2d98bfdefce1..., cuts 800, 1100, 1300,
  2500, 5000, 10000, 20000, 40000, 70000), not ten equal groups: 15,367 roads share 1,000 cars a day and 9,132 share 682, so equal groups would
  depend on how ties are sorted.
  (b) Chance line: with reports spread evenly along road length, each list catches by chance about 8.0 % (c), 7.4 % (d), 8.0 % (e), 8.2 % (f)
  (autopilot's simulation), against 4.5 % for random lists of the same size, because listed roads are longer. Each list's own chance rate is
  shown beside the 0.066 of rule 8, which stays as written.
- RANKDUMP28: the scored run (06Z) has only its top 1,353 roads saved, and the similar-traffic score needs the full ranking (on 24 Dec 06Z, 378
  of the 1,352 similar-traffic roads were outside the top 3 %). Full rank dumps of the 06Z and 00Z District runs were queued on Turing at 19:55Z,
  labelled "saved after rain began, from stored run output". Checks: 45,099 rows; the dump's first 1,353 equal the frozen 2026122806/top3pct.csv
  exactly; onset frame as frozen; frozen files untouched.
- Public 12Z forecast run: 44 of 45 jobs done at 19:55Z; the last, a dry-ground box run, started its flood step at 19:22Z, so the public 12Z map is
  expected about 21:00-21:30Z. Slow, not stuck.

Operations note 46 (28 Dec 20:55Z; before any report was read):
- RANKDUMP28 landed and passes (autopilot's check, confirmed in the file counts): 45,099 unique rows each; the first 1,353 equal the frozen
  top3pct.csv in the same order for 2026122806 and 2026122800; onset frames 180 and 276. 06Z: 8,057 roads with water, cut 14 cm, 159 roads tied
  for the last 25 places. 2 roads with P >= 0.5 lie outside the top 3 % with score 0 (3 in 00Z); they are listed beside the result (Op note 8).
- Similar-traffic lists (Op note 45 groups): 1,352 roads each; outside the plain top 3 %: 06Z 334, 00Z 319, list f 378, list e 368. Overlap of
  06Z's similar-traffic list with e 1,192, with f 1,196, so a tie is likely. In 06Z about 58 places are filled by tie order alone (40 in the
  18,082-road group); in 00Z the top traffic group (341 roads) has only 9 roads with water.
- List d (static) full ranking rebuilt with proto/prospective_static_list.py --share 1.0 (unchanged score): STATIC_FULL_RANK.csv, 45,099 rows,
  its first 1,353 equal STATIC_TOP3.csv exactly; so list d gets a similar-traffic score.
- Scoring definitions fixed now (28 Dec 20:55Z), before any report of this storm is read, the same for every list:
- Ties in similar-traffic lists: round(0.03 x n) roads per traffic group, ties broken by lowest segment id (as the frozen top 3 % lists and
  list d already do). Where a group's last places are filled by tie order alone, the count of such places is reported beside the score.
- Repeated reports: the per-report count of rule 8 stays as written. Beside it, a per-place count: reports within 150 m of each other (single
  link, same storm window) are one place, caught if any of its reports is caught (the rebuild's site rule, flood/truth/build.py). The
  'under 5 located reports: counts only' rule is judged on places.
- FWD_SCORER1 matching core (autopilot's private build, made-up reports only): network.json has 45,148 ids, all 45,099 roster roads in it;
  49 ids are not in the roster, and a report touching only those is on an unranked road (Op note 6). 200 points 29 or 31 m from a road: 0
  wrong; a point east of the box finds no road (a miss for every list); four reports at one place: 4 report hits, 1 place hit.
- Rain (autopilot's decoder): hour ending 20Z 7.7 mm mean, 11.9 max; about 32 mm for 07-20Z; hour to 20:50Z a lull (3.2 mean). Hours ending
  21Z to 29 Dec 11Z: HRRR 19Z 45 mm, 18Z 48, 06Z (ranking run) 59, so about 77 mm at most and the ranking run on the wet side.
- Alerts: the site is ACTIVE since 19:59Z on an areal NWS Flood Warning (sent 19:47Z, to 00Z), the first in force this storm.
- French River at Webster 7.20 ft has passed action stage (7.0; minor 8.5) with no current forecast; added to RIVER_LATE1's gauge list now.
- Public 28 Dec 12Z landed (by 20:56Z): 104 likely / 15 possible, no missing hours; its "not computed now" line already uses the whole-storm rule
  (61 roads, top Worcester 9, Oxford 7, Charlton 5). The boxes sit over the centre and south plus one east box (x 202-222 km); Sherborn is the
  only one of the wettest eastern towns left fully outside. The rise is mostly more members reaching the storm (Op note 39). Outlook 20:51Z:
  Monday bars 75.6 mm against the GRIB 63.3 (ratio 1.19, inside the 20 % cut; the normal 1 h vs 6 h difference, OUTLOOK_SEAM1 B).

Operations note 47 (28 Dec 21:53Z; before any report was read):
- Rain (73-town mask, autopilot's decoder): radar hour ending 21Z 3.0 mm mean, 6.4 max; sum 07-21Z 34.8 (Pass1 33.6), max cell 49 (Bellingham).
  Hours ending 13-21Z: radar 30.7 against HRRR 06Z (ranking run) 41.7 and 12Z 39.4, about 26 % under the ranking run; town correlation 0.64 with
  06Z, 0.76 with 12Z. Still to come (hours ending 22Z to 29 Dec 11Z): 06Z 50.6, 12Z 46.5, 18Z 41.6, 19Z 37.7, 20Z 45.2; the 20Z run puts 74-84 mm
  on Maynard, Sudbury, Stow, Hudson and Wayland (one run). Wayland lies outside the District run's box and Sudbury is only 49 % covered, so a
  quiet District list there says nothing.
- District 18Z trial: 375 likely / 51 possible with 7 of 8 members (12Z: 456 / 68); its newest member alone closes 203 (12Z's 357). Member 4
  (17Z) solved but its post ended ok:false at 21:00Z (cause not read here); the post was queued again at 21:53Z. If it lands, likely can only stay or
  rise: that is the counting rule, not a worse storm.
- Length budget (LEN_BUDGET1), stop rule fixed now: each list in its frozen order, keeping the last road that leaves the running length at or
  under 3 % of District road length (roster 45,099 roads, 15,493 km by length_m in d3_sep2023_t2/features_sep2023.csv); ties at the cut by lowest
  segment id as in Op note 46; the tied count printed beside the score. Expected (autopilot's count, the scorer must reproduce it): 06Z 614 roads
  (cut 23 cm, 50 tied), 00Z 623 (19 cm, 64 tied), static d 770 (1 tied), map10 e 645 (9), Dec 24 list f 626 (34), all inside the saved top 1,353.
  Overlap with 06Z by length: 00Z 0.79, d 0.15, e 0.82, f 0.80.

Operations note 48 (28 Dec 22:56Z; before any report was read):
- Rain (73-town mask, autopilot's decoder): radar hour ending 22Z 3.2 mm mean, 9.5 max; sum 07-22Z 38.0 (Pass1 36.8), max cell 58. Hours
  ending 13-22Z radar 33.6 against HRRR 06Z (ranking run) 50.6 and 12Z 49.0: 34 % under the ranking run; town correlation 0.56 with 06Z, 0.78
  with 12Z. Still to come (hours ending 23Z to 29 Dec 11Z): 06Z 41.5, 12Z 36.5, 20Z 36.3, 21Z 18.9; NBM 21Z 22.5. So about 57-61 mm for 28 Dec
  07Z-29 Dec 11Z against 94.6 in the ranking run (ratio about 0.61), to be rechecked with later runs.
- District 18Z complete: 393 likely / 46 possible with 8 members. The public 104 / 15 and this count come from wetter members and did not follow
  the rain down.
- Rivers (22:51Z feed): Maynard forecast peak 6.5 ft (moderate 6.0), 30 Dec 18Z, observed 4.54; Fitchburg 5.27 ft (action passed), forecast
  7.7; French River at Webster 7.31. Kept on RIVER_LATE1's list.
- D10 reading rule, added now: a D10 (radar-rain run) catch counts only on a road with new water. N = roads with new water in D10 is stated;
  the comparison is with the first N roads of the frozen 06Z list, and the full 1,353 reading is printed beside it. A report on a tie-filled
  dry road of D10's list is not a D10 catch.
- Written ahead for D10 (autopilot's LOOKUP-style estimate): 10-35 closed roads (point 18), from radar plus HRRR 21Z, with the table's rain
  window being each road's own storm rain (a fixed 28 Dec 16Z-04Z window gives far too few). SPREAD_ARM1 check (i) (off passes for n 17-122,
  Op note 36) then turns on n near 17, set by the forecast being about 1.6 times too wet, not by the spreading. So a pass or fail of check (i)
  here is read as about the rain amount, not the 20 km / 90th setting. No rule changes.

Operations note 49 (29 Dec 23:56Z; before any report was read):
- Correction to Op notes 45-48: their "x % under the ranking run" compared RadarOnly; totals are to be compared with Pass2 (Op note 37). Pass2
  for hours ending 13-22Z is 42.0 mm (cell mean, 73-town mask) against RadarOnly 33.6 and HRRR 06Z 50.6, so the ranking run was about 17 % too
  wet over those hours, not 34 %. RadarOnly misses most in the east: town Pass2/RadarOnly for 13-22Z about 1.5-1.6 in Millis, Southborough,
  Framingham, Natick, Ashland, Sherborn, about 1.0-1.1 in Dunstable, Groton, Pepperell, Maynard. Town correlation: Pass2 with HRRR 12Z 0.80,
  with 06Z 0.60. Wettest by Pass2: Blackstone 56, Southborough 55, Millville 55, Natick 55, Ashland 55; driest Brookfield 28, Sturbridge 29.
- Hour ending 23Z: RadarOnly and Pass1 both 4.0 mean (HRRR 06Z 8.6). Still to come (hours ending 00Z-11Z 29 Dec): 06Z 32.9, 12Z 25.7, 18Z 26.0,
  20Z 29.5, 21Z 14.0, 22Z 12.2. Storm total on Pass2 heads for about 61-63 mm (up to about 78 if 20Z were right) against 94.7 in 06Z; most of
  the shortfall is now in the hours from 23Z on, not in the main block.
- D10 count written ahead, revised (Op note 48's 10-35, point 18, stays beside it as written): D10 solves on Pass2, and the autopilot's rebuilt
  lookup gives 33 (RadarOnly + HRRR 22Z), 41 (Pass2 + RadarOnly 23Z + HRRR 22Z), 70 (HRRR 20Z instead), good to about a factor of 2 on four
  known runs. Revised range 20-75, point about 40. With n near 40, SPREAD_ARM1 check (i) sits well inside 17-122, so Op note 48's "turns on n
  near 17" rested on RadarOnly; the reading that check (i) is about the rain amount stays. SPREAD_SCALE1's k (0.83 at 22Z) is fixed only when
  Pass2 is complete.
- Alerts: the site is ACTIVE at 23:49Z, in line with the warnings in force (Framingham-Natick-Sudbury-Wayland to 05:30Z; Franklin-Holliston-
  Medway-Millis and others to 14:00Z; the wide District warning to 00Z), where Pass2 is wettest. Rivers: Fitchburg 5.27 ft (action 5.0, forecast
  7.7); Maynard 4.54 (action 4.5, forecast 6.5); Webster 7.31; Quaboag at West Brimfield 5.16 over action 5.0, no forecast, outside District 3:
  listed for RIVER_LATE1 as context only.
- Disclosure: the autopilot saw a few SeeClickFix entries dated 26-27 Dec (before this storm's window) while reading the live feed file; none
  from 28 Dec.

Operations note 50 (29 Dec 00:00Z; before any report was read): the scorer is proto/forward_score.py (24 Dec Op note 85). Its selftest reproduces
the length-budget counts written ahead in Op note 47 exactly (06Z 614, 00Z 623, d 770, e 645, f 626) and gives chance rates of 8.3 % (c) and
7.5 % (d) against length shares of 6.5 % and 5.6 %. Similar-traffic lists use docs/proto/scoring/traffic_groups.json (copied from the
rebuild, sha256 a90f2d98bfdefce1..., checked on load): 1,352 roads each.

Operations note 51 (29 Dec 00:01Z; before any report was read):
Report collection, fixed now (29 Dec 00:01Z), before any report of this storm is read: proto/forward_score.py collect turns the archive follow-up's
labels file (proto/data/labels_<storm>_auto.csv, already flood-filtered by storm_archive.py and inside District 3 towns) into the scorer's
input, keeping reports whose UTC time is inside the rule-2/3 window (time_local read as US/Eastern). SeeClickFix rows become crowd
(descriptive, rule 7). A report placed only at a town point (coord_quality 'town': no road named, so not snapped to a road) is not a located
report in the primary count; it is scored at its reported point as a sensitivity beside it. The follow-up collects only inside the archive's
own window, so that window must cover the rule window before collection (ARCH_WIN1). Tested end to end on the 14-15 Dec labels only.

Operations note 52 (29 Dec 00:51Z):
SNAP_SCORE1, correction (29 Dec 00:51Z), before any report of this storm is read; it replaces the located-report part of the collection note
(24 Dec Op note 86 / 28 Dec Op note 51). The labels file's LSR and Storm Events points were moved by storm_archive.snap() to the nearest vertex
of a road named in the text, up to 4 km away (on the 2014-2026 District LSR catalogue: 334 of 449 reports moved, median 1,253 m, 333 over
30 m), which breaks 24 Dec Op note 67. So the scorer now takes LSR from the raw IEM rows (archive obs/lsr.csv and the raw side file of any
supplementary pass) at the LAT/LON the source gives, and Storm Events from the raw rows at the begin point, one report per EVENT_ID; MassDOT
events-log points and SeeClickFix (crowd) come from the labels file. Every report is scored at its source point; nothing is placed from a road
name. The count of reports whose source point has only 2 decimals (up to about 0.7 km off) is stated beside the primary count; on the
catalogue all 449 LSR points have 2 decimals, and 208 of 449 fall within 30 m of some roster road, so a 30 m hit at a raw LSR point is
close to chance. Beside it, descriptive only: reports placed from text at a named crossing, house number or landmark by the LABEL_PLACE1
rule (two blind readers, within 150 m), and 'road only' reports with a road-level count. The 'under 5 places: counts only' rule uses the
primary count; the placed count is given too. The 'town' exclusion of Op notes 86 / 51 is withdrawn (an LSR point is a source point).

Operations note 53 (29 Dec 01:51Z):
LSR_ROUND1 (29 Dec 01:51Z), before any report of this storm is read; adds to SNAP_SCORE1. A 2-decimal point (as every District LSR gives) can sit up
to about 0.7 km from where the flood was, so a 30 m match cannot measure a list with it. Checked in the scorer's selftest: made-up floods placed
ON the roads of the 28 Dec list c are all found at 4 decimals and only 7 % at 2 decimals; the autopilot's own simulation gave 8.0 % (c),
10.9 % (d), about 68 % at 3 decimals. Rule from now on: (a) the located count, its rates and the 'under 5 places: counts only' rule use only
reports whose source point has 4 or more decimals (MassDOT events-log points; Storm Events begin points where they carry 4); (b) 2- and
3-decimal reports get their own line per decimals, descriptive, with a chance rate computed after the same rounding (about 3 % for c at 2
decimals, against 8.3 % unrounded); (c) no rate from LSR alone is quoted; LABEL_PLACE1 text-placed reports stay descriptive as written. A
reports file without src_decimals is refused, not defaulted.
- WIN28_GAP1: the archive window starts 28 Dec 11Z but rule 2 starts at the 06Z issue cycle, so LSR and SeeClickFix for 06Z-11Z are run as a
  supplementary pass (labels_window, own output file, unread) after the storm and again just before read 1; MassDOT is covered by its 6 h pad and
  is de-duplicated by EventId.

Operations note 54 (29 Dec 02:52Z):
SRC_CHANCE1 (29 Dec 02:52Z), before any report of this storm is read; adds to LSR_ROUND1. One chance rate drawn along all roster roads is the wrong
yardstick for MassDOT log points (mostly interstates) and for Storm Events. Rules from now on: (a) one line per source, never one mixed rate;
the combined line gives counts only. (b) MassDOT: chance is drawn on the road class its RoadwayName gives (I- = highway; RT / US / MA / SR =
arterial, the other numbered routes; anything else, all roster roads). Selftest on the frozen 28 Dec lists: highway c 0.035, d 0.075;
arterial c 0.149, d 0.047 (all roster roads c 0.083, d 0.075). (c) A report on a highway or arterial road is a hit only if a LISTED road of
that class is within 30 m (on highways this gives c 0.008, d 0.000 by chance, since lists c and d hold 2 and 0 of the 473 highway roads); the
plain 30 m reading is printed beside it. Selftest: a made-up interstate report under a listed local road is a plain hit and a class miss.
(d) Each line says whether the list holds that road class at all. (e) Storm Events: decimals are the larger of lat and lon (NCEI drops
trailing zeros; on the 2014-2026 catalogue 30 of 182 points have one side short); raw LSR keeps the smaller; MassDOT the larger. (f) Storm
Events points are often off the named road (autopilot, 125 catalogue events naming a road we hold: median 33 m, 46 % within 30 m, 73 % within
150 m), so beside the 30 m primary line a 150 m reading with its own chance rate is printed. (g) How much a storm can say: precise Storm
Events reached 5 places on only 5 of 53 storm days in 12 years and never above 2 on a November-March day, and the MassDOT log held 1 flood
event statewide in 173 (autopilot). So 5 places only allows a rate to be printed; it is not evidence of skill. Skill is judged on counts
pooled over the fresh storms (about 20 places for 80 % power against a 6.6 % chance if the true rate were 26.8 %; about 28 against 8.8 %).
- Disclosure: reading the last live-feed commit, the autopilot saw the header of two SeeClickFix rows from this storm's window (one Worcester
  with its point, one Fitchburg cut off). Crowd tier, descriptive only; no list or rule was chosen from them.
- Storm state (autopilot, 73-town mask, its own decoder): Pass2 hours ending 07Z-01Z 55.5 mm mean, highest cell 86 (Southborough 74, Ashland
  72, Sherborn 72, Framingham 71; Sturbridge 37). HRRR 00Z about 10 mm more, 01Z about 7, so about 65-69 mm in all; HRRR 01Z last passes 2 mm in
  the hour ending 09Z, which would close rule 2 near 29 Dec 21Z. The end is fixed from measured radar, not the forecast. Rivers 02:39Z feed:
  Fitchburg 6.07 ft (minor 6.5), Maynard 4.75 (minor 5.0), Northbridge 7.76 (minor 9.0), Webster 7.68 (minor 8.5); none at minor flood.
- Public 18Z map, 140 likely / 12 possible against 104 / 15 at 12Z: the boxes moved east and south (16 roads in both lists); it is not read
  as a worse storm. The page names the towns it does not compute and greys out the part of the District not modelled (viewer code).

Operations note 55 (29 Dec 04:55Z; before any flood report of this storm is read and before any D10_28 result exists; shadow District run only, no
list, rule or live change):
- ISSUE_WIRE1 replays (issue-hour rule, read only): 29 Dec 00Z goes from 349 likely / 103 possible to 266 / 133; 83 roads leave likely,
  82 to 'may already be under water' and 1 to the drained class (check a passes). 28 Dec 00Z (332 / 57) and 28 Dec 18Z (393 / 46) are
  unchanged (check b passes). 266 of 349 stay new closures (c). Only the three replay files were written; no roads.json, site or frozen file
  changed (d). The rule is safe to wire between cycles, but it does not remove the 00Z jump: it explains 83 of 349.
- RAIN_SOFAR1, a lead from one cycle (autopilot): the 29 Dec 00Z members that were 18-39 % too wet against measured rain so far (06Z, 12Z, 18Z,
  20Z) cast nearly all new-closure votes; 24 Dec 18Z shows the opposite (its 45 % too dry 12Z member voted most), so no filter is taken from
  28 Dec. Test fixed now, after the storm, shadow only: truth = closures in the measured-rain runs (D10 for 24 Dec, D10_28 for 28 Dec) on roads
  first reaching 30 cm after the issue hour; rules, all with the issue-hour rule: (A) 2 of 8 as now; (B) 2 votes among members whose District
  mean rain from the first member's start to the issue hour is within 15 % of Pass2 (only Pass2 hours available at issue time), falling back to
  A when fewer than 3 members qualify; (C) the newest whole-storm member alone. Cycles 24 Dec 06Z, 12Z, 18Z, 25 Dec 00Z, 28 Dec 12Z, 18Z, 29 Dec
  00Z; the rain test is skipped where Pass2 so far is under 10 mm. B is adopted only if its shared / union with truth beats A by 0.05 or more in
  the median over cycles AND it keeps at least 90 % of the true closures A finds, on both storms; the share of roads flagged is given beside it.
  It changes likely / possible counts only and is never claimed as a 3 % gain.
- SPIN_ZERO1 check queued: the solver puts zero rain in a spin-up hour not yet on AWS (Pass2 ran 1-2 h late tonight). Each member's zero-filled
  hours are read from its run files; if the late members' last hours are zero, the rain comparison above is partly wrong and Pass1, then
  RadarOnly, is proposed as the fallback.
- Storm state 04:26Z (autopilot): radar District mean 2.2 mm in the last hour; HRRR 03Z about 7 mm more, near zero by 13Z. Northbridge 8.46 ft,
  above its forecast crest (minor 9.0); Fitchburg 6.37 (minor 6.5); Maynard 4.86 (minor 5.0); Woonsocket 8.71 (minor 9.0). None at minor flood.

Operations note 56 (29 Dec 05:50Z; before any flood report of this storm is read and before any D10_28 result exists; wording only, no rule change):
- RAIN_SOFAR1 rule B wording: "only Pass2 hours available at issue time" means the hours ending at or before the issue hour, as uploaded when
  the k-of-n is computed (about 3 h after issue; Pass2 reaches AWS about 56 min after its hour). Rules, cycles and pass marks are unchanged.
- SPIN_ZERO1 closed, not the cause: the replays record no zero-filled rain hour in any of the 16 members of 29 Dec 00Z and 28 Dec 18Z, and the
  00Z member's 12 spin-up hours match Pass2 (autopilot). A RadarOnly fallback hour is not counted as missing; tonight its size is under 1.5 mm
  per member and in the dry direction, so it cannot make members too wet. The replay script now also copies each member's MRMS product per hour.
- Descriptive (autopilot): the newest (00Z) member is also running wet: 15.7 mm against 10.6 measured over the hours ending 01-05Z.
- River copy saved: river/gauges_20261229T0549Z_from_f254137f3.json (feed generated 2026-12-29T04:48:56Z). Woonsocket 9.02 ft at its minor stage (9.0); Northbridge 8.74 (minor 9.0), Fitchburg 6.46
  (minor 6.5), Maynard 4.86 (minor 5.0) in that feed (autopilot's reading). The feed's observed_category runs an hour behind its stage.

Operations note 57 (29 Dec 06:50Z; before any flood report of this storm is read; descriptive, no rule, list or live change):
- Public 00Z run (landed 06:20Z; 87 likely / 38 possible, water mode): the two newest members close none of the 87; new-closure votes by member
  (autopilot): 00Z 0, 23Z 0, 22Z 3, 21Z 12, 20Z 98, 18Z 50, 12Z 79, 06Z 72; only 3 roads have 6 or more votes (18Z run: 52 roads at 8). The
  older members' rain in box b2 is 121-149 mm against about 75 measured plus forecast; the newest are near 70 (spread and start hours differ, so
  not like for like). Logged as a descriptive public cycle of the RAIN_SOFAR1 pattern; it is not added to that test and the pass marks stay.
- Boxes late in the storm (BOX_FALLEN1, autopilot): boxes are placed on rain after the issue hour only, so the 00Z boxes hold 58-77 mm of measured
  plus forecast rain against 75-86 in the 18Z boxes; 109 of the 110 roads that left the likely list are outside the new boxes, and 22 of the 29
  towns in Flood Warnings now in force are wholly outside them. Planned after the storm as an arm of BOX_PLACE1, coverage only.
- Storm state (autopilot): Pass2 box mean 61.6 mm for the hours ending 28 Dec 09Z to 29 Dec 05Z; HRRR 05Z adds about 8 mm, so about 70 mm in all.
  Feed 05:47Z: Fitchburg 6.53 ft, just over minor (6.5); Woonsocket 9.34 (minor 9.0); Northbridge 8.94 (minor 9.0); Maynard 4.96 (minor 5.0).

Operations note 58 (29 Dec 07:50Z; before any flood report of this storm is read; descriptive, no rule or list change):
- Rain (autopilot, its box 42.0-42.75 N, 72.3-71.4 W): Pass2 60.3 mm mean for the hours ending 28 Dec 09Z to 29 Dec 06Z; HRRR 06Z adds about
  4.6 mm, so about 65 mm in that box. The rule-2 end is likely 29 Dec 21Z, but HRRR 06Z still has single cells over 2 mm up to the hour ending
  12Z, which would move it to 30 Dec 00Z; it is fixed from measured radar, checked every hour through at least 13Z, before WIN28_GAP1 runs.
- Rivers, feed copy river/gauges_20261229T0750Z_from_ffe5edb9c.json: four gauges over minor stage (autopilot's reading): Fitchburg 6.60 ft (minor 6.5), Maynard 5.16 (minor 5.0,
  forecast 6.0 = moderate on 30 Dec 18Z), Northbridge 9.17 (minor 9.0, above its forecast peak), Woonsocket 9.59 (minor 9.0, forecast 10.5).

Operations note 59 (29 Dec 11:51Z; before any flood report of this storm is read; descriptive plus one gauge rule, no list change):
- GAUGE_GAP28: North Nashua River near Leominster (USGS 01094500) has sent no reading since 07:15Z (last 10.79 ft / 3,660 cfs, still rising
  about 0.25 ft an hour); USGS's own service shows the same last reading (autopilot), so the gap is at the gauge or its link. Its peak and
  timing are not scored for this storm unless USGS fills the gap; it is reported as "peak not observed, at least 3,660 cfs".
- Rain nearly over (radar 11:20Z: District mean 0.27 mm in 1 h, max 1.8). River copy river/gauges_20261229T1151Z_from_0fb01a68f.json: Fitchburg 6.66 ft (peak so far 6.74 at
  10:00Z, minor 6.5); Maynard 5.33 rising (minor 5.0); Northbridge 9.51 (minor 9.0); Woonsocket 10.42 rising (minor 9.0); none at moderate.

Operations note 60 (29 Dec 13:04Z; before any flood report of this storm is read):
- Rule 2 end, read from the site's saved radar file (MRMS MultiSensor Pass1 hourly, District maximum over the towns): hours ending 29 Dec
  04Z 6.4 mm, 05Z 9.9, 07Z 10.1, 08Z 8.6, 09Z 5.1, 10Z 1.6, 11Z 1.3, 12Z 1.7 (RadarOnly, 1 h to 12:16Z: 1.6). The last hour over 2 mm ends
  29 Dec 09Z, so rule 2 closes the report window at 29 Dec 21Z, provided the hour ending 13Z also stays under 2 mm; that hour is checked
  when it lands and the end is then fixed here.
- WIN28_GAP1 first pass: Actions run 52525584473 (success) wrote proto/data/labels_arc20261228_gap0611_auto.csv and its raw LSR side file
  (so the LSR source answered) for 28 Dec 06Z-11Z. Neither file is opened before scoring; the pass is run again just before the read so late
  LSR entries are in. MassDOT rows are de-duplicated by EventId against the archive labels at scoring.
- River copy river/gauges_20261229T1304Z_from_f322cd121.json.

Operations note 61 (29 Dec 13:52Z; before any flood report of this storm is read):
- Rule 2 end FIXED: the hour ending 29 Dec 13Z is in (MultiSensor Pass1 District maximum 0.3 mm; RadarOnly 1 h to 13:12Z 0.7), so the last
  hour over 2 mm anywhere in the District towns ended 29 Dec 09Z and the report window is 28 Dec 06Z to 29 Dec 21Z.
- D10_28 queued: the measured-rain District run with exactly D10's settings (box 128-206 km x 856-946 km, 20 m, CN loss AMC II scaled 0.88,
  2 mm/h infiltration, the same channel, notch, parity and lake switches), MRMS Pass2 from 27 Dec 18Z (12 h before the 06Z issue cycle) for
  60 h to 30 Dec 06Z. Hours not yet on AWS when the solve reads them are run dry and listed as missing in its log and summary; they all fall
  after the rule-2 rain end (HRRR 07Z adds under 1 mm District mean after 09Z), and are named in the result note.
- Inflow check: this engine does not start rivers from a flow at all. Every run, forecast and replay alike, starts channel cells a third full
  of their bankfull depth (no water on lake cells), so neither the 27 Dec gauge flows (about 0.070 m3/s per km2) nor December's mean (0.0187)
  enters D10_28. It matches the forecast members it is compared with, so RAIN_SOFAR1 stays like for like; it also means river-driven closures
  are under-started in both, which the comparison cannot correct. The rebuild's base-flow step is the one that needs the 27 Dec flows.
- River copy river/gauges_20261229T1352Z_from_fcfc786d1.json; keep one each hour until Maynard and East Pepperell crest. A second WARN_END1 live case (Nashua warning start after its
  end) is in the sentinel copy at docs/proto/sentinel/cases.

Operations note 62 (29 Dec 15:52Z; before any flood report of this storm is read; descriptive, no rule change):
- District shadow 12Z (21 likely / 182 possible with about 2 mm District mean rain left): votes on the 200 listed roads by member: 28 Dec 18Z
  200, 29 Dec 00Z 21, 06Z 10, 08Z 4, 09Z 4, 10Z 4, 11Z 3, 12Z 3. The oldest member, which started before most of the rain, votes on every
  listed road; the newest member alone closes 3 (all three in all 8 members). One more descriptive case of the ISSUE_WIRE1 / RAIN_SOFAR1
  pattern; it is not added to the RAIN_SOFAR1 test.
- D10_28: solve finished on Turing; post-processing running since 15:02Z (job state on the queue branch). Its missing hours are read from the
  run's summary when it lands.
- Third WARN_END1 live case (Nashua warning start after its end) kept in docs/proto/sentinel/cases. Gauge copy saved; Maynard and East
  Pepperell at their highest so far, Fitchburg under minor.

Operations note 63 (29 Dec 16:00Z; before any flood report of this storm is read):
- TOWNS73_FROZEN: from 29 Dec the site's District 3 has MassDOT's 77 towns (Acton, Ayer, Medfield and Millbury added; docs/data.json had them
  in Districts 4 and 5 since 17 Oct). This test keeps the 73 towns it was registered on: docs/proto/scoring/towns73.json lists them, and the
  scorer drops reports located in the four towns. Rule 2, the rain mask and every frozen list stay as written. The four towns are left out.

Operations note 64 (29 Dec 18:55Z; before any flood report of this storm is read; the measured-rain run is model output, not reports):
- D10_28 landed (results docs/proto/turing/d10_dec2026_28_radar, commit 750afecd1, 18:02Z): 12 roads at P >= 0.5 (6.7 km), 45,099 roads in the
  box, expected closures 97.4, heaviest hour 23.8 mm, run 2,917 s. The hours from 29 Dec 16Z, not yet on AWS, ran dry as written in Op note 61.
  Its '0 storm-day reports' line only means no labels file was given to it. The run ends 30 Dec 06Z with 7 roads still closed and Ash Street,
  Clinton reaching 30 cm at hour 50.8, so roads closed by late river crests (Maynard, East Pepperell) can be cut off; D10_28 is truth for the
  rule-2 window only.
- The count written ahead in Op note 50 (20-75, point about 40) is MISSED: 12. Logged as a miss, not explained away.
- Against the District forecasts (autopilot, from the committed roads.json files): likely roads 06Z 345, 12Z 456, 18Z 393, 29 Dec 00Z 349;
  each contains all 12, and about 94 % of each list stays under 20 cm in D10_28. 06Z: member 0 closes 341, the spreading-off member 74,
  measured rain 12. On this storm the overcount is mainly the 20 km / 90th-percentile rain spreading, then too much raw rain. Model against its
  own best-rain run, not a 3 % result.
- Rules applied as written: SPREAD_SCALE1 (e): under 20 roads closed in D10_28, so counts only; its two extra GPU runs are not queued, since
  they could give counts only. SPREAD_ARM1 (i), n_radar = 12: the 00Z pair passes (|ln(35/12)| = 1.07 against half of |ln(211/12)| = 1.43);
  the 06Z pair fails (|ln(74/12)| = 1.82 against 1.67). (ii) waits for the arm's closed ids. RAIN_SOFAR1 can now run on both storms; with
  truths of 10 and 12 roads its 90 % mark allows losing one road at most, so counts are printed beside every share.
- Control noted before any further test: 8 roads close in both measured-rain runs (D10 and D10_28; union 14), so repeating the 24 Dec list
  would catch 8 of 12 with 10 roads; any lead from these two storms may be a few standing model hollows, not forecast skill.

Operations note 65 (29 Dec 20:49Z; shadow District run only, no flood report read):
- RAIN_SOFAR1 RESULT: NOT ADOPTED by the marks fixed in Op note 55. proto/rain_sofar.py on the seven issue-rule replays (commit c4c971b43);
  output docs/proto/forecast/RAIN_SOFAR1.json. Median shared / union gain of B over A: +0.021 (24 Dec), +0.008 (28 Dec), needed 0.05 on both.
  B keeps every true closure A finds (40 of 40, 29 of 29). Roads listed A / B / C (newest member alone), truth kept by all three:
  24 Dec 06Z 611 / 611 / 650, 10 of 10 (B = A, Pass2 so far 0 mm); 12Z 697 / 697 / 746, 10 of 10 (B = A, 0.7 mm); 18Z 612 / 171 / 66, 10 of
  10; 25 Dec 00Z 589 / 66 / 24, 10 of 10; 28 Dec 12Z 456 / 456 / 354, 12 of 12 (B = A, 2.5 mm); 18Z 393 / 349 / 203, 12 of 12; 29 Dec 00Z
  266 / 16 / 14, 5 of 6 (the miss, Bridge Street, Southborough, is missed by all three).
- How to read it: in 3 of 7 cycles B equals A by rule, so the median hides the four where it acts; that is a reason for a new test on a new
  storm (RAIN_SOFAR2), not for changing this verdict. The 'keeps' figure is weak: the 8 roads closed in both measured-rain runs are 8 of the 10
  and 8 of the 12 truths; without them the truths are 2, 4 and 1 roads. Truth is the model on measured rain, not floods.

Operations note 66 (30 Dec 01:55Z; shadow District run only, gauges only, no flood report read): LEVEL_OLD1, written before any value is read.
- Question (autopilot lead, from the rebuild's 29 Dec finding): does the District run with D10 settings (LISFLOOD-FP 8.2, default theta 1.0)
  raise river levels more than its own flow explains? Diagnosis only: no live change, no 3 % claim.
- D10_28 kept no flow past the gauges (no gauge file for this storm existed at its run), so it is re-run with the same settings and inputs,
  NAME d10_dec2026_28_radar_gq, with GAUGE_OUT=1 (proto/turing/run_storm.slurm) and docs/proto/obs/gauges_dec2026_28.json, built by
  proto/level_old1.py from the saved gauge copies (hourly maxima). Same settings give the same flood; if its 12 roads differ, that is noted.
- Gauges: Fitchburg 01094400, Leominster 01094500, Squannacook 01096000, Maynard 01097000, Ashland 01097480, Millbury 01109730,
  Northbridge 01110500 (all inside the box).
- Rating: height fitted as a quadratic in ln(flow) on each gauge's own hourly (flow, height) pairs. Rating rise = H(Qb + Qm) - H(Qb), with Qb
  the observed flow at 27 Dec 18Z and Qm the model peak flow past the gauge. Difference = model rise (proto/score.py) - rating rise.
- Marks: at least 5 gauges with both values; |median difference| 0.5 m or less; no |difference| over 1.0 m. Reported beside, not marked:
  H(Qm) - H(Qm at start) where both flows lie inside the pairs, and flows above the largest observed pair.

Operations note 67 (30 Dec 02:55Z; open storms only, no flood report of 24 or 28 Dec read): PRERAIN_PEAK1, and a caveat on the frozen lists.
- Found (autopilot lead, checked here): SMALL_RAIN1 read raw hmax, not the deployed closure depth, so its '5 % or more' (104 sure, 262
  estimated of 573) is start-up water, not small rain: 183 of its 262 cross 30 cm in the first half hour, 229 within 3 h, 33 in no snapshot.
  Against the deployed segpd.json of the same 62 storms, 130 roads are at 30 cm or more; 48 of them are in that early list, and 10 of the
  130 are in the 26 ordinary storms.
- Cause, read in proto/prototype.py res_consistent_depth: the snapshot peak is the maximum over the whole run, and the depth at the rain onset
  is subtracted, so a pulse that rises and drains before the onset is kept as storm water.
- Switch: PROTO_RC_PEAK=after_onset (default off; selftest in proto/prerain_peak1.py shows the default unchanged): peak from the onset
  snapshot on; where the highest snapshot before the onset is the higher, no hsnap.npy and no 10 cm tolerance. Re-post of the kept
  open_base_v1 runs, no new solve (proto/turing/repost_plan.slurm, plan open_base_v1_rcpeak).
- Checks, fixed before reading: (a) ordinary storms go from 10 deployed closures to 1 or fewer; (b) no road's depth rises by more than 1 cm,
  falls reported; (c) open-storm official 3 % rate (events_open_report.py) falls by less than 5 points from 11/40 = 27.5 %; red-line rate and
  flagged share beside. A small loss is expected and no gain is claimed. The 23 held-out storms are not rescored now.
- Caveat on the frozen lists: the 24 and 28 Dec District lists rank by peak minus the depth at the onset, so they may carry the same hole.
  They stay frozen and are scored as written; any road on them that closed only before the rain is reported beside, not removed.

Operations note 68 (30 Dec 03:54Z; forecast gate files and radar rain only, no flood report read): BOX_FALLEN1 replay, written before running.
- forecast.evaluate() takes an optional fallen array (measured hourly rain of the 24 h before issue) used only to place the boxes; gate,
  box count, reported figures and everything else stay on the forecast rain. Default None; selftest: None or zeros give the live result
  exactly, and rain that already fell never fires the gate. Not wired into forecast.yml, forecast_kofn.py or forecast_d3.slurm.
- Replay (proto/box_fallen1.py): all 56 archived gate cycles that fired, plus Sept 2023 Leominster 11 Sep 12Z and 18Z; issue member only.
- Checks: (a) no measured rain -> identical boxes; (b) box mean of measured + forecast rain never lower than with the live boxes, and higher in
  at least half of the cycles issued after onset (District-mean measured rain of the 24 h 1 mm or more); (c) same box and job count in every
  cycle; (d) the Sept 2023 Leominster core stays boxed; (e) nothing tuned. Coverage only; no 3 % rate is computed and no gain is claimed.
- BOX_FALLEN1 RESULT (04:02Z): NOT ADOPTED. 58 cycles replayed (docs/proto/forecast/BOX_FALLEN1.json). (a) pass; (b) never lower: pass, higher in
  at least half the after-onset cycles: FAIL, 9 of 20; (c) pass; (d) FAIL, but the live rule also leaves the Leominster core outside every
  box in both Sept 2023 cycles, so the arm loses nothing there; (e) nothing tuned. Boxes moved in 10 cycles, gains 0.2 to 8.0 mm of box mean.
  The live replay matches the archived issue boxes in 24 of 56 cycles; the others predate EAST_BOX1 (27 Dec, boxes may reach x 224 km) and
  the 77-town list (29 Dec), which the replay uses. The option stays in forecast.evaluate, off; nothing live changed.

Operations note 69 (30 Dec 04:56Z; open storms only, no flood report of 24 or 28 Dec and no held-out storm read): PRERAIN_PEAK1 result.
- Re-post landed (docs/proto/events_open/rcpeak_v1, the same 62 storms; the 11 FAILED are runs that were never kept). proto/prerain_peak1.py
  eval, rerun here with the label files: (a) ordinary-storm closures 10 -> 0, PASS; (b) no road rises over 1 cm (5,543 fall), PASS;
  (c) official 3 % rate 11/40 = 27.5 % -> 9/40 = 22.5 %, a fall of exactly 5.0 points. The mark was 'less than 5 points', so (c) is NOT MET.
  Beside: red-line 2/40 both; flags 130 -> 102 of 291,105; crowd 3 % 16.6 -> 15.4 of 195.
- Decision as written: PROTO_RC_PEAK stays off as the scoring default; the mark is not moved.
- Correction to Op note 67: the two lost official hits are not Route 9 Framingham (both red-line hits stay). They are EV20261130-003 and
  EV20261130-004 (Nov 30 storm), whose road depth goes from 6.2 and 2.9 cm to 0: both rested on water that was there before the rain.
  So some 3 % hits on open storms rest on pre-rain water; the 23 held-out storms were not checked. Using the switch would need a new
  pre-registered decision, not a re-reading of this one.
- CUT_DEPTH1 (descriptive, now printed beside every open-storm 3 % rate by proto/events_open_report.py): depth at the 3 % cut, median
  2.1 cm over 62 storms (1.0 with the switch), under 5 cm in 58; 33 % of the 3 % list at 5 cm or more (20 %); official 3 % hits with 5 cm or
  more on their own road 4 of 11 (3 of 9); official sites with under 1 cm on their own road 27 of 40 (29). In small storms the 3 % list is
  mostly a ranking of a thin film, and most misses are roads with no water, not roads ranked too low.

Operations note 70 (30 Dec 05:53Z; open storms only; no held-out storm, no 24 / 28 Dec flood report read): SMALL_RAIN1 rerun and OPEN_SPIN1.
- SMALL_RAIN1 rerun (docs/proto/turing/small_rain2, deployed depth, crossings after the onset only): 100 closures, 0 sure, 10 estimated under
  15 mm = 10 %: INCONCLUSIVE by the registered rule. All 10 are Framingham roads in ev20150531 (5) and ev20180302 (5), crossing 1.0 to 4.0 h
  into runs whose onset is 0.5 and 1.0 h; the same five roads (Route 9 x2, Salem End Road, Knight Road, Little Tree Lane) cross at the
  same hours in other storms (autopilot's reading of the v1 rows; SPINUP_D3.md named them start-up water on 20 Dec). PRERAIN_PEAK1 cannot
  catch them because the pulse comes after an early onset.
- Root: the open-storm plans have no lead-in, while the live forecast has run 12 h on measured rain since 8 Nov (w9 applies LF_SPINUP_H to
  HRRR cycles only). So 'at the deployed settings' in PREREG_OPEN1 does not hold on this point.
- OPEN_SPIN1 (proto/open_spin1.py): (a) list, fixed before reading: every open_base_v1 storm with a kept run whose cumulative box-mean rain
  reaches 1 mm by hour 3 (rainstats hourly_mean, Turing readout); storms re-run in a2 / a3 are listed and not re-run. (b) Re-run with
  T0 = t0 - 12 h and HOURS + 12, same box, same pin 7c1aee21, everything else unchanged; rain before Oct 2020 re-staged for the added hours.
  (c) Reported apart as 'cold start mended', beside base_v1, never in its place.
- Checks: (i) radar rain present for the 12 added hours (no missing hours in the run's meta); (ii) roads 52428, 52497, 46437, 20776 and
  27813 no longer cross 30 cm within 4 h of the ORIGINAL t0 on under 15 mm of local rain; (iii) official 3 % rate over all 62 with these
  storms swapped in, red-line rate and flagged share beside; no gain claimed, a loss is acceptable, under 5 points may be noise; (iv) if
  (ii) fails, stop and look at the dry-control onset floor in BACKLOG. PRERAIN_PEAK1 stays off.
- Caveat beside 26.8 %: the held-out plans (loso_v1, inflow_v1, inflow_v2, vol1_v1) have no lead-in either. How many of the 23 start in rain
  was not counted, because those storms stay sealed until the rebuild's sealed look; the caveat stands without a number.
- OPEN_SPIN1 list landed (06:51Z check): 62 of 73 storms with a kept run; 15 reach 1 mm by hour 3; 11 re-run (proto/turing/plans/open_spin1_v1.json:
  ev20150531, ev20160729, ev20180302, ev20190606, ev20230501, ev20230702, ev20231218, ev20240501, ev20250306, ev20250515, ev20260415);
  4 skipped as re-run in a2 / a3 (ev20180814, ev20201201, ev20210527, ev20250510). Those 4 also start in rain, so (iii) is reported with
  '4 of 15 cold starts not mended' beside it; no second list and no new threshold. Storms that reach 1 mm only in hour 4 are not added.

Operations note 71 (30 Dec 07:52Z; shadow District run and gauges only, no flood report read): LEVEL_OLD1 result, a caveat on D10 / D10_28, WET_LOSS28.
- LEVEL_OLD1 (docs/proto/turing/d10_dec2026_28_radar_gq/level_old1.md): PASS by the marks of Op note 66: 7 gauges, median difference
  +0.26 m, none over 1.0 m (largest +0.73, Northbridge). The re-run's seg.json is identical to D10_28 (same 12 roads).
- It says little about flood levels: model peak flow past the gauges is 1.8 to 6.0 m3/s, below each river's flow at the storm start (6.8
  to 28.6 m3/s), and 4 to 24 % of the measured storm part (autopilot's sums, peak minus base). Likely cause (autopilot, offline formula, no
  solver run): CN at AMC II x 0.88 and then 2 mm/h leaves under 1 mm of runoff on pervious ground up to CN 79 for this rain: VOL1's known
  double loss, now seen as flow.
- Caveat, added to Op notes 64 and 65 (not rewritten): D10_28's 12 roads, and probably D10's 10, are the model on measured rain, NOT a truth
  or yardstick for how many roads should close. 'The overcount is mainly rain spreading' holds only as the model against itself; spreading
  may partly stand in for missing runoff. No verdict is reopened by this alone.
- WET_LOSS28, marks fixed before queueing: D10_28 again with GAUGE_OUT=1, LF_INFIL_MMH=0 and LF_CN_AMC=III, everything else unchanged.
  (a) model storm peak / (measured peak minus base) within 0.5 to 2 at 5 or more of the 6 gauges other than Leominster (its gauge stopped
  while rising: reported, not judged); (b) only if (a) passes: roads at P >= 0.5, how many of the 12 are kept, overlap with the rebuild's
  28 Dec list, no pass mark on the count; (c) if (a) fails, stop; no tuning on this storm. Diagnosis only; nothing live; no 3 % gain claimed.
- OPEN_SPIN1 runs (08:58Z): 7 of 11 finished, 4 FAILED (Slurm 2878999), most likely the 4 storms before Oct 2020: pin 7c1aee21 (13 Dec) has no
  reader for the staged rain files (that came on 22 Dec, 78297e39f) and asks the IEM archive, which is gone. New pin cc20a788f = 7c1aee21 plus
  only that reader (31 added lines in sim/colab/w9_lisflood.py, active only for hours before 2020-10-14; diff recorded, physics identical),
  kept reachable from main by a merge that changes no file. The 4 re-run under it (array 0-3, finished tasks kept). The check of one
  post-2020 storm under the new pin is replaced by the diff: its code path for post-2020 hours is unchanged byte for byte. Results are read
  only when all 11 are in; OPEN_SPIN1 is not read on 7 of 11.
- WET_LOSS28 re-queued without a dependency on OPEN_SPIN1 (it needs none of its results); marks of Op note 71 unchanged.
- OPEN_SPIN1 state (09:53Z, no score opened): 10 of 11 collected at 09:41Z; the four pre-Oct-2020 storms ran under pin cc20a788 and read the
  staged rain for all hours (flood_meta: dynamical GaugeCorr for every hour, no missing hour), so check (i) holds on the 10. ev20260415
  is still running; a collector that waits for it and then segpd and a second collect are queued with no dependency on the failed array.
- LEAD_PEAK1, written before any spin1 score is opened (autopilot lead, from flood_meta and the staged rain only): the 12 added hours can
  hold another burst, and the closure depth takes the peak over the whole run. In ev20160729 the box-mean rain goes 5 -> 14 mm and the
  wettest cell 17 -> 43 mm, most of it about 16 h before that storm's one official report. Mark (iii) stays exactly as registered. Beside
  it, not deciding: the kept spin1 runs re-posted with the peak read from the ORIGINAL t0 on (PROTO_RC_START_H=12, PROTO_RC_PEAK=after_onset,
  repost_plan.slurm, no solver). Checks: start_snapshot_h = 12.0 in all 11; no road deeper than in the registered reading by more than 1 cm;
  ev20150531 and ev20180302 (no rain added) on their own line. This also removes water that stood at t0 from real earlier rain, so it is
  a bound, not a better score; not a mend for 26.8 %; no gain claimed. All official places among the 11 sit in three storms (10 of 40,
  3 base hits), so (iii) can move only between -3 and +7 hits.

Operations note 72 (30 Dec 10:52Z; before any 28 Dec report is read): READ1_FRESH1 applies here too. At its own read 1, labels_window.yml is
dispatched afresh over the full rule window (28 Dec 06Z - 29 Dec 21Z, Op note 61) and the reading is taken from that one fresh pair, with the
checks of 24 Dec Op note 94. The scorer changes of 24 Dec Op note 94 (GRID150, length shares) apply to this storm as well.

- LEAD_PEAK1 additions (11:51Z, before its re-post is queued or read; not deciding): (a) count how many of the 20 roads that close in both
  ev20150531 and ev20180302 in the spin1 reading (autopilot's list: 297 300 302 13823 15393 15405 16329 20776 27813 28034 30342 33711 45459
  45501 45502 46341 46350 46356 52428 52497) stay at 30 cm or more in each storm; expected 5 or fewer in each; (b) if more than 5 stay in
  either, the water is not only a pre-onset pulse: stop and go to START_POOL1; (c) a second re-post with PROTO_RC_START_H=rain plus
  after_onset, labelled descriptive (what a live run would use).

Operations note 73 (30 Dec 11:52Z; open storms only, no held-out storm, no 24 / 28 Dec report read): OPEN_SPIN1 read at 11 of 11 (collected 11:22Z).
- (i) PASS: no missing rain hour in any of the 11; 12 h added in all.
- (iii), as registered (base_v1 with the 11 swapped in, 62 storms): official 3 % rate 11/40 = 27.5 % -> 9/40 = 22.5 % (exactly 5.0 points);
  red-line 2/40 unchanged; flags 130 -> 169 of 291,105; crowd 3 % 16.6 -> 14.2 of 195. 4 of 15 cold starts not mended (the a2 / a3 storms).
  The two lost hits are hairline: EV20150531-004 (2.9 cm, rank 198 of 214 -> 3.7 cm, rank 229) and EV20160729-002 (0.8 cm, rank 181 of 202
  -> 0.2 cm, rank 615) (autopilot's ranks; hit counts reproduced here); no physics is read into them.
- Main finding: the lead-in did not remove the start-up water; it kept more. Closures 5 -> 23 (ev20150531) and 5 -> 25 (ev20180302); 20 of
  them are the same roads in both storms, all 20 within 4 cm of each other, though neither storm had rain in the added 12 h. Likely cause
  (code read, not run): the start snapshot is taken at rain onset, now about 12 h in, but the peak over the whole run (PROTO_RC_PEAK=all), so
  the pulse from channels starting a third full rises and drains before the onset and is kept: PRERAIN_PEAK1's fault, moved into these storms.
- (ii) cannot be read from the saved files (no crossing times). Its wording could pass on a technicality, because the pulse now crosses
  before the original t0. Beside it: closure depths of the five watch roads (52428, 52497, 46437, 20776, 27813) are still 31, 31, 26, 49, 38 cm
  (ev20150531) and 32, 32, 27, 49, 39 cm (ev20180302). (iv) therefore applies: look at the start state itself (START_POOL1).
- Not registered, descriptive only: rcpeak_v1 for 51 storms plus spin1 for 11 gives 7 of 40 (17.5 %), 141 flags; 27.5 % rests on 4 fragile hits.
- Public ensemble (code read): forecast.yml calls forecast_kofn.py ensemble without --issue, so the issue-hour rule guards only the District
  shadow run; a pulse after an early onset in the lead-in could pass the public rise rule. No proven public case; counts-only replay listed.

Operations note 74 (30 Dec 12:50Z; open storms only; no held-out storm and no 24 / 28 Dec report read): LEAD_PEAK1 read (beside OPEN_SPIN1, not deciding).
- Reproduced with proto/runoff/g5_eval.py per_site, base_v1 with the 11 swapped in, 62 storms (crowd = summed 3 % hits of 195 sites):
  registered spin1: official 9/40, red-line 2/40, flags 169, crowd 14.2; lp (start 12 h + after_onset): 11/40, red-line 1/40, flags 122,
  crowd 16.2; lprain (start at rain onset + after_onset, descriptive): 11/40, red-line 1/40, flags 121, crowd 17.2. No mark moves.
- (a) of the 20 roads, 0 stay at 30 cm in ev20150531 and 0 in ev20180302 in both re-posts, so (b) does not trigger: in these two storms the
  water was a pre-onset pulse only. 'No road deeper by more than 1 cm': lprain passes in all 11; lp does not (ev20250306 40 roads, up to
  5 cm; ev20231218 4, up to 2 cm; ev20230501 1). start_snapshot_h = 12.0 not checked: the re-post published only score_v2 and segpd.
- One of the two open-storm red-line hits was start-up water: EV20150531-003 (Route 9 Framingham) goes from 36.8 cm to 7.0 cm in lp (still a
  3 % hit) (autopilot's depths; the red-line count 2 -> 1 is reproduced here). This corrects Op note 69's line that both red-line hits stay.
- Not registered, descriptive only: rcpeak_v1 for 51 storms plus lp for 11: 9/40, red-line 1/40, flags 94.
- The 28 Dec storm archive's automatic files (obs/lsr.csv, per-box matches, score.json; commit 835280a1e) exist and stay unopened; read 1 of
  that storm comes from the fresh pull (Op note 72).

Operations note 75 (30 Dec 13:51Z; shadow District run and gauges only, no flood report read): WET_LOSS28 read (docs/proto/turing/d10_dec2026_28_wetloss).
- Mark (a), model storm peak / (measured peak minus base at 27 Dec 18Z): with docs/proto/obs/gauges_dec2026_28.json as saved at 02:00Z on 30 Dec:
  Fitchburg 1.24, Squannacook 2.19, Maynard 3.01, Ashland 1.65, Millbury 0.98, Northbridge 1.35: 4 of 6 in 0.5 to 2, NOT met.
- That file stops the Squannacook record at 14Z on 29 Dec while still rising (the fault that excluded Leominster). The hourly gauge copies
  saved in the repo before this run landed (from 04:54Z on 30 Dec) hold its later readings: peak 45.3 m3/s at 01Z on 30 Dec, so ratio 1.57;
  Maynard's peak there is 48.7 m3/s, ratio 2.84, still out. Completed record (docs/proto/obs/gauges_dec2026_28_v2.json, same merge rule):
  5 of 6 in 0.5 to 2: MET. Order of discovery: the autopilot found the late Squannacook reading after seeing the fail, and it is confirmed
  here from copies saved before the run's result existed. Decision: the completed record is the measured peak the mark asks for, so (a) is
  MET; the saved-file fail is stated beside it, and the 0.5 to 2 band and 5 of 6 are not moved. Leominster, reported not judged: 1.20.
- (b) roads at P >= 0.5: 384 of 45,099 (0.85 %); all 12 of D10_28 kept; 41 in Worcester, 1 highway, 85 over 30 cm for more than 24 h
  (autopilot's breakdown; total and the 12 reproduced here). Overlap with the rebuild's 28 Dec list: not computed yet (different road ids).
  This is a sensitivity to soak-in settings, not a truth and not a 3 % result; no tuning on this storm; VOL1's 'no more volume tweaks' stands.
- MassDOT repeat sites, a lead only (looked after the run, sites not storm-dated): the run's report has 8 of 30 with a flagged road within
  150 m (D10_28: 0). Autopilot's midpoint check at equal list lengths is too few to tell lists apart.
- Correction to the caveat of Op notes 64, 65 and 71: 12 roads is the dry end and 384 the wet end of the same engine on the same rain.

Operations note 76 (30 Dec 18:53Z; open storms only; no held-out storm and no 24 / 28 Dec report read): START_POOL1 arm 1b and SCORE_START0.
- START_POOL1 arm 1b (docs/proto/turing/start_pool1_arm1b): zero rain, LF_BASEFLOW_WATER=0: 0 of the 20 roads close, 0 roads at P >= 0.5 in the
  box (arm 1: 61), highest P 0.15. By the mark fixed before it ran (5 or fewer), the 21 Dec change ALREADY REMOVED the pulse in this box.
  The two runs differ only in LF_BASEFLOW_WATER: no commit between their code shas (73144321, 0cf563cd) touches sim/, prototype.py or
  forecast_ens.py. Water in the box at 24 h (LISFLOOD .mass Vol column): 1.39 million m3 (arm 1) against 0.23 million m3 (arm 1b). One box,
  no rain: it shows the start pulse is gone, not that rivers behave. Arm 2 is closed as not needed.
- So the open-storm table and the held-out 26.8 % come from runs whose lakes start with channel water (the 13 Dec pin predates the switch),
  a setting the live map dropped on 21 Dec. The held-out restatement stays in SETTINGS_PARITY1 step 3 and is not run now.
- SCORE_START0, written before running: the 15 open storms that open in rain (OPEN_SPIN1 list), LF_BASEFLOW_WATER=0, all else as open_base_v1,
  no lead-in, pin 45adfa29 (= cc20a788 plus only the LF_BASEFLOW_WATER switch, 4 lines; kept reachable from main by a merge that changes no
  file). Checks: (a) the 20 Framingham roads stay under 30 cm in ev20150531 and ev20180302 unless they cross after the rain starts;
  (b) official 3 % rate, red-line rate and flagged share with these 15 swapped into base_v1, printed beside 27.5 % (base) and LEAD_PEAK1's
  27.5 %; no gain claimed; under 5 points is noise; (c) peak flow at each box's gauges (w9 log line) not more than 5 % lower than with
  setting 1, otherwise the report says rivers start emptier.

- **Op note 77 (30 Dec 23:10Z, SCORE_START0 first read, 14 of 15 storms; not final):** collected 21:35Z into docs/proto/events_open/bw0_v1
  (RESULT_BASE.md section bw0_v1). Rain is the same as base_v1 (same box-mean totals in the w9 logs). (a) holds: none of the 20 Framingham
  roads reaches 30 cm in ev20150531 (max 13.1 cm; base 49.8 cm, 4 roads over 30 cm) or ev20180302 (max 5.7 cm; base 35.7 cm, 2 roads).
  (b) with the 14 swapped into base_v1: official 3 % rate 11/40 = 27.5 % if ev20180814 keeps its base result, 10 of the other 37
  without it, so 10 to 13 of 40 until it is run (it holds 3 sites, 1 hit in base); red-line 1/40 (base 2/40, the lost one was start-up
  water in ev20150531); flags 121 of 291,105 (base 130); crowd 15.8 of 195 (base 16.6). No gain claimed; under 5 points is noise.
  (c) cannot be read: these boxes have no gauges in the run (the w9 'gauge peak flow' line is empty in both settings), so nothing here
  shows whether rivers start emptier; RIVER_EMPTY1 (BACKLOG) is the run that would. ev20180814 failed because its rain was never staged
  on mrms-cache under that name (only ev20180814w3 is; base_v1 read it from the IEM archive, now gone); staging dispatched 22:54Z, the
  one task re-runs after it. Not "all checks passed".

- **Op note 78 (31 Dec 00:05Z, correction to Op notes 76 and 77 and to DEM_CREST3; RIVER_EMPTY1):** LF_BASEFLOW_WATER=0 does not remove
  start water from lake and reservoir cells only. w9 zeroes the start depth wherever channels30 'water' is set, and sim/channels_grid.py
  builds that mask as (flowlines wider than a cell buffered to their width, or NHD artificial paths, ftype 558, buffered 60 m) OR
  (channel cells draining more than 50 km2). Checked in the code 31 Dec 00Z. So it also empties every river channel over 50 km2, and
  ftype 558 paths run through wide rivers as well as lakes. The autopilot's numbers fit: the DEM_CREST3 drops of 0.22 m (Fitchburg) and
  0.30 m (Leominster) equal the code's own river start depth at those drainage areas. Wherever 'lake / reservoir cells' is written about
  this setting (CHANGELOG 21 Dec, DEM_CREST3_RESULT, START_POOL1, Op notes 76-77, the w9 log line), read 'water-mask cells: lakes, wide
  rivers and channels over 50 km2'. The results stand as measured (the 20 Framingham roads and Ash Street clear with the setting); which
  cells made them is not known yet. Test plan: docs/proto/calib/PREREG_RIVER_BASE1.md.

- **Op note 79 (31 Dec 01:05Z, SCORE_START0 final, 15 of 15; closes Op note 77's open range):** ev20180814 landed 00:15Z (3 sites,
  1 hit at 3 %, 0 flags, the same as base_v1). With the 15 swapped into base_v1: official 3 % rate 11/40 = 27.5 % (base 27.5 %),
  red-line 1/40 (base 2/40; the lost one was start-up water in ev20150531), flags 121 of 291,105 (base 130), crowd 15.8 of 195 (base 16.6).
  The 15 alone: official 4/13, red-line 0/13, 1 flag. CUT_DEPTH1: median depth at the 3 % cut 1.0 cm, under 5 cm in 14 of 15 storms;
  10 of 13 official sites have under 1 cm on their own road. Verdict: (a) holds, (b) no change (11/40 against 11/40), no gain claimed;
  (c) cannot be read (no gauges in these boxes). Not "all checks passed". Rain caveat: ev20180814 was re-run on rain staged from the
  dynamical.org copy (box mean 18.9 mm, max 47.3 mm in the stage report) where base_v1 read IEM (w9 log: mean 17 mm, max 31 mm), so its
  hit is not a pure setting comparison; the other 14 storms read the same rain in both runs. Also read with Op note 78: the setting
  empties river channels over 50 km2 as well as lakes. Held-out 26.8 % untouched. (The storm's folder still holds the FAILED marker of
  the first attempt beside the new files; the new files are the result.)

- **Op note 80 (2 Jan 2027 03:15Z, READ1_TIME28; written before any 28 Dec report is read; no report opened):** read 1 is taken at
  3 Jan 2027 21:00Z (4 PM ET Sunday): the rule window ends 29 Dec 21Z (Op note 61), plus 5 days, counted as for 24 Dec (window end
  26 Dec 03Z, read 31 Dec 03Z). The Sunday report at 8:23 AM ET comes before it and says the storm is not read yet. Worcester's calls
  arrive 1 to 2 days late, so the 5 days cover them. Prepared now, so nothing is mended after reading:
  (a) the fresh pull (Op note 72): labels_window.yml with storm arc20261228, t0 2026-12-28T06:00Z, t1 2026-12-29T21:00Z,
      out proto/data/labels_arc20261228_read1_auto.csv; dispatched at read 1, not before; the run log must say ok for LSR, MassDOT and
      SeeClickFix (24 Dec Op note 94).
  (b) the scorer changes of 24 Dec Op note 94 (GRID150, length shares) are in proto/forward_score.py for both storms. The MassDOT row rule
      of 24 Dec Op note 95 (ROW_MIX1, proto/row_mix1.py) is run for this storm too; every 28 Dec window row was logged after the
      25 Dec 07:56Z parser fix, so it can move no row, and the read prints that count (expected 0).
  (c) dry run done on open material: forward_score.py selftest and row_mix1.py selftest pass; the 24 Dec read 1 score is reproduced
      exactly from its saved reports file (reports, places, counts-only flag and every list); and storm 28 was scored on six made-up points
      (three on list c roads, three off the roster), no real report: every storm-28 list loads (c, c_sens_00z, d, e, f, a, b and their
      length and similar-traffic cuts), the three off-roster points miss everywhere and the made-up file was not kept.
  Report form: prediction rate at 3 % of roads, the red-line rate (list b) and the share of roads flagged beside it; under 5 located
  places, counts only. One storm adopts nothing; 26.8 % (33 of 123) stays the headline.

- **Op note 81 (2 Jan 2027 12:55Z, READ1_HOLD28; no report opened):** read 1 is HELD. At 3 Jan 21:00Z the fresh pull of Op note 80 (a) is
  still dispatched, so the reports are saved while the sources hold them, but the file is not opened, counted or scored. Nothing of
  Op notes 80 (b) and (c) changes. The read waits until Mo has reviewed the one-page test plan of version 1 (his rule of 2 Jan: first a
  working version, then proof against the simplest baselines). The 24 Dec read 1 (31 Dec) stands as taken.
