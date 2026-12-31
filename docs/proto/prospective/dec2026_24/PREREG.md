# 24 Dec 2026 storm: second cold-season forward test (written 18 Dec 2026, ~20:15Z, before any HRRR cycle covers the storm)

From the autopilot hand-off of 18 Dec 19:44Z, checked and amended by the thread. At writing, the NBM 18Z outlook gives Thursday 24 Dec
a District 3 mean of 42.9 mm, a town maximum of 51.1 mm and a 24 h maximum of 52.3 mm (day 6, uncertain). The newest HRRR cycle in the
ledger reaches 20 Dec; none covers 24 Dec. If no rain over 2 mm falls anywhere in District 3 between 23 Dec 12Z and 26 Dec 12Z, this test
lapses and is recorded as "no storm".

Nothing in this file changes the live model, the map, or any setting. The model scored is the live model as it stands at the issue cycle.

## Rules carried over from the 14-15 Dec test (docs/proto/prospective/dec2026/PREREG.md), with its amendments built in

1. Issue cycle: the last HRRR cycle before radar (MRMS RadarOnly 1 h QPE, District 3 towns) first shows more than 2 mm in an hour anywhere
   in District 3. Second reading: the last cycle before the first hour with a District-mean rate of 1 mm/h or more.
2. Checks 1-5 and 7-12 of dec2026/PREREG.md (false alarms, report classes, gauges with a rise of at least 0.3 m against bands I and III,
   live-map sanity, replay on a miss, rain by cycle, members, ground, windows, the East Park Terrace suspect), applied unchanged.
3. Storm period (changed from dec2026 after 17 Dec showed the fixed cap cut off the storm): check 1's radar 24 h maximum and the report
   window both run from the issue cycle to 12 h after the last hour with radar over 2 mm anywhere in District 3. There is no fixed clock cap.
4. Ranking run: the issue cycle's whole-District shadow run if it finishes before radar first shows over 2 mm; otherwise the newest finished
   District run before that moment. Score per segment as in dec2026 check 6 (peak depth from the rain-onset frame on, minus the depth at
   that frame). List: the top 3 % of the District's road segments by that score, positive scores only; if fewer than 3 % score above
   zero, the list is shorter and its share is stated. Written to the storm archive as `forecast/top3pct.csv` with run id and commit.
5. CRITICAL.csv frozen in the storm archive before radar first shows over 2 mm, with lists:
   (a) every segment classed likely or possible in any archived cycle;
   (b) the MassDOT repeat-flood sites (`proto/data/massdot_repeat_flood_d3.csv`) whose town is in any archived cycle's gate list;
   (c) the top 3 % list of rule 4;
   (d) new: the static H x V x C top 3 % of the District's road segments, the score of `proto/static_compare.py`
       ((FEMA SFHA share / 100 + [HAND <= H*]) x vulnerability x log10(1 + AADT), H* from benchmark_v3.json), computed once on the same
       District segment set as (c) and committed before the storm. It does not depend on rain, so it can be built now.

## Scoring

6. Scorer: `proto/prospective_dec2026_score.py` (copied for this storm, logic unchanged), matching each located report to the segments of
   the ranking run's own road geometry within 30 m. The held-out-storm scorer disagreement on one site (aug2026 written record X01,
   catalogue vs deployed geometry, LIT1 note) is about the 23 held-out storms, not this test; it is worked separately and does not change
   this rule. Lists (c) and (d) use the same geometry, so they are scored on one footing.
7. Located reports come from the check 2 sources only (NWS LSR, NCEI Storm Events, MassDOT events log). SeeClickFix and other crowd reports
   are descriptive, as before.
8. For each located report: which of lists (a)-(d) it lies within 30 m of. Report the hit rates of (c), (d), (b), and the matched-random
   rate for the same share and 30 m rule (0.066 at a full 3 %; recomputed for a shorter list). Fewer than 5 located reports: counts only,
   no skill claimed for any list. One storm changes no setting.

## Holiday reports

9. Christmas Eve and Day may thin reporting. Labels are read twice, and the test is scored once on each, with no model or rule change between:
   - read 1: storm end + 5 days (LSR, MassDOT events log, SeeClickFix);
   - read 2: when NCEI Storm Events publishes December 2026.
   Both are reported; read 2 is the final one.

## Ground and snow (descriptive only)

10. At the issue cycle: CFGI, the NWM top-soil percentile, and SNODAS snow water equivalent (District mean and max, from live/snow.json).
    If the District-mean SWE exceeds 10 mm, the test is tagged "rain on snow" and the rain-only gate's missing melt is reported beside check 1
    (town 24 h rain alone vs rain + SWE against the 40 mm gate). No setting changes from this.

## Operations (not scoring rules)

- From 22 Dec 12Z, District shadow runs go ahead of the storm-ladder jobs on Turing; the queue runner change of 18 Dec (small jobs pass a
  deferred array) is checked on that day.
- The ECMWF outlook fetch was fixed on 18 Dec (Google Cloud mirror first); the outlook's 25/50 mm probabilities for this storm are reported
  as a descriptive line, unscored.

## Amendment 1 (20 Dec 2026, ~11:30Z; the newest HRRR cycle reaches 22 Dec, none covers 24 Dec)

From the autopilot hand-offs of 19 Dec 04:45Z, 07:45Z and 09:45Z, checked by the thread. No pass/fail rule changes.

11. List (d) is frozen now: `STATIC_TOP3.csv` in this folder, built by `proto/prospective_static_list.py` from the whole-District
    features file (45,099 segments; top 1,353; 25,420 score above 0; 1 segment at the cut score, ties broken by segment id).
    Known weakness, written before the storm: HAND is 0 m for about half of all District segments (the stream mask includes the water
    mask), so the static score leans on the flood-zone share and traffic. A fixed HAND would be scored later beside it, descriptive only.
12. Storm type: tag the storm "24 h only" if no town crosses the 6 h gate at the issue cycle, "mixed" if radar later shows over 25 mm in
    6 h in any town. All 23 held-out storms with road labels are short summer storms; this one is long, moderate and on wet ground, so
    its list (c) and (d) rates are reported on their own and never pooled into the headline or used to change a setting.
13. Gauges (check 3) are the main physical read: for each District 3 gauge with an observed rise of 0.3 m or more, give the model to
    observed ratio beside the winter median already measured (0.13-0.38, coldseason/RESULT.md).
14. Expectation written now: the model runs low on water (DEPTH1, HWM2010: 1.2 m low at 62 marks), so a quiet or near-quiet District
    forecast is likely even if rivers and low roads flood. Such a miss goes to the replay check and is not read as a model-wide failure.
15. District shadow runs: whether they start 12 h early (SPINUP_D3.md) is settled before 22 Dec 00Z and written here; if not adopted,
    list (a) also reports each segment's onset frame.

## Operations note (20 Dec 2026, ~15:00Z; no HRRR cycle covers 24 Dec yet)

16. Item 15 settled: SPINUP_D3 passed all four checks (docs/proto/forecast/spinup/RESULT.md). From now on District shadow runs start 12 h
    early on observed radar rain and keep snow out of the water, as the live forecast does. List (a) is built from these runs.

## Amendment 2 (21 Dec 2026, ~02:45Z; the newest HRRR cycle reaches 22 Dec, none covers 24 Dec)

From the autopilot hand-offs of 20 Dec 19:45Z and 22:45Z and 21 Dec 01:45Z, checked by the thread. Descriptive lines only; no pass/fail
rule changes, no setting changes, lists (a)-(d) unchanged.

17. Crowd reports in tiers. SeeClickFix stays descriptive (rule 7), but its reports are now split before anything is read, because the
    "flood" tag also catches drain upkeep (in docs/proto/obs/round3/scf_flood_d3.csv only 935 of 3,549 rows have a flood or washout type):
    - A: the request type says flood, flooding, washout or standing water;
    - B: a drain, catch-basin or storm-drain type AND the text says flood, flooding, standing water, ponding, puddle, "not taking water",
      "water in the road", backed up or overflow;
    - C: everything else; kept in the file, never used as a label.
    Crowd counts are given for A and for A+B, never for C. Tiers are assigned by issue id; no row is deleted.
18. Upper-case arm, descriptive only. One extra District member on the issue cycle: member m0's HRRR rain multiplied by
    s = (ECMWF ensemble 75th-percentile town maximum for 24 Dec, from the outlook at the issue cycle) / (m0's District 24 h maximum),
    rounded to 0.05 and held between 1.0 and 2.0 (the multiplier also scales the 12 h radar spin-up). It runs after the 8 main members,
    never ahead of them, with no site output. It records: roads at P >= 0.5, culverts overtopped, and every road that is red-line in the
    upper case but not in the main run. It is not scored, changes no list, and is not pooled with anything. If the outlook has no ECMWF
    run at the issue cycle, the arm is not run.
19. Correction to item 12: "on wet ground" was a guess. On 20 Dec the NWM top-soil percentile was 68 (normal) and 5-day rain 24 mm
    (AMC II). Check 9's ground reading at the issue cycle decides how the storm is described.

Operations note 20 (21 Dec ~19:00Z, before the upper-case arm runs): the arm's RAIN_SCALE now scales only the HRRR forecast hours on the
District path; the 12 observed spin-up hours are kept as observed (w9_lisflood.py fix, PREREG_DEM_CREST2 Amendment 1). This matches the
arm as written in Amendment 2 (m0's forecast rain x s); before the fix the spin-up rain would have been scaled too. No other change.

Operations note 21 (21 Dec ~22:10Z, before the 22 Dec 12Z shadow runs): LF_BASEFLOW_WATER=0 (no channel start water on lake and
reservoir cells) is live in the forecast and the District shadow runs (docs/proto/depth/DEM_CREST3_RESULT.md: all checks passed;
on the 21 Dec 12Z member it removes the Ash Street, Clinton false closure and changes nothing else). So the shadow runs of the 24 Dec
test run with it; the known-artifact fallback for Ash Street is no longer needed. Scoring rules and the frozen lists do not change.

## Amendment 3 (22 Dec 2026, committed 03:50Z, revised 03:54Z; the newest HRRR cycle read is 22 Dec 00Z, which reaches 24 Dec 00Z; none covers the storm)

From the autopilot hand-offs of 22 Dec 02:45Z and 03:45Z, checked by the thread. It fixes how item 18's numerator is computed; no
scoring rule, list, setting or threshold changes. Written before the 22 Dec 06Z HRRR cycle (the first to reach the Flood Watch onset) is read.

20. Item 18 could not run as written: the outlook holds only ECMWF exceedance probabilities (P(24 h >= 25 mm), P(24 h >= 50 mm), the
    open-data 'ep' file), not an amount. From now on the numerator is computed by `proto/prospective_upper.py ec75` from the ensemble
    members (open-data 'ef' files, total precipitation; the control is not in those files, so 50 perturbed members):
    - windows: the 24 h windows, 12 h apart, that overlap the local day 24 Dec (America/New_York) by 12 h or more, the same rule the
      outlook uses (for a 12Z run: 24 Dec 00Z-25 Dec 00Z and 24 Dec 12Z-25 Dec 12Z);
    - per member and window: each town's value is the largest 24 h total over its grid points; the member's District maximum is the
      largest town value (like m0's District 24 h maximum); q75 = 75th percentile across members (numpy linear); the larger window wins;
    - ECMWF run: the newest 00Z or 12Z run whose 'ef' files for those steps are posted when the issue cycle is read (Google Cloud
      mirror first, then AWS), recorded with the result. Fewer than 40 members readable, or no such run: the arm is not run, and that is
      recorded. No value is chosen after the fact.
    - denominator: m0's District 24 h maximum = the issue cycle gate's District `max24h_mm` (HRRR, running 24 h maximum over its horizon).
    - s = q75 / denominator, rounded to 0.05, held between 1.0 and 2.0 (`proto/prospective_upper.py scale`), the unrounded ratio recorded.
      If s is 1.0 after rounding the arm is not run (it would repeat m0): recorded as "not run: s = 1.0 (raw x.xx)". Operations note 20
      stands: s scales the HRRR forecast hours only, not the 12 observed spin-up hours.
    The arm stays descriptive only, after the 8 main members, unscored, never pooled.
    Revision note: the first version committed at 03:50Z took a per-grid-point 75th percentile, then the largest town. It was replaced
    at 03:54Z, before any HRRR cycle covering the storm was read, by the per-member District maximum above, which matches the
    denominator (one District maximum per forecast). Both values of the dry pull are kept in `upper_dry/`.

Checks (written in this amendment; the dry pulls ran on an ECMWF run that is not the issue-cycle run and read no HRRR):
- (a) selftest passes: windows for 12Z and 00Z runs, q75 and the per-point version on a hand-made ensemble, rounding, the 1.0-2.0 hold;
- (b) a pull reads at least 40 members at every step and gives a finite q75; cross-check against the 'ep' file: where the outlook says
      P(50 mm+) is 100% in some town for 24 Dec, at least half the members' District maxima are 50 mm or more;
- (c) s lands in [1.0, 2.0]; a small denominator is held to 2.0; s = 1.0 gives "not run".

Dry pull result (`upper_dry/`): ECMWF 21 Dec 12Z, 50 members at steps 60/72/84/96 from the Google mirror. q75 = 105.3 mm (window 24 Dec
12Z-25 Dec 12Z; most common top town Dudley); member median 85.6 mm; all 50 members reach 50 mm (the outlook's 'ep' says P(50 mm+) =
100%), so (b) passes. First version: 97.6 mm. Against a stand-in denominator (the outlook's NBM 22 Dec 01Z 24 h maximum, 84.1 mm; not
m0, used only to exercise the code) s = 1.25 (raw 1.252); against 30 mm, 2.0 (held); against 110 mm, 1.0 -> "not run". Checks (a)-(c) pass.

Operations note 22 (22 Dec 05:49Z): DEM_CREST3's live check passed on the 22 Dec 00Z shadow cycle (8 of 8 members with
LF_BASEFLOW_WATER=0; Ash Street closed in 0 of 8). In the 24 Dec score text, Ash Street, Clinton is called a known artifact only for
shadow cycles up to 21 Dec 18Z; from 22 Dec 00Z on it is scored like any other road. No rule or list changes.

## Amendment 4 (22 Dec 2026, committed 06:50Z; descriptive only; written before 23 Dec 12Z and before any gauge reading of the storm)

From the autopilot hand-off of 22 Dec 06:45Z (drainage-area extent on the live path), checked by the thread. No rule, list or setting changes.

21. The District shadow runs (forecast_d3.slurm, the whole-District box) set no inflow, so a river entering the box brings none of its
    upstream water. `proto/edge_inflow.py` (GitHub Actions, `edge_inflow.yml`) lists every river entering the box with at least 10 km2
    upstream (`EDGE_INFLOW.csv`) and, for each District 3 USGS gauge in the box, its NLDI basin and the share outside the box
    (`EDGE_GAUGES.csv`). A gauge is "edge-starved" when more than 20 % of its basin lies outside the box (that water reaches it only
    through entries that get no inflow).
22. In check 3, edge-starved gauges are reported apart from the others, so a low modelled rise there is not read as a soak-in or
    rain-volume error (VOL1).
23. Expectation, written now: edge-starved gauges show a smaller modelled-to-observed rise ratio than the other gauges. If no entry
    reaches 10 km2, or no gauge is edge-starved, that is recorded and the item closes.

Operations note 23 (22 Dec, before the table is regenerated): the first EDGE_INFLOW.csv (07:14Z) counted river exits as entries
(EDGE1, docs/proto/inflow/PREREG_EDGE1.md). The table is regenerated with the direction test before the 24 Dec 12Z cycle; the gauge
shares (edge-starved, item 21) do not depend on it. Amendment 4 stays descriptive.

Operations note 24 (22 Dec, before the 12Z cycle; operations only, not scoring): from the 22 Dec 12Z cycle the thread logs when each
shadow member is requested, started and built. If a member is still pending 30 min after it was requested while DESIGN3 (design_v3b) tasks
are running, the DESIGN3 array tasks that have not started are cancelled through the queue ("<id>@<tasks>", nothing that ran is lost)
and queued again after the storm. The 12Z issue cycle also runs `proto/prospective_upper.py ec75` on the newest posted ECMWF run (item 20).

Operations note 25 (22 Dec 13:48Z; site wording only): OUTLOOK_WIN1. The outlook called a day "below the flood-model threshold in the 48 h
forecast" when the HRRR window touched it by one hour (06Z cycle: window ends 24 Dec 06Z, the local day starts 05Z), and it named
"Flood Watch" twice. A day now counts as inside the window only if the window covers its end or holds 80 % or more of the day's NBM rain;
otherwise it reads "Heavy rain possible: the 48 h forecast reaches only the start (to <local time>)", level 3. No gate, threshold, scoring
rule or frozen list changes.
Check (13:52Z test run, test_win1_outlook.json): 24 Dec reads the partial wording, level 3 as before; "Flood Watch" once per day; no other day's level
or wording changed against the live 13:03Z outlook. Passed; live from the next outlook build.

Operations note 26 (22 Dec 15:04Z; operations only): "the 12Z issue cycle" in note 24 is loose wording. The issue cycle is item 1's (the
last HRRR cycle before radar first shows over 2 mm in an hour in District 3), so item 20's reading is taken then, not at 22 Dec 12Z. The
22 Dec 12Z HRRR cycle reaches only 24 Dec 12Z: District 24 h maximum 8.7 mm, 6 h maximum 7.8 mm (window ending 24 Dec 06Z), no town over
the gate. A second dry pull of item 20 at this cycle, on ECMWF 22 Dec 00Z (50 members): 75th-percentile town maximum 116.9 mm (Dudley, window
24 Dec 12Z to 25 Dec 12Z; member median 97.7 mm; every member at 50 mm or more). File: upper_12z/ec75_run2026122200.json. Recorded only.

Operations note 27 (22 Dec 19:50Z; written before any HRRR cycle covers the onset; operations only): which run is expected to rank.
Items 1 and 4 read with a cycle's init time: the issue cycle is the newest 00/06/12/18Z cycle that starts before radar first shows more
than 2 mm in an hour (onset T); the ranking run is that cycle's District run if its map is finished before T, else the newest District run
finished before T. Clock on the 22 Dec 12Z pattern: request at cycle + 2 h 18 min (queue runner, auto_d3), issue-member map at cycle
+ 4 h 28 min. If ISSUE_LATENCY1 removes the 53 min queue wait, about cycle + 3 h 40 min (not yet shown; checks on 23 Dec 06Z or 12Z).

| onset T (24 Dec, UTC) | issue cycle | its map done (old / if faster) | ranking run if T is earlier than that |
|---|---|---|---|
| 00:00-06:00 | 24 Dec 00Z | 04:28 / ~03:40 | 23 Dec 18Z (map ~22:28 / ~21:40 on 23 Dec) |
| 06:00-12:00 | 24 Dec 06Z | 10:28 / ~09:40 | 24 Dec 00Z |
| 12:00-18:00 | 24 Dec 12Z | 16:28 / ~15:40 | 24 Dec 06Z |

Expected from the NBM 13Z outlook (6 h District mean 0.47 mm, max 1.8 mm for 06-12Z; mean 14.9 mm, max 26.2 mm for 12-18Z): onset
between 12Z and 15Z, so the issue cycle is 24 Dec 12Z and the ranking run is the 24 Dec 06Z District run, unless onset comes after its
map. If radar passes 2 mm before 12Z, the table above decides. The thread logs request and finish times of the 23 Dec 18Z, 24 Dec 00Z
and 24 Dec 06Z District runs here as they happen.

Operations note 28 (22 Dec 21:49Z; data completeness, operations only): the 22 Dec 18Z HRRR cycle was read with forecast hour 46 (24 Dec
16Z) missing, counted as zero rain, inside the District 6 h maximum window. The hour was on AWS later (posted after f48). From now on
sim/colab/hrrr_rain.py retries a missing hour that lies before the last posted hour, up to 3 times 60 s apart, in the gate and in every
flood run (Actions and Turing). Check, written now: in the 23 Dec 00Z and 06Z cycles (and every cycle that feeds the 24 Dec runs) no hour
from 24 Dec 06Z on is missing. If one still is in a member used for ranking, that member is flagged "rain low (hour missing)" in the
scoring notes before it is used.

Operations note 29 (23 Dec 04:47Z; readiness before onset, written before the 24 Dec 06Z cycle; nothing here changes a rule):
- Report sources (rule 7): archive_followup.yml collects NWS LSR, NCEI Storm Events (re-checked weekly 45-200 days after the storm) and
  the MassDOT roadway-events log for the storm window (last runs 22 Dec 11:47Z and 21:33Z, success); events_log.yml runs every ~20 min
  (04:23Z and 04:43Z success). The storm archive folder docs/proto/archive/20261224_arc20261224 exists.
- Storm window (rule 3): from the issue cycle to 12 h after the last hour with radar over 2 mm anywhere in District 3; the radar now has
  a second source (MRMS_FALLBACK1), and the archived hourly QPE is checked for gaps after 25 Dec.
- At the issue cycle, as notes only: the HOLLOW1 roads (docs/proto/hollow/HOLLOW1.csv) in towns over the gate are listed beside the
  ranking list; the ECMWF upper-case reading (item 20) is taken; CRITICAL.csv is frozen before radar passes 2 mm (rule 5).
- Checks before scoring, written now: (i) the ranking run's members carry LF_BASEFLOW_WATER=0 and no missing HRRR hour from 24 Dec 06Z on
  (Op note 28); (ii) the public 00Z forecast of 23 Dec was published from 18 of 32 box runs first (cancelled by mistake, then redone; see
  AUTOPILOT_LOG 23 Dec): the box runs are not scored (the shadow District run is), so this does not touch scoring.

Operations note 30 (23 Dec 11:47Z; written before the 24 Dec 00Z cycle and before any rain; how this storm relates to the 7 Jan plan):
- Rules 1-9 above are what counts for this storm: located reports from the check 2 sources (NWS LSR, NCEI Storm Events, MassDOT events
  log) within 30 m of a list segment, the storm window of rule 3, two label reads (storm end + 5 days; NCEI December 2026). Nothing in
  them changes for RANK1 or any later fix.
- RANK1 (the ranking fix, plan revised 23 Dec; rules to be written 26-27 Dec) is tuned on the open storms only. This storm is not an open
  storm for RANK1: its labels are not used to choose RANK1's inputs or weights, even if read 1 arrives before RANK1 is frozen.
- Once RANK1 is frozen, it is scored on this storm too, from the same frozen ranking run and archive, with rules 6-8 unchanged, as a
  descriptive line beside lists (c) and (d). It does not enter the 7 Jan decision, which is the 23 held-out storms only (rule 8: one storm
  changes no setting).
- The 23 Dec 00Z public forecast was overwritten at 09:06Z by an older re-run and put back at 09:47Z (AUTOPILOT_LOG 23 Dec; RERUN_GATE1).
  Box runs are not scored, so scoring is not touched. RERUN_GATE1 check (c) is read on the 24 Dec 00Z, 06Z and 12Z cycles.

Operations note 31 (23 Dec 14:48Z; before any rain; data kept for the descriptive RANK1 line of Op note 30; no rule or code change):
- Per-segment time series: prototype.py already writes, for every road segment in the District run (not only those on the site map),
  the 5-minute storm-added depth series (d, cm above the start-up snapshot, capped at 255), peak depth, hours over 15 cm and 30 cm and the
  arrival time, in each member's post output on Turing. Hours over 0.10 m = 5 min x the frames with d >= 10. The start-up (pre-storm)
  water level per segment is read from the run's saved 5-minute depth frames at the start-up frame. So no post-step change is needed
  before the 25 Dec 00Z cycle, and none is made during the storm (freeze).
- Retention: once the ranking run of rule 4 is known, its members' post outputs and frames are backed up off Turing scratch
  (proto/turing/backup_hf.sh --only <run>) before 31 Dec, so RANK1 can be scored on this storm without a rerun.
- Labels: the MassDOT events log runs every 15 min (last commit 14:35Z), archive_followup twice a day (last 11:38Z, success); the label
  window is rule 3 (issue cycle to 12 h after the last radar hour over 2 mm anywhere in District 3), unchanged.

Descriptive check D1 (23 Dec 16:47Z; written before rain; the first cold-season check of the forecast gate, an advisor-notes item of
15 Dec; descriptive only, no gate change before 7 Jan):
- Forecast side: the gate's towns_over of the rule-1 issue cycle (6 h >= 25 mm or 24 h >= 40 mm, largest value over each town's grid
  points, 48 h HRRR window from the issue time).
- Observed side: MRMS hourly QPE (the archived radar of rule 3), same town rule and thresholds, over the same 48 h window from the issue time.
- Per District 3 town: hit (both over), miss (MRMS over, gate not), false alarm (gate over, MRMS not), quiet. Counts and a town map.
- Pass: the gate fires for the District (any town over) and no town with an MRMS 24 h maximum of 60 mm or more is a miss.

Operations note 32 (23 Dec 19:48Z; before any rain; storm-window capture, operations only, no rule change):
- Only one scored source is perishable: the MassDOT roadway-events log (polled about every 20 min; each poll commits
  docs/proto/obs/massdot_events/last_poll.txt, so its git history is the poll record; 23 Dec 13:53-19:35Z: 18 polls, largest gap 23 min).
  Check after the storm: every gap over 1 h between 24 Dec 06Z and 26 Dec 06Z is listed in the scoring notes with its times. A gap does not
  change a rule; reports created during a gap are still read when the feed returns, because the log keeps events by id.
- MRMS hourly QPE (AWS noaa-mrms-pds, kept long-term; NCEP fallback MRMS_FALLBACK1), the USGS gauge series and NWS LSR / NCEI Storm Events
  are fetched after the storm by archive_followup, so they are not lost to a gap in a live poller. Each hour of MRMS 1 h QPE from 24 Dec
  06Z to 26 Dec 06Z is checked present before check D1 and rule 3 are read; a missing hour is listed and counted as missing, never as zero.
- archive_daily's health file counts forecast archives (ECMWF, NWM) per cycle, not observations; it is not changed now (freeze; the
  checks above cover the storm window).

Descriptive check D2 (23 Dec 20:47Z; written before rain; descriptive only, no rule change; tests the "about 3 times as many roads"
note of forecast/DISTRICT.md on a live storm):
- Two lists from the rule-1 issue cycle, scored with rules 6-8 unchanged (30 m, located reports of rule 7, both label reads):
  (e) the public box forecast: its likely and possible segments (k-of-8), and separately its likely ones;
  (f) the whole-District shadow run: its likely and possible segments, and separately its likely ones.
- For each: segments flagged, % of District road segments flagged, located reports caught, and the red-line rate (flagged segments with
  no report within 30 m, as a share of flagged). The 3 % lists of rule 4 (c) and (d) stay the scored ones; D2 shows how the two live
  products compare at their own size. For reference, the 23 Dec 12Z cycle (not the issue cycle): shadow 81 likely, 120 possible.

Descriptive check D3 (23 Dec 22:50Z; written before rain; descriptive only, no rule, list or threshold changes):
- The 8 members are the issue cycle, the 6/12/18 h older 48 h cycles and the 1-4 h older hourly cycles (proto/forecast_kofn.py
  member_inits); the hourly cycles run only 18 h (sim/colab/hrrr_rain.horizon). On a storm that peaks a day or more after the issue time,
  the hourly members hold little of its rain, so "2 of 8" is in effect 2 of fewer members. Every segment still carries n = 8.
- For each cycle 23 Dec 12Z to 25 Dec 00Z: n_cover = members whose window holds at least 80 % of the issue cycle's own District-mean
  rain over its 48 h, with the largest k and the likely / possible counts beside it (shadow run and public boxes).
- Written now from the 23 Dec 18Z cycle's District-mean hourly rain (107.1 mm in 48 h), verified in code: share in each member's window
  at 23 Dec 18Z issue 100/97/77/40 % for the 48 h members, 0-1 % for the hourly ones (n_cover 2); at 24 Dec 00Z 100/100/97/77 % and 2-13 %
  (n_cover 3); at 24 Dec 06Z 100/100/100/97 % and 26-36 % (n_cover 4); at 24 Dec 12Z 100/100/100/100 % and 48-70 % (n_cover 4).
  Each cycle's own rain will move these a little.
- Note, descriptive only: of the 185 likely segments of the 23 Dec 18Z shadow run, 41 (22 %) are in the frozen static top 3 % list
  (STATIC_TOP3.csv, 1,353 segments). Not evidence of skill, and RANK1 is not tuned on this storm (Op note 30).

Operations note 33 (24 Dec 00:53Z; FREEZE24; before any rain; operations only, no rule change):
- Onset may come earlier than Op note 27 expected: the 23 Dec 18Z HRRR District hourly maximum reaches 1.6 mm by 24 Dec 11Z and 3.4 mm
  by 14Z, and radar pixels are finer than HRRR's 3 km, so radar can pass 2 mm in an hour from about 10-11Z (inference). If it does, the
  rule-1 issue cycle is 24 Dec 06Z (not 12Z), and the rule-4 ranking run is 06Z if its issue map is done before onset, else the newest
  finished District run (00Z or 23 Dec 18Z). Rules 1 and 4 decide; nobody picks.
- So the freeze is built for every candidate run, as each one finishes, not once:
  - Turing: site_readout SCRIPT=top3pct_dec2026 (the Dec 14-15 code, unchanged since 18 Dec 09:56Z, 86a3c0607) for the District runs of
    23 Dec 18Z (now), 24 Dec 00Z, 06Z and 12Z, each chained to that run's issue-member post job, so the readout runs as soon as m0's map
    exists and Turing publishes docs/proto/turing/top3pct_<cycle>/top3pct.json.
  - GitHub: freeze24.yml (proto/critical24.py) runs on that push (and every 20 min until 24 Dec 15Z as a backup) and writes
    docs/proto/archive/20261224_arc20261224/forecast/freeze/<cycle>/top3pct.csv, CRITICAL.csv (lists a-d of rule 5) and FREEZE.json.
    A freeze folder is never rewritten. The git commit time of each folder is its freeze time.
- After onset, rule 4's ranking run is copied (not re-ranked) to forecast/top3pct.csv and forecast/CRITICAL.csv, with the folder it came from.
- Checks, written now: (i) each folder's commit time is before the first radar hour over 2 mm anywhere in District 3 (from archived MRMS
  RadarOnly 1 h, not the live page), or it is marked late and not used as the ranking run's freeze; (ii) segments_total 45,099, budget
  1,353, listed share stated; (iii) list (d) is STATIC_TOP3.csv (1,353 rows); (iv) the ranking code is unchanged since the Dec 14-15 test
  (top3pct_dec2026.py last changed 18 Dec 09:56Z, before that test's list was made at 10:18Z).

Operations note 34 (24 Dec 01:49Z; before any rain; record-keeping only, no rule, list or threshold change):
- Full shadow k-of-n: the shadow status file keeps only 200 segments (proto/forecast.py), and roads.json is overwritten each cycle. So each
  freeze folder gets shadow_kofn.csv (segment, road, town, k, n, class) and shadow_kofn.json (source, shortfall), written once, from the
  site's roads.json when the shadow status is that cycle with its map done. 23 Dec 18Z: 695 rows (185 likely, 510 possible) against the
  status file's 185 / 512, so 2 possible segments are missing (they are not in m0's map). A full copy of Turing's kofn.json is also
  pulled as docs/proto/turing/kofn_<cycle>/kofn.json (site_readout SCRIPT=kofn_dump, chained to each run's last post job). Check D2 list (f)
  reads the Turing copy where it exists, else shadow_kofn.csv, never the status file.
- Rule 5 list (a): a freeze folder's CRITICAL.csv holds list (a) as it stood when the folder was built. Each time a newer public cycle is
  archived, freeze/list_a_upto_<cycle>.csv is written once from every archived public cycle so far. The rule-5(a) list is the newest
  list_a_upto_* file committed before the first radar hour over 2 mm; the existing CRITICAL.csv files are not touched. Checks: that
  file's commit time is before onset; every archived kofn.csv cycle is in it; its rows equal those cycles' likely plus possible rows.
- Descriptive line for list (c), not scored: hits with and without the Worcester Mill Brook known-artifact circle (Op note 22's circle;
  by segment midpoint). The scored list stays as frozen.

Descriptive check D4 (24 Dec 02:50Z; written before rain; descriptive only, no rule, list or threshold change):
- From the frozen 23 Dec 18Z files: 693 of the 695 shadow-flagged segments, all 185 shadow likely, and 188 of the 191 public-flagged
  segments are in list (c), so D2's lists (e) and (f) are nearly subsets of (c). Lists (c) and (d) share 198 of 1,353.
- So compare at equal size. For the rule-4 ranking run, with N = its shadow-flagged count and again N = its shadow likely count: located
  reports caught within 30 m by (1) the shadow list, (2) the first N of list (c) by rank, (3) the first N of STATIC_TOP3.csv by rank, each
  with the red-line rate and % of District road segments flagged. Rules 6-8 unchanged; under 5 located reports, counts only.
- Check: each list has exactly N segments, all taken from the frozen files (shadow_kofn.csv or the Turing kofn copy, top3pct.csv,
  STATIC_TOP3.csv).
- Also recorded (descriptive, for ENS_COVER1 after the score): only 3 segments are flagged in both the public 23 Dec 06Z map (73) and the
  public 23 Dec 18Z map (191); the rain moved south and strengthened between them, and member coverage (D3) changed too; not separated.

Operations note 35 (24 Dec 03:52Z; before any rain; no rule or list change, no frozen file rewritten):
- Deck-only segments: 761 of the 45,099 District segments (1.7 %) have no kept road points (bridge decks and similar; prototype.py reads
  their P(close) from their approaches). Their depth series carries no rise, so they never enter the rule-4 list: 0 of the 761 are in
  freeze/2026122318/top3pct.csv (about 23 by chance) and 0 in its shadow k-of-n, though 10 have m0 P >= 0.5 on the 23 Dec 18Z map
  (e.g. Quinsigamond Avenue, Worcester, P 1.0). So the map can show a road red that the likely/possible count leaves out. Cause not
  yet traced in code (backlog DECK1). Verified counts from the frozen files and features_sep2023.csv.
- CRITICAL.csv list (d) has 4 rows without coordinates (deck-only: 47242 Hartford Avenue East, Bellingham; 46662 Quinsigamond Avenue,
  Worcester; 51591 Fitchburg Road, Ayer; 51654 Laurel Street, Fitchburg). Rule 6 matches reports to the ranking run's own road
  geometry within 30 m, so lists (a)-(d) are matched by segment id to that line geometry (docs/site/data/forecast_d3/network.json of the
  ranking run), never by the lon/lat columns of CRITICAL.csv, which are labels only. The 14-15 Dec scorer's point-distance sort is not
  used for this; when it is copied for this storm, non-finite distances are dropped before any sort.
- Descriptive check D5 (not scored): for the ranking run, list its deck-only segments with m0 P >= 0.5 and count located reports within
  30 m of them that lists (c) and (d) miss.
- Checks after the storm: every segment of lists (a), (c), (d) resolves to a geometry or is named as missing; a synthetic report on
  Quinsigamond Avenue is credited to list (d); the 14-15 Dec result is unchanged when the fixed scorer is rerun on it.
- freeze24.yml backup schedule now runs all of 24 Dec and the morning of 25 Dec (was until 24 Dec 15Z), so a late readout or list (a)
  snapshot is still built.

Operations note 36 (24 Dec 04:48Z; before any rain; record-keeping only, no rule or list change, no frozen file rewritten):
- freeze/2026122400/shadow_kofn.csv (committed 04:28Z) was written from a partial ensemble: n = 3 on every row (the shadow status at
  04:26Z had 3 of 8 members). Cause: critical24.py accepted the status as soon as the map was done, without a member count. Fixed
  (KOFN_PARTIAL1): a full-ensemble source only (status finished_members = n_members, or the Turing copy's finished = n_members); a
  folder whose shadow_kofn.csv has n < 8 keeps that file and gets shadow_kofn_full.csv beside it when the full ensemble is in. The
  23 Dec 18Z file is full (n = 8; 185 likely, 510 possible) and stays the same.
- Checks D2 (f), D3 and D4 read only an 8-member file (the Turing copy kofn_<cycle>/kofn.json where it is full, else shadow_kofn_full.csv,
  else an n = 8 shadow_kofn.csv). If a cycle never reaches 8 members, the n used is stated. Each full file's commit time is recorded
  against onset; if later than onset it is labelled late (its members' rain inputs still predate onset).
- Checks of the fix, run now: selftest with 3 of 8 members writes nothing; rerunning extras changed no existing freeze file and wrote
  nothing new while 00Z has 3 of 8 members.
- Descriptive line beside D4: the frozen top 3 % list moved between the 23 Dec 18Z and 24 Dec 00Z runs (shared: 1,035 of 1,353; top 50
  share 36; top 100 share 56; cut-off 20 cm then 13 cm), per the autopilot's read, to be recomputed from the freeze folders when scoring.

Operations note 37 (24 Dec 05:49Z; before any rain; record-keeping only, no rule or list change, no frozen file rewritten):
- freeze/2026122400/shadow_kofn_full.csv (05:17Z) is byte-identical to the partial shadow_kofn.csv (681 rows, n = 3): the status said
  8 of 8 at 05:16Z while the site's roads.json was still the 3-member map (the 00Z final commit updated only the status; see MAP_RACE1
  in the backlog). It is mislabelled and is not used.
- Each freeze folder now gets shadow_kofn_turing.csv/.json, written once from the full Turing copy (docs/proto/turing/kofn_<cycle>/kofn.json,
  finished = n_members). 23 Dec 18Z: 697 rows (185 likely, 512 possible). 24 Dec 00Z: 698 rows (299 likely, 399 possible). The roads.json
  path is used only when its largest kn equals n_members (checked: the live 00Z roads.json, kn 3, is refused).
- Read order for D2 (f), D3, D4 (replaces Op note 36's): shadow_kofn_turing.csv; else an n = 8 shadow_kofn.csv or shadow_kofn_full.csv
  whose kn reached 8; else state the n used.
- Two rows of the 00Z Turing copy have k = 1, n = 0 (12583 Nashua Acton & Boston Railroad Trail, Westford; 29143 Gregory Road,
  Framingham), flagged only by the 23 Dec 18Z member near the east edge of the box. Kept as they are; traced later with DECK1.
- Rerunning extras added only the four shadow_kofn_turing files; no existing freeze file changed.
- MAP_RACE1 (site map, not scored): not changed during the storm. The 06Z shadow map is checked by hand: each shadow commit's roads.json
  kn maximum and meta kofn.finished against the status finished_members.

Descriptive check D6 and tie note (24 Dec 06:49Z; before any rain; descriptive only, no rule or list change, no Turing job):
- List (c) ranks by the rise since rain onset (rule 4); the headline 3 % measure ranks by p_close, then peak depth (score_v2.rank_key).
  For the ranking run: overlap of list (c) with a score_v2-style top 1,353 from the same m0 output, and located-report hits for both.
  Check: exactly 1,353 in each. The autopilot's read of the live 00Z m0 map (rounded p, depth to 1 cm, ties by segment id) gives 1,325 of
  1,353 shared (top 100: 99); this is reproduced from full-precision output when scoring (expected 1,325 +- 10).
- Ties at the cut: rule-4 scores are whole cm and ties at the cut are broken by the lowest segment id (45 segments at 20 cm on 23 Dec 18Z,
  56 at 13 cm on 24 Dec 00Z). A report hit on a segment scoring exactly the cut value is named as a tie in the result. The frozen list stands.

Operations note 38 (24 Dec 08:53Z; written before any flood report of this storm is read; applies rules 1, 4, 5 and item 20, no rule change):
- Onset (rule 1, first reading): MRMS RadarOnly_QPE_01H over the District 3 towns, read by the thread from AWS: hours ending 05Z, 06Z,
  07Z: District max 0.3 mm; hour ending 08Z: 3.4 mm (Ashland; Hopkinton 1.3, Framingham 1.2), District mean 0.07 mm. So radar first shows
  more than 2 mm in the hour ending 24 Dec 08Z, earlier than Op note 27 expected. The autopilot read the 2-min files: first over 2 mm at
  07:24Z, one Ashland pixel; MultiSensor Pass1 gives 1.7 mm there; more showers over 2 mm followed by 08:44Z (Westminster, Holden,
  Spencer). The pixel is not dropped after the fact; the later showers give the same issue cycle.
- Issue cycle: the last HRRR cycle before onset = 24 Dec 06Z (HRRR 06Z and 07Z both had 0.1 mm or less in the hours ending 08Z and 09Z,
  so the forecast missed these first showers; a line for the score).
- Ranking run (rule 4): the 06Z District run was not finished before onset (requested after 08Z), so it is the newest District run finished
  before onset: 24 Dec 00Z (m0). Its freeze folder freeze/2026122400 was committed 04:28Z, before onset on either reading (1,353 listed,
  3.0 %; checks ii-iii pass). Copied unchanged to forecast/top3pct.csv. The 06Z and 12Z freeze folders are still built and marked late.
- Rule 5 list (a): per Op note 34 the newest list_a_upto_* committed before onset. Primary, under the clock-hour reading named by rule 1
  (the 14-15 Dec precedent): freeze/list_a_upto_2026122400.csv (committed 07:48:50Z, 444 rows). Sensitivity, under the 2-min reading
  (07:24Z): freeze/list_a_upto_2026122318.csv (02:15Z, 267 rows); both are reported. forecast/CRITICAL.csv = that list (a) plus lists
  (b)-(d) of freeze/2026122400/CRITICAL.csv (a 444, b 38, c 1,353, d 1,353); sources in forecast/FREEZE_USED.json.
- Second reading (District mean 1 mm/h or more): not reached at 08:50Z; reported beside the first when it comes (HRRR 06Z and 07Z put it
  in the hour ending 15Z, which would make the issue cycle 12Z under that reading).
- Item 20 (upper-case arm), read at the 06Z issue cycle: ECMWF 24 Dec 00Z, 50 members (Google mirror), q75 = 121.0 mm (Bellingham, window
  24 Dec 12Z-25 Dec 12Z; member median 101.4 mm; all 50 at 50 mm or more). Denominator: the 06Z gate's District max24h_mm = 134.8 mm
  (proto/forecast.py gate run by the thread on the same code). s = 1.0 (raw 0.898): not run. Files: upper_issue/.
- Rule 3 window, D1 and D3 start from the 24 Dec 06Z issue time. D2 lists (e) and (f) are the public 06Z box forecast and the 06Z
  8-member shadow run.

Operations note 39 (24 Dec 09:50Z; written before the main rain and before any flood report of this storm is read; descriptive only, no rule, list or threshold change):
- D7, timing. Source: the public 24 Dec 00Z box forecast as live at 09:50Z (forecast_status issued 2026-12-24T00Z), frozen to
  archive/20261224_arc20261224/forecast/arrival_2026122400.csv: 112 flagged segments (k 1 or more) that close in the run shown for their box,
  with the first time that run puts 30 cm on the road (iv start). Earliest 24 Dec 22Z (Charlton Street, Southbridge), 10 % by 25 Dec 02Z, half
  by 04Z, 75 % by 06Z, last 12Z. These times come from the one run shown per box, not all 8 members; flagged segments with no closure in the
  shown run have no time and are left out of D7.
- For each located report matched to one of these segments (same match rule and distance as rules 6-8), give report time minus predicted
  arrival; report the median and the share within 3 h either way. A report time is an upper bound on when flooding began, so a report well
  before the predicted arrival is the informative case and a late report is weak evidence. With fewer than 5 matched reports, list them and give
  no summary number.
- Rule 9 note: half the predicted closures fall by about 11 PM local on Christmas Eve, so thin overnight holiday reporting is expected; a
  flagged road with no report is not read as a false alarm on that ground alone (as rule 9 already says).
- Onset readings, for the record: MRMS MultiSensor Pass1 reads about half of RadarOnly in these first showers (hour ending 08Z 1.7 mm vs 3.4;
  ending 09Z 2.0 vs 4.1, autopilot read). Rule 1 names RadarOnly, so Op note 38 stands; the result will say that on MultiSensor the 2 mm line
  was not passed by 09Z.

Operations note 40 (24 Dec 10:51Z; before any flood report is read; descriptive, no rule change): the D7 arrival times come from the 00Z run,
which has less rain before 25 Dec 00Z than the later cycles (District mean over the hours ending 24 Dec 10Z to 25 Dec 00Z, autopilot HRRR read
at the CRITICAL points: 00Z 37.5 mm, 06Z 53.3, 07Z 49.6, 08Z 51.5, 09Z 56.8). So the D7 times may run late, and reports before the predicted
arrival are read with that in mind. The same read puts the second onset reading (District mean 1 mm/h or more) in the hour ending 15Z on the
06Z, 07Z and 09Z cycles and 16Z on 08Z; the radar reading will be logged when it comes.

Operations note 41 (24 Dec 11:51Z; written after onset, before any flood report of this storm is read and before the main rain; descriptive
only, no rule, list or threshold change; Op note 38 stands):
- D8, rain-update split. The frozen top-3 % lists (1,353 each) share: 18Z with 06Z 1,240; 00Z with 06Z 1,075; 00Z with 18Z 1,035 (thread
  count from freeze/*/top3pct.csv). The ranking run 00Z is the odd one out, and it was the drier cycle (Op note 40). For the score, split the
  segments into 00Z only (278, in freeze/2026122400 but not 2026122406), 06Z only (278) and shared (1,075); give located hits, hits per 1,000
  segments and chance for each, matched by segment geometry (Op note 35). Also give list (c) recomputed on freeze/2026122406 (marked late,
  built after onset) as a sensitivity line, with red-line rate and % roads beside it. Read: 06Z only clearly above 00Z only suggests the later
  rain helped the ranking; similar counts suggest the rain choice hardly matters. Counts will be small, so no verdict from one storm; under 5
  located reports in a group, counts only.
- Timing for ISSUE_LATENCY1, from the autopilot read: 06Z shadow requested 07:50Z, its first map committed 09:52Z (2 h 2 min).

Operations note 42 (24 Dec 12:49Z; before any flood report is read; descriptive, no rule change):
- The public 24 Dec 06Z box forecast published (guard stamp run 51539257127): 90 likely, 36 possible, against 114 / 63 on 00Z. Its four
  boxes all lie in the southern strip (y 856000-876000); towns with likely roads: Douglas, Uxbridge, Sutton, Southbridge, Bellingham, Mendon,
  Dudley, Webster and others. Worcester, Spencer, Charlton's north and Leicester, which held likely roads on 00Z (Worcester 11, Spencer 10,
  Leicester 7), are outside every 06Z box (thread check from archive kofn.csv). The fall in the public count is mostly coverage, not risk.
- For D2 list (e) (the public 06Z box forecast), count located reports outside the 06Z boxes separately from misses inside them, so a road the
  06Z forecast never computed is not read as a 06Z miss.
- list_a_upto_2026122406.csv was written after onset and is not the rule-5 list (Op note 38); kept as a late product.

Operations note 43 (24 Dec 13:54Z; before any flood report is read; descriptive, no rule or list change):
- Steady rain began about 13Z (autopilot radar read: 1 h max 3.4 mm, mean 1.3 at 13:38Z). The second onset reading is logged from the town
  mask when the thread reads it.
- HRRR 12Z (autopilot read with proto/forecast.py gate): District mean 103.8 mm, 6 h max 85.3, 24 h max 155.6, 1 h max 28.0; core 24 Dec 21Z
  to 25 Dec 04Z over Webster, Douglas, Oxford, Dudley, Sutton. Its live-rule boxes take Worcester, Auburn, Shrewsbury and Leicester back in
  and leave most of Uxbridge, Bellingham and Milford out, so the 12Z public count will again move partly from coverage. The 12Z HRRR 48 h
  cycle was on AWS at 13:51Z; the 12:50Z scheduled run found it not yet posted, so the thread dispatched the 12Z public run at 13:53Z
  (run 51598903663, boxes only; the 12Z District run was already queued). Its boxes and publish time are logged when it lands.
- D2 addition, equal area: compare the shadow and public likely counts inside the public boxes only, as well as District-wide. Autopilot read
  (to reproduce): inside the public boxes the shadow has 55 vs 37 likely (18Z), 148 vs 114 (00Z), 145 vs 90 (06Z), and holds 36 of 37, 109 of
  114 and 88 of 90 of the public likely roads. So the District-wide gap (611 vs 90 on 06Z) is mostly area, not over-warning; the "about 3
  times" in forecast/DISTRICT.md is a different comparison (spread HRRR rain vs radar).

Operations note 44 (24 Dec 14:51Z; before any flood report is read and before the main rain; descriptive only, no pass line, no rule or list
change; neither check enters the 7 Jan decision):
- D9, rain volume. On one mask (the District 3 town polygons), from the 24 Dec 06Z issue time to the rule-3 storm end, give mean, max, area
  with 50 mm or more and area with 100 mm or more for: raw HRRR, the LF_HRRR_NBHD=20,90 field the District run used, and MRMS hourly QPE,
  for the 00Z (ranking) and 06Z (issue) cycles. Use only hours all three have; list missing hours, never fill them with zero. Reason (autopilot
  read, to reproduce on that one mask): forecast_d3 meta rain_hourly_mean_mm sums to 147.7 mm on 06Z, raw HRRR District mean 115.1 mm.
- D10, rain error against model error. Whatever the result (PREREG check 5 replays radar rain only on a miss), run one whole-District 20 m
  solve on MRMS hourly QPE, same settings and scorer, 1 member, on Turing after the rule-3 storm end and behind the frozen storm outputs. Rank
  its top 3 % and compare with frozen list (c): located hits, overlap of the two lists, % roads flagged; under 5 located reports, counts
  only. Reading fixed now: clearly more hits on radar rain points to rain placement; similar hits point to ranking or where water goes (RANK1).
- Public 12Z: dispatched 13:53Z (run 51598903663); its boxes are [159,856,179,876], [175,875,195,895], [144,856,164,876], [158,871,178,891]
  km, as the autopilot predicted from the live rule; at 14:50Z 14 of 40 flood jobs running. Publish time logged when it lands.

Operations note 45 (24 Dec 15:54Z; before any flood report is read; descriptive only, no rule or list change):
- HRRR cycles over the same valid hours (ending 24 Dec 15Z to 25 Dec 06Z), District 3 town mask, 476 points, thread read
  (upper_issue/hrrr_cycles_12_14z.json): 12Z mean 79.9 mm, max 132.5, 6 h max 85.3 ending 25 Dec 03Z near Webster; 13Z mean 51.4, max 78.7,
  6 h max 41.9 near Franklin; 14Z mean 59.1, max 88.5, 6 h max 47.3 near Southbridge (14Z lacked forecast hour 12, ending 02Z, so it is
  low). 15Z was not posted yet. So the 12Z cycle, which the public 12Z map is being built from, is about a third wetter than 13Z one hour
  later. Nothing in the live forecast is changed by hand.
- D9 extended with the 12Z and 13Z cycles, so MRMS shows after the storm which was nearer.
- D8 extended with one fixed split: segments in all four frozen top-3 % lists (18Z, 00Z, 06Z, 12Z; autopilot count 889) vs in the frozen 00Z
  list but not in all four (464). Located hits, hits per 1,000 segments, red-line rate and % roads for each; under 5 located reports in a
  group, counts only. Reading fixed now: the core clearly higher supports an across-cycle agreement input for RANK1; similar or lower drops
  it. Not adoptable from this storm; REPEAT1 runs first, since the core may be the always-listed group.
- D7 note: in the 12Z m0 District map closures rise from 4 at 25 Dec 00Z to about 490 at 03:20Z (autopilot read), 7 to 10:20 PM local, from
  the wet cycle.
- When public 12Z publishes, log likely and possible and the share of its likely roads also flagged by the public 06Z run inside the area
  both cycles' boxes cover (BOX_PLACE1: coverage change vs rain change).

Operations note 46 (24 Dec 16:53Z; before any flood report or gauge comparison is read; descriptive only, no rule, list or threshold change):
- HRRR cycles on the District 3 town mask (476 points), thread read (upper_issue/hrrr_cycles_06_15z.json), no missing hours:
  common window, hours ending 24 Dec 17Z to 25 Dec 07Z (the 13Z cycle's end): 06Z 83.7 mm mean (6 h max 55.4, Douglas); 12Z 81.0 (85.3,
  Webster; wettest hour ending 25 Dec 01Z); 13Z 52.9 (41.9); 14Z 67.2 (50.3); 15Z 51.7 (44.6, Franklin). To each cycle's end, up to 25 Dec
  12Z: 06Z 97.6, 12Z 94.5, 14Z 70.0 (to 08Z), 15Z 64.5 (to 09Z; its wettest hour ends 25 Dec 08Z). 16Z was not posted at the read. So three
  later cycles are drier than 12Z, and the 15Z cycle moves part of the rain after midnight local. D9 extended with 14Z and 15Z.
- Timing given before rests on the 12Z cycle (heaviest late evening local); the newer cycles spread it later, so it is uncertain.
- Regulated gauges, for any gauge comparison in this test (decided before reading the storm's gauges): besides the names already tagged by
  proto/prospective_dec2026_score.py (Westville, East Brimfield, West Hill, East Pepperell), these count as regulated: 01125000 French River
  at Webster and 01125100 French River at North Grosvenordale (below the USACE Hodges Village and Buffumville flood-control dams, NID in
  docs/network/dams_ma.json), 01124000 Quinebaug River at Quinebaug (below East Brimfield and Westville), 01175500 Swift River at West Ware
  (below Quabbin) and 01173000 Ware River at Intake Works (the Ware diversion). Possibly regulated, reported apart: 01165000 East Branch
  Tully near Athol (Tully Lake) and 01095503 Nashua River below Wachusett. The French River at Webster rose 79 to 158 cfs between the 14Z and
  15Z values with only a few mm of rain down (autopilot read): read as dam operation, not storm response, and not scored as model error.

Operations note 47 (24 Dec 17:51Z; before any flood report is read and before the D10 solve; descriptive, no rule change):
- One radar cell near 42.045, -71.395 (Franklin) reads far above its neighbours from about 16:30Z: RadarOnly 1 h 25.5 mm at 17:29Z and 29.1 at
  17:42Z with neighbours 8-13 mm and box mean 6.2 (autopilot read); the repo's live rain file at 17:25Z gives max_1h 25.3 mm against max_3h
  22.3 mm, which cannot both be rain at one cell (thread check). It put the live sentinel to ACTIVE at 17:29Z; the sentinel starts no model run.
  The live sentinel is not changed during the storm (RADAR_SPIKE1 in the backlog, after the storm).
- Treatment fixed now for D9 and D10: before the D10 solve, check that cell in MRMS hourly QPE (RadarOnly and MultiSensor Pass1) for the
  hours ending 16-19Z. If it stays above 2.5 times its 5x5 median with no neighbour at half its value, the D10 solve uses the MultiSensor
  hourly field where it exists for those hours, and the cell is logged; D9 reports the 99th percentile beside every maximum. The rule-1 onset
  reading (Op note 38) is unaffected (the cell starts after 16Z).
- HRRR 16Z (autopilot box read, common hours ending 18Z-06Z): 44 mm against 72 for 12Z, so it agrees with the drier 13Z-15Z cycles; 16Z
  keeps rain going after 06Z, so the rule-3 storm end may come later than the evening peak suggests.

Operations note 48 (24 Dec 18:50Z; before any flood report is read; descriptive, no rule change):
- D9 addition: per HRRR cycle, give forecast minus MRMS (District town mask) separately for its first 6 h and for the rest of the storm
  window. Autopilot read to 18Z: HRRR 06Z 16.8 mm vs MultiSensor 17.4 (hours ending 08-18Z); the newer cycles ran low from their first hour
  (12Z 8.9 vs 17.1, 14Z 8.3 vs 15.3, 15Z 8.0 vs 13.7, 16Z 8.1 vs 11.2). So the drier later cycles are also the ones short on the rain already
  fallen; the cycles disagree and early error does not settle the later error. This replaces the "12Z is probably too high" reading in the
  17:52Z thread report.
- Op note 47 check, hour ending 18Z at the Franklin cell (autopilot read): RadarOnly 31.2 mm vs 5x5 median 10.4, best neighbour 15.0 (flagged);
  MultiSensor 18.0 vs 11.1, best neighbour 13.9 (not flagged). D10 uses the MultiSensor hour there, as Op note 47 says.
- The live sentinel stayed ACTIVE after the Franklin burst because proto/sentinel.py src_radar takes the maximum of the whole MRMS box, not
  District 3 (thread check of the code); at 18:45Z the high cell is near 41.985, -71.355, outside the District. Not changed during the storm.

Operations note 49 (24 Dec 19:49Z; before any flood report is read; descriptive, no rule or list change):
- Public 24 Dec 12Z published 19:34Z (guard stamp run 51598903663): 251 likely, 65 possible (06Z: 90 / 36); Worcester back in its boxes.
  list_a_upto_2026122412.csv written after onset (late, not the rule-5 list). BOX_PLACE1 split (autopilot read, to reproduce): of the 251
  likely, 70 lie inside the 06Z boxes and 56 of those were likely at 06Z; 181 lie outside the 06Z boxes. So most of 90 to 251 is coverage.
- HRRR box mean over the same remaining hours (ending 24 Dec 20Z to 25 Dec 12Z; autopilot read, 650 points): 23 Dec 18Z 80.7 mm, 24 Dec 00Z
  75.2, 06Z 76.8, 12Z 77.3, 18Z 44.7 (17Z 68.1 to 11Z). The 18Z cycle has two rounds (hours ending 20-24Z and 25 Dec 04-07Z). D9 extended
  with 17Z and 18Z. Op note 48 still holds: later cycles ran low on the rain already fallen, so this does not show 12Z wrong.
- Public 18Z: started 19:46Z by the keeper (run 51655535044), boxes moved east (x 156-206 km). Its 8 members keep the 12Z, 06Z and 00Z cycles,
  so its k-of-n count can stay high even if the 18Z cycle is right; the 18Z member's own closed count is reported beside k-of-n for the 12Z
  and 18Z maps.

Operations note 50 (24 Dec 20:50Z; before any flood report is read; descriptive, no rule or list change):
- Soil memory limit: the public and District runs start LF_SPINUP_H = 12 h before their cycle (proto/turing/forecast_d3.slurm, forecast.yml),
  and the curve-number loss uses rain summed from the run start (sim/colab/w9_lisflood.py cn_dcia_excess, P = cumsum(RAIN); thread check).
  So cycles from 25 Dec 06Z on start after rain that already fell (the 06Z run starts 24 Dec 18Z) and treat the ground as drier than it is.
  A fall in their counts may be partly lost memory, not lower risk. The frozen 00Z ranking run and 06Z issue run are barely affected (under
  1 mm fell before their run start). SPINUP_LONG1 in the backlog.
- D9 autopilot read (box, not the town mask): MultiSensor 21.6 mm vs HRRR 12Z 19.3 over hours ending 13-20Z; observed ran ahead to 18Z and
  behind after. Rain still to come (hours ending 21Z to 25 Dec 13Z): 12Z 76.3, 18Z 43.7, 19Z 56.5 mm; wettest hour 12Z ending 01Z, 19Z ending
  07Z. Peak timing is uncertain.
- Public 18Z run 51655535044: 7 of 45 jobs done at 20:50Z.

Operations note 51 (24 Dec 21:51Z; before any flood report is read; descriptive, no rule or list change):
- D9 extended with HRRR 19Z and 20Z. Autopilot read on the town mask: MultiSensor Pass1, hours ending 08-21Z, mean 24.2 mm, p99 35.5, max
  45.9 (wettest Webster, Dudley, Blackstone, Southbridge about 33-35; Worcester 24.5). Still to come (hours ending 22Z to 25 Dec 13Z), mean /
  max: 12Z 76.2 / 124.4, 18Z 41.1 / 58.5, 19Z 54.1 / 75.3, 20Z 56.9 / 81.0; wettest hour 12Z ending 01Z, 19Z and 20Z ending 07Z; the 20Z 6 h
  core sits further east (near Natick).
- 18Z District run: 1 of 8 members at 21:46Z; the 18Z member alone closes 66 segments (for the Op note 49 per-member line). Its run starts 24 Dec
  06Z, before onset, so Op note 50 does not apply to it; the lower count follows less rain (56 mm vs 104 mm mean total on 12Z, autopilot read).
- Culvert alarm State Rte 56 / Leicester St (u137299) is probably a wrong stream match: culvert_area.json gives it 46.4 km2 at 74.8 m from the
  flowline (thread check), for one 0.914 m pipe (autopilot read). Its NWM overtop probability is not read as real; a report naming it is
  logged descriptively, and no report would not prove the match wrong. CULV_FIT1 in the backlog.

Operations note 52 (24 Dec 22:50Z; before any flood report is read; descriptive, no rule or list change):
- NWS Boston Flood Warning, issued 24 Dec 22:32Z until 25 Dec 03:30Z, touching District 3 (Auburn, Bellingham, Blackstone, Boylston and more;
  autopilot read of its text: Worcester, Shrewsbury, Franklin named). The sentinel went ACTIVE at 22:41Z on this warning (thread check of
  status.json), not on a radar spike. Logged for D2 (alert timing beside the frozen lists).
- D9 extended with 21Z. Autopilot read on the town mask: MultiSensor 24 h Pass1 valid 22Z mean 26.5 mm, p99 41.6, max 52.9 (Webster 40.7,
  Franklin 37.9, Worcester 26.8). Still to come (hours ending 23Z to 25 Dec 13Z), mean / max mm: 00Z 59.6/77.2, 12Z 72.9/119.3,
  18Z 37.4/55.5, 19Z 52.7/72.9, 20Z 53.1/78.9, 21Z 60.7/90.9. 18Z is the driest of the six; a lower public or District 18Z count is not
  read as lower risk without the 19Z-21Z cycles beside it.
- Public 18Z run 51655535044: 33 of 45 jobs done at 22:50Z.
- EARLY_RISE1 (fixed now, run after the storm from the D10 radar-rain solve, no extra solve): observed vs modelled storm runoff depth for
  08Z-22Z at Blackstone River at Millbury and North Nashua River near Leominster, baseflow removed by the pre-storm flow. Autopilot read:
  Millbury 310 to 932 cfs and Leominster 319 to 680 cfs in the 3 h to 21Z with about 25-27 mm down. Reading fixed now: modelled under half
  of observed at both = early runoff missing; 0.5-2 times at both = early volume fine, stay on RANK1; mixed = no conclusion. First check that
  modelled flow can be taken at these gauges and that upstream ponds or diversions do not explain the rise. Diagnostic only; adopts nothing.

Operations note 53 (24 Dec 23:51Z; before any flood report is read and before any D10 output exists; descriptive, no rule or list change):
- D9, town mask, autopilot read: MultiSensor 24 h Pass1 valid 23Z mean 30.3 mm, p99 50.4, max 61.0 (the Franklin cell of Op note 47);
  Webster 50, Douglas 48, Franklin 44, Worcester 32. Still to come (hours ending 25 Dec 00Z-13Z), mean / max: 12Z 66.8/106.2, 18Z 33.2/51.7,
  21Z 56.8/86.8, 22Z 53.8/84.6; 22Z spreads rain to about 10Z, much of it after the Warning ends at 03:30Z.
- 18Z District run complete (status headline 612 likely, 211 possible; thread check). The 18Z member alone closes 66 (autopilot read; 51 close in
  all 8). Reported side by side, as Op note 49 says.
- River forecasts frozen now for the timing and size comparison: rivers/gauges_20261224T2351Z.json (copy of the live gauges file read 23:51Z). Autopilot read of
  its NWPS peaks: N Nashua at Fitchburg 6.5 ft (minor) 25 Dec 18Z; Nashua at E Pepperell 8.4 (minor) 27 Dec 00Z; Assabet at Maynard 5.3
  (minor) 27 Dec 00Z; Blackstone at Woonsocket 8.8 (action) 26 Dec 00Z; Squannacook 6.6 (action).
- EARLY_RISE1 paper estimate, written before the D10 solve (autopilot, by hand on town-mean rain): observed storm runoff depth 09Z-23Z
  Millbury 2.3 mm of about 32 mm rain, N Nashua near Leominster 0.8 of about 21-23; the live loss code (cn, scale 0.88, Ia 0.2, then 2 mm/h)
  leaves 0.0-0.7 mm at Worcester and 0.0 at Spencer, West Boylston, Leominster, Fitchburg at any paved share. Predicted reading: "early
  runoff missing" at both gauges. Gates Brook near West Boylston and Sevenmile River near Spencer are added as extra descriptive gauges; the
  two-gauge reading rule is unchanged. For Millbury, check treatment-plant or sewer inflow first. This does not reopen the loss settings
  (B0 gave 22.4 % on held-out storms; VOL1 arm C +0.55 pts); RANK1 stays the only fix before 7 Jan.
- Culverts: live NWM alarm counts follow the HRRR cycle (2 at 18Z, 11 at 19Z, 15 at 21Z; autopilot read), so a count is always quoted with its
  cycle. u122392 Mendon Rd / Mumford River (ratio 6.37) reads 0.01 m3/s on its reach at about 45 mm rain with a 3.2 km2 catchment at 60 m snap:
  low confidence, added to the CULV_FIT1 look-list, the 0.05 rule not tuned to catch it.

Operations note 54 (25 Dec 00:49Z; before any flood report is read; descriptive, no rule or list change):
- Public 24 Dec 18Z published 00:43Z (guard stamp run 51655535044): 163 likely, 70 possible (12Z: 251 / 65). Its boxes moved east and left
  Worcester out (thread check: 12Z archive kofn.csv has Worcester 72 likely, 18Z has none; 18Z leaders Hudson, Bellingham, Uxbridge,
  Framingham, Milford). Autopilot split: 169 of the 250 unique 12Z likely lie outside the 18Z boxes; of the 81 inside, 37 stay likely and 18
  possible, so part of the fall is drier cycles and most is coverage. Worcester has gone in, out, in, out over the 00Z-18Z cycles while the
  22:32Z Flood Warning names it. For D2 list (e) style reads of these later maps, reports outside a cycle's boxes are counted apart.
- D9, town mask, autopilot read: MultiSensor 24 h Pass1 valid 25 Dec 00Z mean 33.4 mm, p99 55.8, max 69.1 (Webster 55, Douglas 52, Blackstone
  52, Franklin 49, Worcester 35, Leominster 23). Still to come (hours ending 02Z-13Z) mean / max: 12Z 47.8/69.3, 18Z 28.0/47.6, 21Z 47.5/75.6,
  22Z 43.2/67.2, 23Z 37.2/49.2; wettest hour around 06-08Z (about 1-3 AM local).
- Second Flood Warning in status.json to 25 Dec 14:00Z listing Brookfield and Sturbridge; the autopilot reads the NWS product as Hartford CT
  and Franklin, Hampden, Hampshire MA, not Worcester County, so this may be polygon-edge overlap (ALERT_TOWNS1). For D2 alert timing the
  22:32Z warning is the District 3 warning; the 23:59Z one is reported as edge or neighbour unless its polygon shows District 3 towns.

Operations note 55 (25 Dec 01:48Z; before any flood report is read; descriptive, no rule or list change):
- D9, town mask, autopilot read: MultiSensor 24 h Pass1 valid 25 Dec 01Z mean 35.0 mm, p99 58.4, max 73.7 (Franklin; Webster 69, Worcester
  41, Leominster 26). RadarOnly 24 h reads 98.4 at Franklin, the Op note 47 cell, so D10 uses MultiSensor there as Op note 47 says. Still
  to come (hours ending 02Z-13Z) mean / max: 12Z 47.8/69.3, 18Z 28.0/47.6, 21Z 47.5/75.6, 22Z 43.2/67.2, 23Z 37.2/49.2, 00Z 29.0/40.2.
- Public 25 Dec 00Z: HRRR 00Z f48 not yet on AWS at 01:48Z; the keeper or the next slot starts it. Its run starts 24 Dec 12Z, after the
  08-12Z rain, so Op note 50 applies in small part.
- EARLY_RISE1, fixed for the later comparison: observed and modelled depth over identical hours, both from hourly MEAN flow (not maxima),
  baseflow removed by the mean flow before 24 Dec 08Z; Millbury reported with and without the treatment-plant caveat. The window is not
  closed on a peak while the unregulated gauges are still rising. Autopilot rows to about 01Z (from hourly maxima, slightly high): Millbury
  3.6 mm, Gates Brook 2.4, Sevenmile 1.4, N Nashua near Leominster 1.25, at Fitchburg 1.1, Quinapoxet 0.7, Sudbury at Ashland 0.5.

Operations note 56 (25 Dec 02:51Z; before any flood report is read; descriptive, no rule or list change):
- NWS Flood Warning for Worcester County sent 25 Dec 02:18Z until 14Z (autopilot read), extending the 22:32Z one; it is a District 3 warning.
  A Flash Flood Warning sent 02:06Z until 10Z is listed for Douglas on the site, but its product names only Bristol and Plymouth MA and RI
  counties and its polygon covers about 0.18 % of Douglas (autopilot read): edge overlap, not a District 3 flash flood warning, for D2.
- D9, town mask, autopilot read: MultiSensor hours ending 24 Dec 06Z to 25 Dec 02Z mean 37.3 mm, p99 61.6, max 78.3 (Franklin cell); Webster
  60, Douglas 58, Worcester 39. Still to come (hours ending 03Z-13Z) mean / max: 18Z 27.0/46.9, 21Z 45.0/73.5, 00Z 24.9/36.2, 01Z 27.0/44.0.
- Public 25 Dec 00Z delayed: the keeper started a run at 01:49Z before the 00Z f48 was on AWS, so it re-ran the published 18Z cycle and the
  00Z scheduled run (02:26Z) waits behind it (KEEPER_F48 fixed in the keeper for later cycles; the running keeper instance keeps its old code
  until it restarts). Its products are logged when they land.
- Rivers still rising, below minor at last reading; the EARLY_RISE1 window stays open. Autopilot rows to about 02Z (hourly maxima): Millbury
  4.4 mm, Gates Brook 3.0, Nipmuc 2.4, N Nashua near Leominster 1.5, Sevenmile 1.4.

Operations note 57 (25 Dec 03:53Z; before any flood report is read; descriptive, no rule or list change):
- D9, town mask, autopilot read (its 02Z read matches Op note 56): MultiSensor 24 h Pass1 valid 03Z mean 40.7 mm, p99 66.6, max 80.0 (Webster
  66.5, Worcester 42.4, Leominster 29.6). Still to come (hours ending 04Z-13Z) mean / max: 21Z 41.5/66.8, 00Z 23.2/34.6, 01Z 25.8/41.5,
  02Z 20.5/32.6. The newest cycles give 0.3-1.2 mm District mean for the hour ending 04Z while RadarOnly valid 03:24Z read 5.6 (autopilot);
  if MultiSensor for the hour ending 04Z confirms it, a low 00Z or later count is partly under-forecast rain (D9 first-6 h line).
- Rivers rising, below minor at about 02-03Z (autopilot): Millbury 1,570 cfs, Blackstone at Northbridge 6.69 ft (action 8.0), N Nashua at
  Fitchburg 4.84 (action 5.0). NWPS peaks have moved since the 23:51Z freeze (Fitchburg 6.0 ft, E Pepperell 7.5); the frozen file is the one
  scored.
- Public 25 Dec 00Z: still waiting at 03:52Z behind the keeper's 18Z re-run (43 of 45 jobs done); the 02:26Z scheduled run was replaced by the
  03:27Z one, which is pending. The 18Z re-run may republish the same 18Z cycle (same inputs; the publish guard allows a same-cycle run with
  as many finished box runs); not used in scoring.

Operations note 58 (25 Dec 04:52Z; before any flood report is read; descriptive, no rule or list change):
- Op note 57's under-forecast check (autopilot, lat/lon box 42.00-42.74N, 72.20-71.35W, not the town mask): MultiSensor hour ending 04Z box
  mean 4.4 mm, max 8.3; HRRR for that hour 00Z 1.1, 01Z 0.3, 02Z 0.9, 03Z 3.0. So the newest cycles under-forecast the rain then falling, and
  a low 00Z count is partly under-forecast rain.
- Rivers (autopilot): N Nashua at Fitchburg 5.04 ft at 03:30Z, past action stage (5.0; minor 6.5); Blackstone at Northbridge 6.96 (action
  8.0), French at Webster 6.93 (action 7.0, regulated), Millbury 1,680 cfs, all rising.
- The keeper's 18Z re-run republished the 24 Dec 18Z cycle at 04:13Z (163 / 70, same cycle and inputs); the public 25 Dec 00Z run (51716995545)
  started its flood jobs by 04:51Z.

Operations note 59 (25 Dec 05:49Z; before any D10 output exists and before any flood report is read; descriptive, adopts nothing):
- EARLY_RISE1 widened. Basins, each checked for regulation before use and dropped if regulated: Blackstone at Millbury (treatment-plant
  caveat), Gates Brook near West Boylston, N Nashua at Fitchburg and near Leominster, Sevenmile River near Spencer, Nipmuc River near
  Harrisville, Stillwater near Sterling, Branch River at Forestdale, Priest Brook near Winchendon, Squannacook near West Groton. Upstream
  polygons from the gauge basins (EDGE_GAUGES basin areas), basin-mean MultiSensor hourly rain, baseflow = mean flow before 24 Dec 08Z, hourly
  MEAN flow (Op note 55). Windows: (1) 24 Dec 08Z to the rule-3 storm end; (2) to the end of the recession (flow back within 10 % of the
  pre-storm mean, or 27 Dec 12Z, whichever comes first). Observed storm runoff vs the D10 solve's net rain over the same polygon. Reading
  fixed now: model below half of observed in most basins = loss step too dry; within 0.5-2 times in most while roads are still missed =
  routing or ranking, supporting RANK1; otherwise no conclusion. Autopilot rough shares to about 05Z (hourly maxima, square rain): Millbury
  12 %, Gates Brook 9 %, Fitchburg 7 %, Sevenmile 7 %, Leominster 6 %, Nipmuc 6 %, Stillwater 4 %, Branch 3 %, Priest 2 %, Squannacook 1 %.
- Feed gap: Blackstone at Northbridge (01110500) has discharge in the live feed only from 25 Dec 00Z while stage covers the full day; its
  baseflow comes from the USGS full series or the gauge is left out.
- Rivers (autopilot, about 04:30Z): N Nashua at Fitchburg 5.16 ft (action 5.0, minor 6.5); Blackstone at Northbridge 7.28 (action 8.0).
  Flood Warnings to 14Z; the Douglas Flash Flood Warning is the edge-overlap one of Op note 56. Public 25 Dec 00Z run: 13 of 45 jobs done at
  05:49Z.

Operations note 60 (25 Dec 06:54Z; before any D10 output exists and before any flood report is read; no rule or frozen-file change):
- The D9 "observed so far" reads in Op notes 51-58 used MRMS MultiSensor Pass1, while the model, the replays and the held-out scoring use
  Pass2, and in this storm Pass1 reads much lower. Thread check (lat/lon box): 24 h Pass1 valid 06Z mean 46.4 mm, max 102.2; 24 h Pass2 valid
  05Z mean 59.3, max 109.3. Autopilot: Pass2/Pass1 cell ratio median 1.34 over the 22 hours ending 24 Dec 08Z to 25 Dec 05Z; RadarOnly is as
  low as Pass1; the District run's 12 start-up hours match Pass2, not Pass1.
  (a) D9 and D10 use Pass2, hour by hour. D9's observed-vs-HRRR table is redone on the town mask with Pass2; the Pass1 rows in Op notes 51-58
  are kept and marked superseded. The statements there that a cycle over- or under-forecast the rain so far are re-read on Pass2 before
  any use (the 04Z under-forecast of Op note 58 is larger, not smaller, on Pass2 if Pass2 is higher there; to check).
  (b) Op note 47's Franklin cell is checked in Pass2 too; the D10 solve takes Pass2 there unless that cell fails the Op note 47 spike test in
  Pass2, in which case its 5x5 median is used for those hours and the cell is logged.
  (c) EARLY_RISE1 uses Pass2 basin rain; the rough shares in Op note 59 are not comparable until redone (with more rain they fall).
  (d) Rule 3 (storm window) stays on RadarOnly as written.
- 25 Dec 00Z District run: 589 likely, 221 possible from 7 of 8 members; member m1 (24 Dec 18Z) solved at 03:55Z but its post step ended
  04:00:41Z with ok false (status turing block). The 7-member file stands as recorded and is not rerun during the storm (MAP_RACE1: a late
  00Z post could overwrite the 06Z map). Agreement counts (status): k>=2 589, k>=3 257, k>=4 184, k>=7 25.
- Alerts (autopilot read of NWS pages): new river Flood Warning for the Assabet at Maynard, issued 25 Dec 06:47Z, Saturday morning to late
  Saturday night, crest about 0.4 ft over flood stage 5.0 ft; logged for D2 as a river warning.
- MassDOT events poller (D2 source): runs every 15 min and succeeds, but the feed has returned 1 item (a planned bridge lift, 2,601 bytes)
  at every poll since 23 Dec (last_poll.txt); during a storm with Flood Warnings this suggests the feed is degraded or changed. D2 does not
  read "no MassDOT event" as "no closure"; EVENTS_FEED1 in the backlog.

Operations note 61 (25 Dec 07:59Z; descriptive, no rule or list change; corrects Op note 60's MassDOT line):
- The MassDOT events log was short because of our parser, not the feed (EVENTS_FEED1): proto/events_logger.py took each child of the root
  as one event, and the feed wraps its events in one element, so every poll logged one flattened row. Fixed and live from the poll of
  25 Dec 07:56Z (commit 78d9c9bd7), which logged 2 items, 1 new. For D2 and any label built from this log (storm_archive.py builds
  labels from it), before 25 Dec 07:56Z no MassDOT event is not evidence of no closure, and old rows may carry a field from another event.
  Events the feed held and dropped before the fix cannot be recovered from our log.
- D9 on Pass2 (autopilot, lat/lon box 41.9-42.8N, 72.35-71.3W, not the town mask): hours ending 24 Dec 08Z to 25 Dec 06Z mean 62.5 mm, max
  110.4 near 42.015N 71.375W; wettest hour ended 24 Dec 18Z (6.8 mean). Still to come after 07Z (HRRR mean / max): 00Z 20.5/36.0, 03Z
  16.4/26.9, 06Z 16.2/20.8; rain ends about 16-17Z.
- EARLY_RISE1 rule added before D10: a gauge enters only if its basin polygon area and the USGS drainage area agree within 10 %. Autopilot
  check: Priest Brook polygon 125.4 vs USGS 50.2 km2 (drops out unless fixed; its edge_starved flag rests on the wrong polygon), French at
  Webster 155.9 vs 222.7 (regulated anyway), Clinton 326.7 vs 284.9, Merrimack at Nashua 1.15 times. Pass2 rough shares replace Op note 59's
  Pass1 ones (to 06Z, hourly maxima, rivers still rising): Millbury 11.1 % (treatment-plant caveat), Fitchburg 5.4 %, Leominster 5.0 %,
  Stillwater 3.6 %, Squannacook 0.9 %.
- Rivers 07:38Z (autopilot): N Nashua at Fitchburg 5.36 ft, Blackstone at Northbridge 7.82 (action 8.0), French at Webster 7.01 (regulated),
  Millbury 1,810 cfs near its 05:30Z peak.

Operations note 62 (25 Dec 08:56Z; descriptive, no rule or list change):
- EVENTS_FEED1 part 2: the live validation feed used the same one-event parser; fixed at 08:56Z with a shared parser. The loss before the fix,
  from the poll history: in the 24 Dec storm window up to 07:56Z, 69 of 77 polls dropped events (about 3 events per poll, up to 7). The new
  feed item of 25 Dec 01:28 local (RT-5, closed, weather) is at 42.473/-72.614, outside District 3: not a District label.
- D9 on Pass2 (autopilot box, not the town mask): hours ending 24 Dec 08Z to 25 Dec 07Z mean 64.3 mm, p99 100.7, max 114.3. A last band of
  3-4 mm/h around 12-13Z in HRRR 06Z and 07Z; near zero after 16Z.
- Rivers (autopilot, 07:30-08:15Z): Blackstone at Northbridge 8.05 ft, past action (8.0) and above its frozen NWPS forecast peak of 7.8;
  N Nashua at Fitchburg 5.45; Woonsocket 6.56 (+0.91 ft in 3 h); Millbury and Gates Brook past their peaks (EARLY_RISE1 windows as written;
  a second rise from the 12-13Z band is possible).

Operations note 63 (25 Dec 09:49Z; before any flood report is read; descriptive, no rule or list change):
- Public 25 Dec 00Z published (guard stamp run 51716995545): 160 likely, 61 possible. Autopilot read of its members: 153 of the 160 likely are
  not closed by the 00Z member itself; the members closing the listed segments are mostly 24 Dec 12Z and 06Z. Timed from the District m0
  maps, 158 of 160 were still open or ahead at 00Z; by about 18Z most are over. So a "next 48 h" count at the end of a storm ages quickly.
- D9 on Pass2 (autopilot box, not the town mask): hours ending 24 Dec 08Z to 25 Dec 08Z mean 66.7 mm, p99 104.0, max 117.9; last hours 2.3 and
  1.9 mm.
- Op note 50 sized: the 25 Dec 06Z run (starts 24 Dec 18Z) leaves out observed rain of about 20 mm box mean (p99 41, max 46) that fell in the
  hours ending 08-18Z, about a third of the storm so far; the 12Z run (starts 25 Dec 00Z) leaves out about 44 mm (autopilot, Pass2). By-hand
  TR-55 sizes (not the solver): CN 88 storm runoff from 18Z on 19.6 mm without the early rain vs 32.8 with it. So 25 Dec 06Z and 12Z counts,
  public or District, are not read as "risk fell". 24 Dec 18Z and 25 Dec 00Z lost under about 1 mm, so their lower counts are forecast rain.
- Rivers 08-09Z (autopilot): Blackstone at Northbridge 8.26 ft, rising, 0.46 ft above its frozen NWPS peak of 7.8; Woonsocket 6.90; N Nashua at
  Fitchburg 5.54, near Leominster 8.00 rising; Millbury and Gates Brook falling. Nowcast motion read 112 km/h (NOWCAST_SPEED case).
- Public 25 Dec 06Z running (run 51759658487, started 09:02Z); the 06Z District run had 1 of 8 members at 09:48Z.

Operations note 64 (25 Dec 10:50Z; before any flood report is read and before D10 output exists; descriptive, no rule or list change):
- District headline: 589 likely / 221 possible at 25 Dec 00Z (7 of 8 members) fell to 68 / 678 at 06Z (8 of 8). Two causes, not "risk
  fell": the 24 Dec 06Z and 12Z members, which carried about 1.8-1.9 times the observed rain to 25 Dec 09Z in their model rain (spread 20,90,
  District grid; autopilot table from meta.json, observed = Pass2 box, areas differ), drop out of the newer ensembles; and lost soil memory
  (Op note 63) from the 25 Dec 06Z cycle on. The 25 Dec 00Z member lost only about 0.6 mm of storm rain yet closes 25 roads, so its low count
  is forecast rain, not memory. The raw-vs-spread split of that excess is part of D9.
- Newest-run split (SWITCH_D3 Amendment 1), District, from the full member lists (docs/proto/turing/kofn_<cycle>/kofn.json; rows with k>=1 and
  k>=2 equal the status counts in all four): the newest member also closes 185 of 185 likely (23 Dec 18Z), 294 of 299 (24 Dec 00Z), 598 of
  611 (06Z), 639 of 697 (12Z). Full lists for 24 Dec 18Z, 25 Dec 00Z and 06Z were queued from Turing at 10:50Z (KOFN_FULL1).
- Expectation for D10, written before it runs (not a rule): if the storm total stays near 75-85 mm, the radar-rain District solve closes tens
  of roads, not hundreds (members at 75-97 mm whole-storm model rain closed 25-66 at P >= 0.5). If it closes hundreds, rain total and spreading
  are not what separates the cycles, and this reading is wrong. Peak hourly rain separates the cycles less well than total (15.6-16.7 mm for
  the low members, 16.3 for a 657-road member; autopilot read).
- D9 on Pass2 (autopilot box): hours ending 24 Dec 08Z to 25 Dec 09Z mean 69.8 mm, max 122. Rivers 09:30Z: Blackstone at Northbridge 8.49 ft,
  +0.67 in 3 h, 0.7 ft over its frozen NWPS peak (minor 9.0); Woonsocket 7.12; Uxbridge 12.42. Nowcast motion 157.8 km/h at 10:22Z
  (NOWCAST_SPEED case).

Operations note 65 (25 Dec 11:49Z, commit 755d80e1f; time corrected from a mistyped 11:52Z; before any flood report of this storm is read; adds one descriptive check, D11; no rule or list change):
- D11 "reported before" split (from the autopilot's PAST1 lead, 25 Dec 11:45Z). Each scored 24 Dec site is put in one of two groups before
  scoring: "reported before" when its matched road segment, or any segment within 100 m of it, carries a label from an OPEN event-database
  storm dated before 24 Dec 2026, or a SeeClickFix flooding report in the repo dated before 24 Dec 2026; otherwise "new place". FROZEN_FINAL
  and PROTOCOL-locked storms' labels are not used for the split. The group of every site is written to a file before hits are counted.
- For each group, at the 3 % budget with the same tie seeds as the headline: hits for the ranking run (list (a)), the District run, and a
  PAST arm (segments ordered by count of earlier open-storm labels, then model + traffic ranks). Descriptive only; the PAST arm is not a
  listed ranking of this PREREG and cannot change the D1 result.
- Reading fixed now: if the model and District hits sit almost all in "reported before", the forecast finds known spots and the report says
  so in its first line; "new place" hits are the part history cannot give.
- Storm state 11:18-11:41Z (autopilot): radar District 1 h mean 3.1 mm, max 6.5; nowcast 0-2 h mean 2.2 mm. The rule-3 storm end is not
  reached. Blackstone at Northbridge 8.65 ft at 10:30Z, 0.85 ft over its frozen NWPS peak of 7.8 (minor 9.0); the observed peak is frozen
  when it passes (NWPS_CAT1).

Operations note 66 (25 Dec 12:51Z; before any flood report of this storm is read; descriptive, no rule or list change):
- Label leak check for this storm: rule 7 takes located reports from NWS LSR, NCEI Storm Events and the MassDOT events log only, so the
  SeeClickFix rows that storm_archive.py writes to labels_arc20261224_auto.csv are not scored, whatever their source column says (a row with a
  seeclickfix.com link is crowd, rule 17 tiers, descriptive). The LSR collector keeps only FLOOD and HEAVY RAIN types (storm_archive.py),
  so wind-damage reports cannot enter. Water-main breaks or leaks in any scored report are listed and left out of the hit count.
- D11 gets a second split, also descriptive: "reported before" counted on the cleaned open key (LABELS_OPEN_AUDIT.md Amendment 1) as well
  as on the old one. Both group files are written before hits are counted.
- Storm state 12:14Z (autopilot): radar District 1 h mean 2.1 mm, max 4.5; nowcast next 2 h mean 1.0 mm. Rain is ending; the rule-3 end is
  not yet reached. Blackstone at Northbridge 8.79 ft and rising (minor 9.0). The 06Z counts (public 11 / 78, District 68 / 678) leave out
  water already on the ground (Op notes 50 and 63) and are not read as the risk ending.

Operations note 67 (25 Dec 13:50Z; before any flood report of this storm is read; descriptive, no rule or list change):
- Location check for this storm (LABEL_PLACE1): reports are scored only at points their source gives (NWS LSR latitude/longitude, NCEI
  Storm Events begin point, MassDOT events log point), never at a road's centre vertex. Any report that would need placing from a road
  name alone is listed as "road only" with its text and is not counted as a point hit; a road-level count beside it is descriptive.
- Storm state 13:14Z (autopilot): radar District max 4.8 mm in 1 h; rain ending, rule-3 end not yet reached. Blackstone at Northbridge
  8.88 ft, +0.39 in 3 h (minor 9.0); Woonsocket 7.99 (minor 9.0). Observed peaks are frozen when they turn (NWPS_CAT1).

Operations note 68 (25 Dec 14:51Z; before any flood report of this storm is read; descriptive, no rule or list change):
- The public 12Z cycle (built 13:51Z) is quiet by the gate rule, which counts only NEW forecast rain (HRRR 12Z max 5.3 mm in 48 h). It is
  not evidence that roads cleared: the 06Z run three hours earlier had 11 likely and 78 possible, and in the 06Z District run all 9 likely
  roads that carry times are still closed after 18Z. The headline fix (STORM_TAIL1, display only, branch storm-tail1) waits for this
  storm's rule-3 end; it changes no state, probability or count, and the ledger row of 12Z stays "quiet" with a storm_tail flag.
- Rivers 13-14Z (autopilot, repo feeds): Blackstone at Northbridge peaked 8.88 ft at 12:30Z (minor 9.0; frozen NWPS peak 7.8), 8.73 at
  13:30Z; Woonsocket 8.22 ft, +1.02 in 3 h (minor 9.0); Blackstone at Rt 122 Uxbridge 13.21, +0.79 in 3 h; Assabet at Maynard 3.81 with an
  NWS forecast of 5.4 ft at 27 Dec 00Z (minor 5.0). Observed Northbridge peak frozen: 8.88 ft at 25 Dec 12:30Z (NWPS_CAT1).
- Radar 14:08Z: District 1 h max 3.5 mm, mean 1.1 mm. Rule-3 end not yet logged.

Operations note 69 (25 Dec 15:53Z; before any flood report of this storm is read; missing-data note, no rule or list change):
- Gap in the sentinel record: docs/site/data/status.json was not updated from 12:58Z to 15:51Z (every Sentinel run from 13:58Z failed at
  its push step after a change of mine at 13:07Z; fixed 15:49Z, SENTINEL_PUSH2). NWS alerts issued in that gap reached the record only at
  15:51Z: two Flood Warnings issued 13:51Z and 13:53Z run to 16:00Z, replacing those that ended 14:00Z. The public 12Z headline (built
  13:51Z) therefore named the Flood Watch but not these warnings. Any alert timing in D-checks for 12:58-15:51Z is read from NWS archives,
  not from status.json.
- Storm state 14:56Z (autopilot): radar District 1 h max 3.8 mm, mean 0.99; rule 3 not ended. Rivers 14:00-14:45Z: Northbridge 8.59 ft,
  falling from its 8.88 peak; Woonsocket 8.40 (minor 9.0) and French at Webster 7.84 (minor 8.5) still rising.

Operations note 70 (25 Dec 16:52Z; before any flood report of this storm is read; descriptive, no rule or list change):
- From 15:51Z the sentinel record (status.json) leaves out the Assabet at Maynard Flood Warning by rule: a warning whose onset is in the
  future (in force 27 Dec 00Z to 06Z, sent 16:32Z as an update of one sent 06:47Z) is dropped (RIVER_AHEAD1). Alert timing for the D-checks
  is taken from the NWS archive, not from status.json.
- Storm state (autopilot 16:45Z): radar 1 h max 2.6 mm at 16:34Z; the rule-3 end is not before about 26 Dec 04:30Z. Falling: Northbridge
  8.52 ft, Millbury 5.94, N Nashua near Leominster 8.47, Webster 7.76 (peak 7.84). Rising: Blackstone at Rt 122 Uxbridge 13.84, Woonsocket
  8.54 (minor 9.0), E Pepperell 4.08. The 12Z District shadow rose from 0 likely / 4 possible to 23 / 45 as members finished (older members
  carry earlier rain, Op note 63; not checked per member).

Operations note 71 (25 Dec 17:49Z; before 25 Dec 22Z and before any flood report of this storm is read; descriptive, no rule or list change):
- A dated claim still ahead, recorded now (autopilot read of the 12Z District run, newest member, to reproduce): Route 117 in Lancaster
  (segment 50340) first reaches 30 cm at 25 Dec 22:00Z and peaks at 0.39 m at 26 Dec 02:24Z, closed in 8 of 8 members. Read with the
  location rules (Op note 67) and the reading rule; descriptive only.
- 12Z District run per member (autopilot): 23 likely with at most 5.3 mm of new rain; the newest member closes 4 (Ash St Clinton x2,
  Route 117 Lancaster, Boundary St Marlborough); 19 come from older members only, 14 of them only from the 25 Dec 00Z and 24 Dec 18Z
  members (Op note 63). 6 of the 23 likely are HOLLOW1 segments (closed hollows); the same 6 are in the 06Z list of 68.
- State 16:53Z: sentinel QUIET, radar 1 h max 0.4 mm. Rivers 15:30-16:30Z: Woonsocket 8.55 ft rising (NWS peak 8.9 at 26 Dec 00Z,
  minor 9.0); Northbridge 8.52 falling.

Operations note 72 (25 Dec 18:51Z; before D10 output exists and before any flood report is read; adds one descriptive check, D12):
- D12, rain minus loss against gauge runoff (STORM_VOL24 lead, autopilot 18:45Z, to reproduce). For each unregulated gauge with a basin of
  at most 350 km2: the District radar-rain solve's (D10) basin rain minus loss against the gauge's storm runoff (flow above a line rising at
  0.000546 m3/s per km2 per hour from the pre-storm flow). Read when the river is back to 30 % of its rise, or at the first rain of the
  28 Dec storm, whichever comes first; gauges cut off early are counted and named. Printed: the median model/gauge ratio. Reading fixed now:
  0.8-1.25 "amount right", above 1.5 "too much water", below 0.67 "too little". No list, rule or setting changes; it says nothing about
  the 3 % rate. If D10 closes hundreds of roads, D12 is read first, to tell too much water from water in the wrong place.
- Autopilot lower limits so far (rivers mostly still at 75-100 % of peak, not to be quoted as ratios): Gates Brook 9 %, Sevenmile 13 %,
  Stillwater 14 %, Quinapoxet 11 %, N Nashua at Fitchburg 13 %, Squannacook 4 %, Millbury 21 %, Nipmuc 18 % of basin rain.
- gauges.json keeps about 24 h per file; the hourly live-feed commits keep the record through 28 Dec, else the USGS record is pulled after.

Operations note 73 (25 Dec 20:48Z; before any flood report of this storm is read; descriptive line added to the score table, no rule change):
- LEN_BUDGET1: the 3 % budget counts road segments, not length (autopilot: on Aug 2021 and Sep 2023 the old model's top 3 % of segments is
  6.3 % of road length). Every list scored here also reports the share of District road length it flags, and its hit rate at 3 % of road
  LENGTH (segments taken in rank order until their length reaches 3 % of the total). The rule-6 headline stays the 3 % of segments.

Operations note 74 (25 Dec 22:00Z; before any flood report of this storm is read; descriptive, no rule or list change):
- District 18Z shadow (2 of 8 members finished at reading, 0 mm forecast rain): 0 likely, 9 possible. Closed hollows (HOLLOW1): Ash St
  Clinton (25330, 25331), East Park Terrace Worcester (24147). The other 6, read as water left from the storm in the older member: Boundary
  St Marlborough (46146), Route 117 Lancaster (50340), Gilboa St Douglas (46789), Bridge St Southborough (32705), Rogerson Crossing Uxbridge
  (32147), an unnamed Framingham segment (235). Final split after 8 of 8.
- Live display changes merged at 21:56Z (CHANGELOG): headline and outlook wording, and river Flood Warnings sent ahead now set the sentinel
  to WATCH (first such record 21:58Z: Bellingham/Blackstone from 26 Dec 00Z, Assabet towns from 26 Dec 11Z and 27 Dec 00Z). No probability,
  count or list changed; the record gap of Op notes 69-70 for warnings sent ahead ends at 21:58Z.

Operations note 75 (26 Dec 00:48Z; before D10 output exists and before any flood report is read; descriptive, no rule or list change):
- Fixed-hour check (autopilot 00:44Z lead, from the rebuild's RIVER_WINDOW1). Of the 24 Dec gauge reads, only EARLY_RISE1 stops at a fixed
  hour (08Z-22Z, Op note 45), on purpose: it compares early storm runoff depth, not the peak, and is reported as "early volume" only, never as
  a peak or total-volume result. D12 (Op note 72) already waits until each river is back to 30 % of its rise, or the first rain of 28 Dec,
  and names gauges cut off early. D9 is rain only and D10 compares road lists, so neither reads a gauge window. No gauge peak comparison is
  pre-registered for this storm; if one is added later, each gauge is first shown to have peaked inside the window.
- Gauges at 23:37Z (repo feed): Northbridge 8.43 ft, falling from its 8.88 ft peak at 12:30Z (action 8, minor 9); Blackstone at Millbury
  5.01 ft, falling; Blackstone at Uxbridge (Rt 122) 15.44 ft and Woonsocket 9.14 ft, both still rising; Assabet at Maynard 4.28 ft,
  rising, NWS forecast 5.0 ft (minor) at 27 Dec 00Z. So the lower Blackstone and the Assabet have not peaked; D12 there waits.

Operations note 76 (26 Dec 04:53Z; radar only, before any flood report is read and before D10; no rule or list change):
- Rule 3 read from the archived hourly MRMS RadarOnly QPE (radar_hourly.json in this folder, built with proto/prospective_dec2026_radar.py,
  now set by environment for this storm; the 14-15 Dec default is unchanged). First hour over 2 mm anywhere in District 3: ending 24 Dec 08Z.
  Last hour over 2 mm: ending 25 Dec 15Z (2.7 mm, Pepperell; 16Z 0.8 mm; 0.3 mm or less after). So the rule-3 storm end is 26 Dec 03:00Z,
  earlier than the "about 04:30Z" of Op note 72's era, which came from the live 2-minute radar (2.6 mm in the hour to 16:34Z); rule 3 is the
  archived hourly product as written. Missing hours inside 24 Dec 06Z - 26 Dec 03Z: none (26 Dec 05Z and 06Z not posted yet, outside it).
- Radar storm total (hours ending 24 Dec 07Z - 26 Dec 06Z, town mask): District mean 65.9 mm, pixel max 145.6 mm; largest 24 h at a pixel
  141.0 mm, ending 25 Dec 12Z. Town maxima: Bellingham 133.3, Milford 116.4, Douglas 111.0, Hopkinton 107.3, Upton 102.5, Sutton 102.0 mm.
- Label read 1 is therefore due from 31 Dec 03Z (storm end + 5 days, rule of the reading plan). D10 (radar-rain solve) may start now.

Operations note 77 (26 Dec 04:55Z; before any flood report is read; D10 set-up, no rule or list change):
- Op note 60(b) spike test on Pass2 at the Franklin cell (nearest local maximum to 42.045, -71.395), hours ending 24 Dec 16-19Z: 3.7 / 6.8 /
  17.0 / 11.2 mm against 5x5 medians 3.4 / 6.3 / 10.2 / 8.8 and best neighbours 3.6 / 7.3 / 12.9 / 10.7. Not flagged in any hour, so D10
  takes Pass2 as it is, with no cell replaced.
- D10 solve queued on Turing (run_storm, NAME d10_dec2026_24_radar): whole District, 20 m, MRMS Pass2 hourly from 23 Dec 18Z (the District
  run's 12 h start-up before the 06Z issue) for 60 h to 26 Dec 06Z, the 06Z run's 48 h end; settings as forecast_d3.slurm (cn, AMC II, CN
  scale 0.88, parity, 2 mm/h infiltration, Q out, notch fix, channel enforce, no baseflow water, frozen rain kept out, results consistent,
  closures counted from rain start), 1 member, light post (per-segment P). Storm entry 'dec2026_24' added to w9_lisflood.STORMS (inert for
  the live forecast). Its top 3 % is compared with frozen list (c) only after label read 1 (from 31 Dec 03Z), as D10 says.

Operations note 78 (26 Dec 09:52Z; before any flood report is read; D10 output, descriptive, no rule or list change):
- D10 (radar-rain solve, Op note 77) finished: docs/proto/turing/d10_dec2026_24_radar (summary.json, flood_meta.json read; the label fields
  of seg.json and REPORT.md were not opened). Whole District, MRMS Pass2 23 Dec 18Z + 60 h, no missing hour: rain mean 77.6 mm, max 139 mm,
  peak hour 15.6 mm at a cell. Roads at P >= 0.5: 10 (16 with the culvert layer), 6.1 km: 235 Framingham, 8975, 24147 East Park Terrace
  Worcester, 24879, 25330 and 25331 Ash St Clinton, 32147 Rogerson Crossing Uxbridge, 45406, 46789 Gilboa St Douglas, 50340 Route 117 Lancaster.
  Three are HOLLOW1 (24147, 25330, 25331). All 10 are inside the District likely lists of 24 Dec 00Z (299), 06Z (611) and 12Z (697).
- Rain against the issue member on the same model grid (District box mean): the 06Z member's model rain sums to 147.7 mm (Op note 44), raw
  HRRR 115.1, radar 77.6. So the issue member had about 1.9 times the radar rain: about 1.48 from HRRR itself and 1.28 from the 20,90
  spreading. Peak-hour cell rain is alike (radar 15.6 mm, issue member 16.3 mm, autopilot read), so total rain, not intensity, separates them.
- Op note 64 expected "tens" of roads on radar rain; 10 is at the low end. Reading fixed by D10 waits for label read 1 (from 31 Dec 03Z): only
  then is it known which list caught the reports. Nothing here says which list was right.

Operations note 79 (26 Dec 16:59Z; before any flood report is read; adds numbers beside the headline, no list change):
- Roads the model never computed. The District run box stops at x = 206 km (DISTRICT_EAST1), so 5,522 of the 48,350 District 3 roads (11.4 %;
  Natick, Wayland, Millis and Sherborn wholly, and the east of Framingham, Franklin, Holliston, Medway, Sudbury, Westford and Ashland) have no
  model value. The run box holds 45,099 roads, of which 2,271 are in towns outside District 3; the top 3 % list of 1,353 is 3 % of all 45,099,
  so it is not 3 % of District 3 roads.
- Rule, for every list compared (frozen lists (a)-(d), the D-lists, D10 and the static list alike), and fixed before any report is read: the
  headline is reported as the frozen scorer computes it, and beside it two numbers: (i) all located reports on District 3 roads, with a report
  on a road outside the run box counted as a miss for every list; (ii) only reports on the 42,828 District roads the run computed. Every list is
  scored on the same report set and the same road set, the static list included, and the count of reports on uncomputed roads is stated.
- Public boxes, descriptive (EAST_BOX1 replay, 26 Dec): every public box was placed with its centre at x <= 196 km. In five of the eight
  storm cycles 23 Dec 18Z - 25 Dec 00Z (23 Dec 18Z, 24 Dec 00Z, 06Z, 18Z, 25 Dec 00Z) a gate peak lay east of that limit, near Franklin
  (-71.414, 42.049; 129-132 mm in 24 h in the 23 Dec 18Z and 24 Dec 06Z cycles), and its box was pulled west to end at x = 206 km. Nothing about
  the score follows from this until reports are read.

Operations note 80 (26 Dec 20:53Z; before any flood report is read; a tie rule, no list change):
- D10 on radar rain gives a rise above 0 to far fewer roads than the 3 % budget of 1,353 (the first all-roads dump gave 493; it lost roads with
  segment ids >= 45,099, D10's road 45406 among them, so it is being redone and the count will change). The rest tie at 0, and breaking ties by
  lowest segment id would fill the list at random.
- Rule, for D10 and for any list whose positive scores are fewer than its budget: hits are counted among the roads scoring above 0, plus the
  expected hits of a random fill of the remaining places from the tied roads: a site with k of its roads among the tied roads counts
  1 - (1 - q)^k, with q = places left / roads tied. Every list compared is also shown cut at the same number of roads as D10's positive count,
  so that all lists are compared at one size. The headline as frozen is still reported, with this beside it.

Operations note 81 (26 Dec 21:50Z; before any flood report is read; numbers for Op note 80 and one descriptive line, no list change):
- D10 all-roads dump redone with the real road roster (docs/proto/turing/rankdump_d10, rankdump_2026122406): 45,099 rows each, every wet road in
  the roster, all 10 D10 roads at P >= 0.5 present (45406, 46789 and 50340 included). D10 has 820 roads scoring above 0 (994 with any water),
  not 493. So Op note 80's common list size is 820 roads, and D10's 3 % list fills its other 533 places at random from 44,279 tied roads.
- Deep at onset (ONSET_DEEP1): in the 24 Dec 06Z issue run, 10 roads have P(close) >= 0.5 but ranking score 0, because the score subtracts the
  depth already there at rain onset: 2505, 2508, 2509, 3482, 17780, 22946, 22947, 23938, 46662, 50313. The frozen lists stay as they are.
  Beside the headline, the score is also shown with these 10 put at the top of the list (pushing the last 10 out), for the issue run and any
  other list where the same thing happens; the count of such roads is given for each list.

Operations note 82 (27 Dec 09:52Z; before any flood report is read; a control list added, no list or rule changed) (MAP10_28):
- List (e), the fixed 10-year map: the top 1,353 roads of docs/proto/design/roads_10yr.csv (commit ee22933f4, on main since 20 Dec) by
  peak_depth_m inside the 45,099-road roster, ties by lowest segment id (docs/proto/archive/dec2026_28_freeze/controls/list_e_map10_top3.csv,
  the same file used for 28 Dec). Scored like the frozen lists, with all roads, similar traffic, by length, red-line rate and share flagged; the
  ranking run's hits split into roads shared with (e) and roads only the storm run lists. Reading as 28 Dec Op note 13: descriptive for one
  storm; the storm run adds value only if its hits minus (e)'s have a range above 0, pooled over fresh storms.

Operations note 83 (27 Dec 23:55Z; before any report of this storm was read): LABEL_WORDS1, report labels only. In proto/storm_archive.py (lab_massdot,
lab_scf) and massdot_check.classify: (1) the not-flood word 'ice' had no word start, so police, service, office, notice and advice counted as ice
and real flood reports were dropped; now ice, icing and frozen match as whole words only. (2) A report whose only flood word is 'impassable'
and that names a tree, limb, branch, wire, pole or power line is not a flood report; with a real water word as well it stays a flood report and
is tagged wind+water. This changes which reports count as flood labels, not any frozen list. Labels are counted under the old and the new
rule side by side when the reports are read. Checked: the example sentences come out right (selftest); none of the 3 saved MassDOT flood rows
since October changes. Not checked here: the autopilot's count over the 1,139 saved SeeClickFix issues (19 come back), because that file set
includes protocol-locked storm windows that this thread does not open.

Operations note 84 (28 Dec 20:55Z; before any report of this storm is read):
Scoring definitions fixed now (28 Dec 20:55Z), before any report of this storm is read, the same for every list:
- Ties in similar-traffic lists: round(0.03 x n) roads per traffic group, ties broken by lowest segment id (as the frozen top 3 % lists and
  list d already do). Where a group's last places are filled by tie order alone, the count of such places is reported beside the score.
- Repeated reports: the per-report count of rule 8 stays as written. Beside it, a per-place count: reports within 150 m of each other (single
  link, same storm window) are one place, caught if any of its reports is caught (the rebuild's site rule, flood/truth/build.py). The
  'under 5 located reports: counts only' rule is judged on places.

Operations note 85 (29 Dec 00:00Z; before any report of this storm is read): rule 6's scorer for this storm and the 28 Dec storm is
proto/forward_score.py (FWD_SCORER1; the 14-15 Dec scorer is left unchanged). It matches each located report to the run's road lines in
docs/site/data/forecast_d3/network.json within 30 m, scores lists (a)-(d) per report and per place (Op note 84), at a 3 % length budget and
on similar-traffic lists, and prints each list's chance rate beside 0.066. List (b) is matched to its site points. Its selftest passes on
made-up reports only (29/31 m placements; 4 reports at one place give 4 report hits and 1 place hit; a point east of the box is a miss for
every list; listed roads all have geometry). The ranking run here is 24 Dec 00Z (FREEZE_USED.json); its full rank dump was queued at 00:00Z, so
list (c)'s similar-traffic score waits for it. Collecting the located reports (LSR, Storm Events, MassDOT events log) into the scorer's
input is a separate step, not yet built.

Operations note 86 (29 Dec 00:01Z; before any report of this storm is read):
Report collection, fixed now (29 Dec 00:01Z), before any report of this storm is read: proto/forward_score.py collect turns the archive follow-up's
labels file (proto/data/labels_<storm>_auto.csv, already flood-filtered by storm_archive.py and inside District 3 towns) into the scorer's
input, keeping reports whose UTC time is inside the rule-2/3 window (time_local read as US/Eastern). SeeClickFix rows become crowd
(descriptive, rule 7). A report placed only at a town point (coord_quality 'town': no road named, so not snapped to a road) is not a located
report in the primary count; it is scored at its reported point as a sensitivity beside it. The follow-up collects only inside the archive's
own window, so that window must cover the rule window before collection (ARCH_WIN1). Tested end to end on the 14-15 Dec labels only.

Operations note 87 (29 Dec 00:02Z; before any report of this storm is read): window gap. Rule 3's report window runs from the issue cycle
(24 Dec 00Z) to 12 h after the last radar hour over 2 mm (hour ending 25 Dec 15Z, radar_hourly.json), so 24 Dec 00Z to 26 Dec 03Z. The
archive follow-up collected labels on 26 Dec 12:02Z for its own window, 24 Dec 10Z to 26 Dec 11Z, which misses 24 Dec 00Z-10Z (rain began
about 07Z). At read 1 a supplementary pass collects the same sources (LSR, MassDOT events log, SeeClickFix; Storm Events at read 2) for
24 Dec 00Z-10Z with the same storm_archive.py filters, into its own file, and the scorer reads both files clipped to 24 Dec 00Z - 26 Dec 03Z.
Reports from 26 Dec 03Z to 11Z that the archive file holds are outside the rule window and are not counted (rule 2 of the 28 Dec PREREG:
they count for neither storm). Nothing from either file has been read.

Operations note 88 (29 Dec 00:09Z; no report read): the supplementary pass of Op note 87 ran on GitHub Actions (labels_window.yml, run
52413638226, success) and committed proto/data/labels_arc20261224_gap0010_auto.csv at 00:08:43Z for 24 Dec 00Z-10Z. The file has not been
opened. Whether each source answered (the run prints LSR / MassDOT / SeeClickFix ok flags) is checked at read 1 from the run log; if LSR
did not answer, the pass is run again then.

Operations note 89 (29 Dec 00:51Z):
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
- RANKDUMP24 landed and passes (autopilot's check): rankdump_2026122400 has 45,099 rows and its first 1,353 equal the frozen top3pct.csv in
  order. Lists for this storm: c 1,353, c at the 3 % length budget 606, d 1,353 (length 770), a 444, b 38 sites, similar-traffic c and d 1,352.
- The 00Z-10Z supplementary pass (Op note 88) is run again saving its raw LSR rows to a side file, so its source points are kept; neither file
  is opened before read 1.
- 24 Dec pass re-run at 00:57Z (Actions run 52420334049, success): proto/data/labels_arc20261224_gap0010_lsr_raw.csv now holds the raw LSR rows (its presence shows the LSR source answered); neither file opened.

Operations note 90 (29 Dec 01:51Z):
LSR_ROUND1 (29 Dec 01:51Z), before any report of this storm is read; adds to SNAP_SCORE1. A 2-decimal point (as every District LSR gives) can sit up
to about 0.7 km from where the flood was, so a 30 m match cannot measure a list with it. Checked in the scorer's selftest: made-up floods placed
ON the roads of the 28 Dec list c are all found at 4 decimals and only 7 % at 2 decimals; the autopilot's own simulation gave 8.0 % (c),
10.9 % (d), about 68 % at 3 decimals. Rule from now on: (a) the located count, its rates and the 'under 5 places: counts only' rule use only
reports whose source point has 4 or more decimals (MassDOT events-log points; Storm Events begin points where they carry 4); (b) 2- and
3-decimal reports get their own line per decimals, descriptive, with a chance rate computed after the same rounding (about 3 % for c at 2
decimals, against 8.3 % unrounded); (c) no rate from LSR alone is quoted; LABEL_PLACE1 text-placed reports stay descriptive as written. A
reports file without src_decimals is refused, not defaulted.

Operations note 91 (29 Dec 02:52Z):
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

Operations note 92 (29 Dec 16:00Z; before any flood report of this storm is read):
- TOWNS73_FROZEN: from 29 Dec the site's District 3 has MassDOT's 77 towns (Acton, Ayer, Medfield and Millbury added; docs/data.json had them
  in Districts 4 and 5 since 17 Oct). This test keeps the 73 towns it was registered on: docs/proto/scoring/towns73.json lists them, and the
  scorer drops reports located in the four towns. Rule 2, the rain mask and every frozen list stay as written. The four towns are left out.

Operations note 93 (30 Dec 02:55Z; before the first reading): the frozen District lists rank by peak minus the depth at the rain onset, and the
peak is taken over the whole run, so a start-up pulse that drained before the onset may be counted (28 Dec PREREG Op note 67, PRERAIN_PEAK1).
The lists stay frozen and are scored as written at 31 Dec 03Z; any listed road whose depth came only before the onset is reported beside,
not removed.

Operations note 94 (30 Dec 10:52Z; before the first reading; no flood report opened; scorer and collection only, no list change):
- READ1_FRESH1: the labels file proto/data/labels_arc20261224_auto.csv and archive obs/lsr.csv were written once, in cfca52fd1 (26 Dec 14:10Z),
  before LABEL_WORDS1 (6f6f51d6d, 27 Dec 23:55Z, Op note 83) and about 11 h after the rule window closed, so its MassDOT and SeeClickFix rows
  went through the old word rule and the 5-day wait of rule 9 catches no late report; the follow-up will not collect again by itself.
  Read 1 is therefore taken from one fresh pair: at or after 31 Dec 03Z, labels_window.yml for arc20261224, t0 2026-12-24T00:00Z,
  t1 2026-12-26T03:00Z, out proto/data/labels_arc20261224_read1_auto.csv (with its _lsr_raw side file), scored with collect --labels and
  --raw-lsr, not from the 26 Dec file plus the gap file. The old files stay untouched, kept only for the old-rule / new-rule count of Op
  note 83, which applies both word rules to the same fresh MassDOT and SeeClickFix text (old against new files also differ by date).
  Checks: the run log says ok for LSR, MassDOT and SeeClickFix (else rerun); every row inside the window after collect; 73-town filter
  applied; no MassDOT EventId twice; rows added and lost against the old files stated by source.
- FWD_SCORER1, done before reading (proto/forward_score.py, selftest passes, frozen hashes unchanged): list (e) added to storm 24 (Op note 82,
  the 28 Dec file); every list also cut at D10's 820 positive roads (Op notes 80 / 81: c, d, e and D10, e's full order by peak depth inside
  the roster, ties by lowest id); share of roster road length printed for every list (Op notes 73 / 82; c 6.5 %, d 5.6 %, e 6.3 % at 1,353).
  Still to add before or at read 1: D10 at 3 % with the tie rule of Op note 80, deep-at-onset roads (Op note 81: 10 in the 24 Dec 06Z issue
  run; 3 in the 00Z ranking run, 46662, 52217, 52247; both stated), the 42,828-road reading (Op note 79), the red-line rate, and D2's public-box
  and shadow lists. Under 5 precise places the reading is counts only anyway.
- GRID150: the scorer's road grid was padded by 30 m, so the 150 m Storm Events reading missed roads across a 200 m cell edge. Fixed (padded
  by 150 m); near() now equals a brute-force search at 30 and 150 m on 1,000 points (in the selftest); 30 m results unchanged.


- **Op note 95 (31 Dec 00:05Z, ROW_MIX1, written before read 1; no 24 Dec report opened):** MassDOT rows logged before the parser fix
  (25 Dec 07:56Z) can carry another event's place (docs/proto/obs/massdot_events/SUSPECT_ROWS.md); the autopilot reports that one I-90
  event appears with 17 different coordinates plus one empty in rows created before 20 Dec, so the problem is wider than that file says.
  Rule for read 1 and later reads: a MassDOT flood row logged before 25 Dec 07:56Z counts as located only if its EventId has one place in
  the whole MassDOT log, or its point lies within 150 m of a road segment carrying its RoadwayName (the scorer's name match). Otherwise it
  is 'road only': listed, not counted as a located report. The read prints how many rows this moves, by source. Beside the MassDOT line
  it prints the share of polls in the window, up to 25 Dec 07:56Z, that dropped events (the autopilot counts 69 of 77; the read
  recounts it from the poll log), so that zero MassDOT rows is not read as zero closures. The read uses the fresh pull's _lsr_raw side
  file and checks that LSR, MassDOT and SeeClickFix each say ok in the run log (Op note 94).

- **Op note 96 (31 Dec 03:10Z, READ 1, counts only):** fresh pull at 03:00Z (labels_window.yml run 52890473756, out
  proto/data/labels_arc20261224_read1_auto.csv and its _lsr_raw side file); the run log says ok for LSR, MassDOT and SeeClickFix.
  Scorer selftest passes. Collect over the rule window 24 Dec 00Z to 26 Dec 03Z (73-town filter): 4 rows, all SeeClickFix (crowd,
  descriptive only), every row inside the window. LSR: 22 Massachusetts rows in the raw file, 11 flood-type, none in a District 3 town
  (Newton, Rowe, Westfield, New Bedford, Rehoboth, Attleborough, Westport, Holbrook, and 3 coastal). MassDOT: 0 flood rows, so no EventId
  twice and ROW_MIX1 moves 0 rows; beside it, 69 of 77 polls in the window up to the 25 Dec parser fix dropped events
  (EVENTS_FEED1_loss.json), so zero MassDOT rows is not zero closures. Storm Events: not in this pull. Score
  (docs/proto/prospective/dec2026_24/read1_score.json): 0 located official reports, 0 places, so every list reads 0 hits and the reading is
  counts only, as expected. Comparators printed: length shares c 6.5 %, d 5.6 %, e 6.3 %, at the 820 cut c 4.0 %, d 3.2 %, e 3.9 %, D10 4.1 %.
  Against the old files: the 26 Dec file held 3 SeeClickFix rows and the gap file 1; the fresh file holds 7 SeeClickFix rows (3 of them
  after the window), nothing lost; no LSR or MassDOT row in either. The old-rule / new-rule word count of Op note 83 is not done here: the
  label file keeps only rows that pass a rule, so the old rule needs the raw SeeClickFix text; owed. RAIN_SPLIT1 cannot be read on 0
  reports. The frozen lists, rules and marks are unchanged.
