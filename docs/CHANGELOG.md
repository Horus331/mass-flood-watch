# Changelog

Newest first. Model changes, live-system changes and evaluation results that change what the site says.

## 2027-01-02

- USGS_SWEEP1: the river-road gauge log now reads USGS through the shared reader (proto/usgs_api.py), and the model's inflow step stops asking the old USGS site service after it shuts on 22 Feb 2027. Same gauge values read both ways on all five gauges. docs/proto/usgs/USGS_SWEEP1.md.
- PUBLISH_ONCE1 (Turing forecast job, operations only): the District 3 forecast publishes its complete set of members once, not once per member that finishes during a publish (2 Jan 06Z cycle: 7 publishes). Closures and headline unchanged. docs/proto/forecast/PUBLISH_ONCE1.md.
- PLAN_ENV1 extended (Turing scripts, no live change): design_storm, hist_storm, run_plan_display, run_plan_gpu and score_plan stop a task when its plan cannot be read, as repost_plan and run_inlets already do.

## 2027-01-01

- Live outlook (OPEN_SPAN1): since warnings can run 'until further notice', a river Flood Warning reached day 7 and a day with 2.1 mm was shown as a storm ('Heavy rain possible'). A day whose only flood alert is a river Flood Warning now counts as the alert alone, not a storm, up to 10 mm of rain (the same rule that already held under 2 mm). Watches and Flash Flood Warnings are unchanged. Replay of 60 outlooks since 24 Dec: 3 days change, all under 10 mm with a river warning alone. No new text.

- Live river warnings (WARN_AHEAD2): for each warning and town only the newest NWS message counts now, before any other check. An update that moved a warning's start no longer leaves the older message listed as a second warning ahead (Acton, 00:10-00:40Z today), and a cancel for some towns now takes those towns out at once. Replay of the last 48 h of status: only the repeated Acton line goes. Removes wrong lines only; no new text.

## 2026-12-31

- Live river warnings: a warning whose update moved its start time (the Acton warning, renewed 16:11Z) was listed twice among the warnings ahead; updates of one warning now count as one, the newest (part of the 'until further notice' fix). Replay on today's alerts: same towns, no warning lost.

- Keeper: the flood sources logger (flood_sources_log.yml) is restarted when no run has started for 32 min, as GitHub's own schedule for it started none in its first hours. Logging only.

- Live map: a data credit line in the map corner names MassDOT as the provider of its road and road-event data (as MassDOT's developer licence asks), NOAA, NWS and USGS, and Open-Meteo for the week rain table (CC BY 4.0), with a link to all sources; the sources page says the same. Display only.

- Live site: NWS river warnings that run 'until further notice' now say so, instead of showing the time their message expires as the end (31 Dec: the Sudbury and Charles warnings showed as ending at 1 PM). A warning that NWS updated now shows one end time, its newest, on both the forecast and the outlook, with minutes when they are not on the hour. Display only; no model or score change. Mo approved the change on 31 Dec. Details: docs/proto/forecast/WARN_END1.md.

- Dec 24 storm test, reading 1 (scoring only): a fresh pull of reports found no official flood report on a District 3 road in the window, only 4 SeeClickFix posts, so the test reads as counts only. Nothing live changes.

## 2026-12-30

- Correction (31 Dec 00Z): the 21 Dec start-water setting (LF_BASEFLOW_WATER=0) removes start water not only on lakes and reservoirs but on every water-mask cell, which includes wide rivers and channels draining more than 50 km2. The results measured with it stand; a test of a lake-only version is planned (docs/proto/calib/PREREG_RIVER_BASE1.md). Nothing live changes.

- Practice storms re-run with today's lake setting (SCORE_START0, 14 of 15 so far): the 20 false Framingham closures are gone; [31 Dec 01Z: all 15 done] the 3 % rate is 11 of 40 = 27.5 %, the same as before, red-line 1 of 40 (2 before). Scoring only; nothing live changes.

- FLAT_GUESS1: a flat guess (lowest ground + one fixed depth) added as a standing comparator for the March 2010 high-water marks: 0.81 m mean absolute error, against 0.79 m for the rebuild model and 1.49 m for the old engine. Scoring only; nothing live changes.

- Storm scorer (no live change): the 150 m reading of Storm Events reports could miss roads across a grid cell edge; fixed and checked against a brute-force search. The Dec 24 scoring now also reports the fixed 10-year map list, a common 820-road cut and each list's share of road length.
- Scoring report (no live change): the open-storm report now prints, beside each 3 % rate, how deep the water is at the 3 % cut and how many hits hold 5 cm or more (CUT_DEPTH1). The start-up water switch (PRERAIN_PEAK1) missed one of its three marks by the letter (3 % rate fell exactly 5.0 points) and stays off.
- Forecast code (no visible change): forecast.evaluate gained an opt-in input for rain that already fell, used only to place boxes in a shadow test (BOX_FALLEN1, not adopted). The prototype gained an opt-in switch for start-up water (PRERAIN_PEAK1, under test). Both are off; the live map and forecasts are unchanged.

## 2026-12-29

- 23:51Z ISSUE_WIRE1 wired (shadow District run only, not the public map): forecast_d3.slurm now passes the cycle's issue time to the k-of-n step
  (--issue), so a member's closure counts as new only with rain still to come after the issue hour; roads already flooded or left over from
  before are listed apart (left over / may already be under water). Replays passed checks a-d (29 Dec 00Z 349 / 103 -> 266 / 133; 28 Dec
  00Z and 18Z unchanged), and the 29 Dec 18Z case passed its mark written before the run (likely 10 -> 0, mark 2 or fewer; possible 11 -> 2).
  Wired between cycles, with no District cycle running. Check on the first cycle: its lists must equal a replay of the same cycle exactly.

- 16:00Z D3_TOWNS77: District 3 now has MassDOT's 77 towns, not 73. Since the site started (17 Oct 2026) docs/data.json marked Acton and Ayer as
  District 4 and Medfield and Millbury as District 5, against MassDOT's own list (mass.gov, Highway District 3 Office, read 29 Dec). Those four
  are now District 3 (old value kept as district_before_20261229). Affected from 17 Oct to now, and changed from this commit: the sentinel's
  NWS alerts (only alerts touching the 73 towns counted, so an alert for those four towns alone was missed), the forecast rain gate and the
  week table (town maxima over 73 towns), the site's rain-by-town list and forecast-area outline (coverage.json rebuilt), the uncomputed-towns
  note, and which flood reports the archive keeps (reports in the four towns were dropped as outside the District). Not affected: the road
  roster and the 3 % road total (the roster comes from the run box, which already holds Acton's, Ayer's and Millbury's roads; Medfield lies
  east of the District run box and has no roads in it). Kept as they were: the frozen rankings, the sealed runs, the 26.8 % headline and the
  24 Dec and 28 Dec tests, which keep the 73 towns (docs/proto/scoring/towns73.json; proto/forward_score.py drops reports from the four towns
  for those two tests). Checks: forecast, sentinel, storm_archive, outlook and forward_score selftests pass; d3_towns gives 77; frozen list
  hashes unchanged.

- 15:04Z STORM_TAIL3 (wording only): when the storm-water line is handed on through a later cycle that had no likely road, it now says "the
  last run with likely closures (issued <time>)" instead of "the last flood run", since a later run came in between (12Z named the 00Z run
  although the 06Z run came after it). The case without a cycle in between, and the quiet-cycle text, are unchanged; forecast selftest passes.
  The live 12Z status headline was rewritten the same way (headline only; no count changed).

- 10:31Z NWS_HOLD1 and STORM_TAIL2 live (display only; Mo's yes 10:30Z). (1) When the sentinel cannot read api.weather.gov, it keeps the last
  good read's warnings for up to 12 h, re-judged at the new time, and says "NWS alerts unreachable: warnings shown are from <time>" (or
  "warnings may be missing here, check weather.gov" when it has nothing to hold); a good read gives the same output as before. Limit: a warning
  cancelled during an outage can stay up to 12 h. (2) The forecast headline says "Water from the storm may still be on roads: the last flood run
  (issued <time>) had N likely and M more possible" also on a forced run with no likely road (this morning's 06Z read "0 likely, 14 more
  possible" during Flood Warnings, after 87 / 38 at 00Z), adds "this run has N possibly closed", and hands the named flood run on to the next
  cycles within 12 h of it. The warning clause now runs beside it and names the warning in force that ends last, warnings before watches.
  No state, box, probability, k-of-n or count changes. Checks: forecast and sentinel selftests; quiet-cycle text byte-identical; a dry day with
  no recent storm gets no line (quiet or forced); replays on the real 00Z, 06Z and sentinel files. Limit: the line ends 12 h after the named
  flood run (00Z -> through 12Z), so the 18Z map drops it while the warning sentence stays.

## 2026-12-28

- 09:14Z LEFT_ALL1 live (display only; Mo's yes 09:13Z): the line "Likely closed in the previous forecast, not computed now" looked back one
  cycle, so on 28 Dec 00Z it named 16 roads and forgot 14 of the 30 that left the boxes during this storm (Leominster 5, Oxford 4, Douglas 2,
  Sutton 2, Spencer 1, Charlton 1), and it named Winchendon although its road was likely in the same forecast. It now looks back over every
  earlier cycle of the open storm (the forecast archive), never names a road the present cycle lists as likely, and reads "Likely closed in an
  earlier forecast of this storm, not computed now". Applied to the current (00Z) status too: only its town_coverage changed. Counts, boxes,
  lists and gate unchanged. Page version n29.

- 00:52Z OUTLOOK_SEAM1 cut widened (same display fix Mo said yes to on 27 Dec): the 00:39Z outlook still showed Monday 76 mm in the 2-hour bars
  against 60 from the NBM GRIB (ratio 1.28, under the 1.35 cut) and Tuesday 12 against 4 (under the 5 mm floor). The bars are now also dropped
  when they differ from the GRIB day total by at least 5 mm and by more than 20 %. Back-test on 228 past outlooks: every earlier drop kept, 22
  more days dropped, all real mismatches. Applied to the current outlook too. Gate, levels, towns over the gate and verdicts unchanged.

- 23:55Z LABEL_WORDS1 (report labels, before any 28 Dec report was read): the not-flood word 'ice' now matches only as a whole word (police,
  service, office, notice and advice no longer drop flood reports), and a report whose only flood word is 'impassable' and that names a fallen
  tree or wires is not counted as flood (with a real water word it stays flood, tagged wind+water). No forecast, list or score changes.

## 2026-12-27

- 23:39Z OUTLOOK_SEAM1 fix live (display only; Mo's yes 23:38Z): the week table's 2-hour rain bars come from Open-Meteo's hourly NBM, which on
  27 Dec put a whole 6-hour total into one hour where NBM goes from hourly to 6-hourly, so Monday showed about 76-84 mm mean / up to 98 mm in a
  town against the NBM's ~50-56 / ~64. The outlook now drops a day's 2-hour bars when their total is more than 35 % off the NBM GRIB total
  (full days with at least 5 mm), and the page shows the NBM totals for that day. Gate, levels, towns over the gate and verdicts are unchanged.
  Proper fix (bars from the NBM GRIB itself) after the storm (OUTLOOK_SEAM1 B).

- 14:21Z EAST_BOX1 live (Mo's yes, 14:20Z): public forecast boxes may now sit as far east as x = 224 km (was 206 km), so Natick, Wayland, Millis and
  Sherborn can be computed when the rain peaks there. Test run on GitHub (24 Dec 18Z) passed: same depths as the live box in the shared strip,
  all 13 likely roads kept. Archive and observed-rain boxes use the same limit. The 27 Dec 06Z and 12Z cycles' boxes are unchanged by it.
  Logged in the 28 Dec PREREG (Op note 17) before the issue cycle.

## 2026-12-26

- 17:13Z LEARN1 answer key built (no model change, nothing live): proto/rank/learn1_key.py applies LABELS_OPEN_AUDIT Amendments 1-2 to the rebuild's
  open key. 90 sites -> 65 (official 38 -> 13): 9 NWS snow/wind rows out, 11 labels moved to the crossing their text names, 14 "road only",
  Sudbury 2 Mar 2018 flagged. Two blind readers agreed on every point both placed; 4 house numbers differ (one reader had no geocoder).
  Files in docs/proto/rank/learn1_key/; reader tool proto/rank/place_tool.py.

- 11:52Z FC_ALLBOXES1 display fix: the other boxes' roads now hide and return with the open box's own (slider outside the flood window,
  and the forecast-agreement tick box). The open box's agreement layer also comes back when the slider returns to the flood window; before,
  it stayed hidden once the slider had left it. ui_check probes the slider in, out and back in, and records the page version it loaded.
- 10:57Z HEADLINE_EXPIRE1 (display only): the status keeps the end time of the NWS alert named in the headline (nws_clause_until), and the
  page drops that clause once the alert has ended (live case: "an NWS Flood Warning is in force Fri 9 PM to Sat 4 AM" still showed on
  Saturday morning). Takes effect from the next forecast run.
- 10:52Z FC_ALLBOXES1 fixes (autopilot review, checked): the "not computed now" note counts every likely road of the previous cycle that
  lies in no current box, per road, so partly covered towns count too (24 Dec 12Z -> 18Z: Worcester 63, Grafton 14, Charlton 9 ... 141 roads
  from the cut list; 359 over the 7 storm cycle changes, the autopilot's own count from the same lists). The status now keeps an uncut list
  of likely roads (KOFN_CAP1, likely only), so later cycles count all of them. A re-publish of the same cycle keeps the note. The note is one
  line ("Likely closed in the previous forecast, not computed now: ..."); the long town lists sit behind a tap. tools/ui_check.py opens the
  two-box test cycle on desktop and iPhone 13 and fails if the other box's roads or the town note are missing.
- 09:56Z FC_ALLBOXES1 (display only; Mo's yes 24 Dec): the forecast map draws the likely and possible roads of every box together, not
  only the open box's (tap one to open its box), names the District 3 towns the boxes leave out ("Not computed in this forecast"), the towns
  only partly covered with their share, and any town that had likely roads in the previous cycle and is now outside every box ("not computed
  in this cycle; the previous forecast had N likely roads"), so a fall in the headline count does not read as a fall in risk. Checked on the
  24 Dec 00Z -> 06Z cycles: Worcester 11 and Spencer 10, as specified. The status file now keeps likely_by_town from the full k-of-n.
  No model output, count or frozen file changes. Preview with ?fc=test_water (a 7 Nov test cycle with two boxes).

## 2026-12-25

- 21:56Z Live wording and alert display (no probability, count, gate or road class changes), merged from branch storm-tail1. The rain ended
  about 17Z; I had held these for the formal storm end (26 Dec about 04:30Z), but the public text was wrong in four places, so they go live now.
  STORM_TAIL1: a quiet cycle within 12 h of a flood run says water from the storm may still be on roads and names that run's counts,
  instead of "No road closures expected". RIVER_AHEAD1: Flood Warnings sent ahead of their onset (the Assabet at Maynard warning) make the
  sentinel WATCH, never ACTIVE before onset, and are named in the headline ("river" only for river-flood VTEC); they were dropped before.
  ALERT_BADGE1: an outlook day flagged only by an NWS alert shows "NWS warning" and the alert's name, not "6 h limit", and "runs once within
  48 h" only for days outside the window. ALERT_SPAN1: such days no longer join a storm, so the outlook headline reads Monday only, with the
  warning named, instead of "Fri-Mon". Selftests of forecast, sentinel, outlook and forecast_turing pass.
- 16:52Z Site text (display only). The District shadow line no longer says it "flags about 3 times too many roads": that was one
  past storm against a radar-rain run. It now says the run is not yet scored against reports, flags 20-60 % more than the box forecast
  inside the same boxes (24 Dec, preliminary), and about 3x a radar-rain run in the Sep 2023 hindcast. WEBGL_MSG1: with WebGL off, a
  quiet forecast showed "Unavailable" because the map threw before the card was filled; the map is now built inside its own try, with
  a short note in its place.
- 15:49Z SENTINEL_PUSH2 (live fault, fixed; corrects the 13:07Z entry): my 13:07Z storm-watch change started each push try with a bare
  `git rebase --abort`, which fails when no rebase is open, and GitHub runs the step with bash -e, so every Sentinel run from 13:58Z stopped
  before pushing. docs/site/data/status.json (NWS alerts, storm state) stayed at its 12:58Z version until this fix. The loop now uses the
  same pattern as the other workflows (abort only after a failed pull); tested under bash -e with and without a conflict. storm_watch.yml
  had the same weakness after a failed pull and got the same fix.
- 13:07Z Live-system fixes (no model change). PAGES_RETRY1: pages_deploy failed three times today (10:51, 11:01, 12:37Z) with "in progress
  deployment" while the build had passed; each time the next push deployed fine, so the site was at most about half an hour behind. The deploy
  step now retries once after 2 minutes. SENTINEL_PUSH1: the storm watch failed once (25 Dec 01:29Z) on a rebase conflict in status.json that
  left every retry stuck; it now aborts a stuck rebase before each try and keeps its own newer status lines on a conflict. All later runs passed.
- 11:51Z PAST1 (evaluation, no site change): on open storms, ranking roads by earlier flood reports catches 31.5 % of sites against 12.0 % for
  flood model + traffic, and the model adds nothing on top of that history. It fails its check outside Fitchburg and Worcester (30 sites), so it is not a
  learned-ranking input; it tightens the learned-ranking test folds instead (docs/proto/rank/PAST1.md).
- 11:42Z DRAIN_EST1/2 (evaluation, no site change): a drainage-strength estimate for every District 3 road, learned from the 13 towns
  with whole-town pipe maps and tested by hiding each town, fails the bar written before it, in both tries (docs/proto/drains/DRAIN_EST2.md).
  It does not go into the learned ranking. Search of the 38 towns not checked on 14 Dec found no public pipe layer (PIPE_COVERAGE.md).
- 08:56Z EVENTS_FEED1, part 2: the live validation feed (proto/live_feeds.py massdot_events) had the same one-event parser and now uses the
  shared proto/massdot_parse.py with the logger (selftest: wrapped, unwrapped, empty, namespaced feeds; no fields mixed). The logger also
  saves one raw copy of the feed when raw/ is empty. The loss before the fix is sized from the poll history: 77 % of 3,673 polls since
  21 Oct dropped events (about 3 events per poll on average, up to 12), 85-100 % in four of the six storm windows of MASSDOT_CHECK.md;
  notes added there and in the forward-test RESULTS.md (and to their generators) that MassDOT zeros before 25 Dec 07:56Z are not evidence.

- 07:55Z EVENTS_FEED1: the MassDOT roadway-events logger logged only one event per poll. Its parser took each child of the feed's root as
  one event; the feed wraps its events in one element, so every poll gave one flattened row (the last event) while the feed held 1 to 7
  (poll sizes moved in steps of about 1,160 bytes with items=1). Now each element holding an EventId is one event, the old rule is kept as
  a fallback, and the raw XML of every poll whose size changes is saved in docs/proto/obs/massdot_events/raw/. Selftest covers wrapped,
  unwrapped, empty and namespaced feeds. Old rows stay as written; the log before this fix is incomplete since October.

- 02:51Z KEEPER_F48: the keeper no longer starts the forecast before the new HRRR cycle's 48 h file is on AWS. At 01:49Z it started a run
  with no cycle named, which fell back to 24 Dec 18Z (already published at 00:43Z), ran for about 2 h and held the 25 Dec 00Z run behind it.
  Now, when the due cycle is not yet published, the keeper asks AWS for that cycle's f48 index and waits while it answers 403 or 404; if AWS
  cannot be asked it starts the run as before. Checked by running the keeper's function against today's cycles (00Z posted: start; 06Z at
  07:49Z, not posted: wait). The forecast workflow, the model and the 24 Dec test files are unchanged.

## 2026-12-23

- Forecast publish: an older run can no longer overwrite a newer or more complete forecast of the same cycle. On 23 Dec at 09:06Z an old re-run replaced the full 00Z forecast (0 likely, 3 possible) with an older, partial one (0 likely, 1 possible); the full one was put back at 09:47Z. (RERUN_GATE1)

- Week outlook: the flood-model result now goes on the day that holds the storm. On 23 Dec it sat on dry Wednesday as level 4 "Flood model ran", while Thursday's storm read as if the model had not run. Now Wednesday reads Quiet and Thursday reads "Flood model ran on the start of the storm (to Thu 7 PM)". Display only; no number changes. (OUTLOOK_RAN1)

## 2026-12-22

- Live radar rain, nowcast and flash-flood layers: if the AWS copy of NOAA's radar rain (MRMS) is down, as it was for about half an hour on 22 Dec and on 21 Dec, they now read the same files from NOAA's own server. Tested: identical values for all 9 products. Each feed's status says which source served it. (MRMS_FALLBACK1)

- HRRR rain: a forecast hour that is not yet on AWS while later hours are (22 Dec 18Z, hour 46) is now fetched again after a short wait instead of counting as zero rain. Affects only cycles read with a gap.

- Forecast headline: when it says no road closures in the next 48 h but an NWS Flood Watch for District 3 runs past the end of that window, it now says so ("an NWS Flood Watch runs Thu 1 AM to Fri 10 AM, past the end of this forecast"). Display only; no number changes. (HEADLINE_WATCH1)

- District shadow runs on Turing: the map step after each member's solve now asks the cluster for 112 GB and 2 h 30 min instead of 160 GB and 8 h (it uses at most 60 GB and 36 min). On 22 Dec 12Z the issue member's map step waited 53 min in the queue for its large request; smaller requests should start sooner. Same code and results; each member now also records when its map step starts. (ISSUE_LATENCY1)

- Keeper: when GitHub skips the scheduled forecast and the keeper starts it by hand, that run now also asks for the whole-District Turing shadow run (it passed turing=0 since 4 Nov). This is a second path only: the Turing queue already requests each cycle by itself as soon as it is posted (auto_d3), and did so for 22 Dec 12Z at 14:18Z. Requests share one id per cycle, so a cycle never runs twice.

- Outlook: a day that the 48 h HRRR forecast reaches only at its start now says so ("the 48 h forecast reaches only the start (to Thu 1 AM)") instead of "below the flood-model threshold"; "Flood Watch" is named once. Test run matched the live outlook on every other day. (OUTLOOK_WIN1)

- Research (no live change): the water-volume test (VOL1) is done. The smaller first soak-in (C) makes water appear at much less rain
  (38 mm vs 71 mm) but catches only 0.6 points more reported floods on 58 open storms (inside the noise) and fails the small-stream gauge
  check, so nothing is adopted. Next: where the water goes (HAND v2, routing). Also live: the site status shows a Flood Watch from when NWS
  issues it (SENTINEL_WATCH1).
- Ground state: the frozen-ground reading now retries its weather-station fetch and, if that still fails, shows the last good reading
  with its time (up to 48 h old) instead of "unknown" (GND_RESIL1).

## 2026-12-21

- Forecast workflow: when a cycle is already published, the scheduled slots still refresh the 7-day outlook (and its NWS alerts) if a newer
  long-range NBM run is posted or the outlook is 3 h old. Only outlook.json is committed; the flood model does not run (OUTLOOK_REFRESH1).
- District shadow runs: each member now records the code version and model settings it ran with, and a cycle whose members ran on
  different settings (a change went live mid-cycle) says so on the site. The 21 Dec 18Z cycle, which still shows Ash Street, ran before the fix.
- Live forecast and District shadow runs: no channel start water on lake and reservoir cells (LF_BASEFLOW_WATER=0). It removes the
  Ash Street, Clinton false closure (water from the Wachusett Reservoir cells' start water) and changes nothing else on the 21 Dec 12Z
  cycle; on Sep 2023 the 3 % count stays 33 of 86 with one closure added (docs/proto/depth/DEM_CREST3_RESULT.md).

- Live feeds: a bucket outage (HTTP 404 with NoSuchBucket, AWS 21 Dec ~16:00Z) is now retried as a transient error instead of being
  read as a missing file (proto/live_feeds.py http_get). No forecast number changes.

- MISS1 Amendment 2: the verdict weighs "street" against "model short of water" (misses in runs the model left dry, plus stream misses).
  Provisional verdict on 70 runs: short of water (65 vs 176). OPEN1 Amendment 4: short windows for 6 of the Amendment 3 storms.
- VOL1 step 0 (docs/proto/vol/VOL1_STEP0.md, no new runs): in the 37 rain-OK storms the model left dry, a median 3 % of the rain is
  left for the flood solver after the curve number and the extra 2 mm/h soak-in (11 % where it made floods). The two loss steps may
  count the same loss twice; VOL1 proper is pre-registered before any loss setting changes.

- Open storms: 19 of 62 first runs opened their time window after most of the rain (their box got under half the storm's middle
  station total). PREREG_OPEN1 Amendment 3 reruns them with the Amendment 2 window rule (proto/events_open_a2.py --set a3). Earlier
  open-storm results (GA3 G5, DRAIN1 open arms, the open 3 % rates) used those windows.
- MISS1 Amendment 1 (input check, dry-box split, decision rule) written before the thread read the open-storm sites; MISS1 now reports
  three views and a rain chart (docs/proto/case/MISS1_rain.png). Verdict is provisional until the 19 reruns are in.

- Case study of the 11 Sep 2023 storm (Leominster): docs/proto/case/SEP2023_LEOMINSTER.md with a map of every reported site caught or
  missed at the 3 % budget and the likely reason for each miss (proto/case/case_sep2023.py; no model change).
- SGC2 step 0: channel width does not explain the dry small-stream gauges (check 2 failed), so SGC2 stops and VOL1 is next.
- 28-29 Dec forward test written before any HRRR cycle covers it (docs/proto/prospective/dec2026_28/PREREG.md): same rules as 24 Dec, plus the live wet-ground band scored beside normal ground on the same reports. Decides nothing alone.
- Correction: the HWM2010 result (model water 1.23 m below the 2010 marks) came from runs with no river inflow from outside each tile, as its plan said, so it does not on its own show the model is short of water. An inflow arm is written first (PREREG_HWM2010.md, amendment 1) and its inputs are prepared on GitHub Actions (lf_inflow --prep now keeps one file per task for multi-tile plans).
- 24 Dec forward test, Amendment 2 (dec2026_24/PREREG.md), before any HRRR cycle covers the storm: crowd reports split into tiers A/B/C (most SeeClickFix "flood" rows are drain upkeep), a descriptive upper-case run with rain scaled up to the ECMWF 75th percentile, and the "wet ground" wording corrected (NWM soil normal on 20 Dec). forecast_d3.slurm gains a RAIN_SCALE switch for that run. No rule or setting changes.

## 2026-12-20
- DRAIN1 drain-off result (docs/proto/runoff/drain_eval.md, PREREG_DRAIN1.md): not adopted. Every rate lowers the 3 % rate with written records: 23.9 % (6 mm/h), 23.6 % (12), 23.7 % (18) against 26.8 % deployed, and red-line hits fall. Same under the new adoption rule. Fits the depth finding: the model is already short of water.
- Design-storm ladder (LADDER1): the 10- and 100-year tiles rerun on the ladder's commit match the older runs exactly. The one remaining break (2 of 52 roads, Route 62 Berlin, 2 -> 10 years) is a 30-minute spike in the 2-year run; every step from 10 years up has none. The ladder and the 10/100-year road lists are final under PREREG_LADDER1.
- District shadow runs now start 12 h early on observed radar rain and keep snow out of the water, as the live forecast (forecast_d3.slurm defaults SPINUP=12 PHASE=1). Test on the 15 Dec 00Z cycle passed all four checks written first (docs/proto/forecast/spinup/RESULT.md): all 7 start-up roads dropped out, the real hot spots stayed, solve time up at most 13 %. Likely closures for that cycle 12 -> 5.
- CAL1 written before any run (docs/proto/calib/PREREG_CAL1.md): soak-in and water settings tuned together with Ax on 30 open storms, then tested once on the 23 held-out storms under the new adoption rule; the 38 locked storms stay untouched.
- Week outlook: NBM is now read only from its 01/07/13/19Z cycles (proto/outlook.py). The other cycles repeat the last long-range forecast byte for byte past about day 3 (checked: the 24 Dec 12-18Z rain message is identical in the 01Z-06Z cycles of 20 Dec), so the outlook labelled old numbers as a new run. Days 0-1 may now come from a cycle up to 6 h older; the live flood forecast uses HRRR and is unchanged.
- Forecast scheduling: the keeper no longer restarts forecast.yml when the newest HRRR cycle is already published (keeper.yml). The forecast's own skip only covered scheduled runs, and the keeper's manual starts bypassed it, so each quiet cycle ran 4-5 times and a cycle's published numbers could change hours later. A failed cycle is still restarted after 60 minutes. Scheduling only; no model change.
- 24 Dec forward test, Amendment 1 (dec2026_24/PREREG.md), before any forecast covers the storm: the plain-score road list (d) is frozen (STATIC_TOP3.csv, proto/prospective_static_list.py, 1,353 of 45,099 segments); the storm is tagged by type and never pooled into the headline; gauges are the main physical read; the expectation that a low-water model may stay quiet is written down.
- Design-storm ladder (LADDER1, docs/proto/design/LADDER1.md): all 130 ladder tiles plus the 52 10/100-year tiles are in. The merge now takes each road from one fixed home tile for every return period (proto/design_rank.py); before, a dry tile could swap in a shallower reading, which made rarer storms look safer on a few roads. With it, roads at the red line rise 52, 692, 1,342, 1,857, 2,364, 2,907, 3,551 from the 2- to the 500-year storm, and every step from 10 years up has 0 roads that drop off. The 2-to-10-year step still has 2 of 52 (Route 62, Berlin), over the 2 % limit; the 10- and 100-year tiles ran on an older commit, so they are queued again on the ladder's commit (plan design_v1b) before the ladder is shared.
- Open storms: the Feb 2026 rerun (ev20260224w2) did not crash; the snow filter (LF_PHASE) counted 100 % of its precipitation as frozen (2 m temperature down to -6.2 C), left 0 mm of rain, and the run refused to model a dry storm. It stays out of the open-storm scores as a snow event.
- Adoption rule changed (docs/proto/scoring/MEASURE.md, written before any rescore): the 3 % rate on storms not used for tuning decides; the red-line count vetoes only when the loss is clearly large (3 or more sites and a third or more); new parts are tuned together with the existing settings on tuning storms, then scored once on unseen storms. Written after GA3's results were seen, which is recorded there.
- Soak-in GA3 not adopted (docs/proto/runoff/ga3_g5.md, rule PREREG_GA3 G5): on the 67 open storms with both arms, Green-Ampt with the 0.997 red-line cut-off keeps 0 of the 2 official red-line hits the deployed model has (ev20150531, ev20150929), and the 2 storms missing an arm can add at most 1 (g5_eval.py now says not adopted when missing storms cannot close the gap). Beside, not deciding: 3 % rate on official open-storm labels 33.3 % vs 28.2 % (13 vs 11 of 39), red-line flags 88 vs 134. Live model unchanged; headline stays 26.8 %.
- HWM2010 (docs/proto/depth/HWM2010.md, PREREG_HWM2010.md): the March-April 2010 replay against 62 USGS high-water marks in District 3 (3 rows carry no surveyed elevation, -999 in the USGS file, and are left out; 2 sit in no tile). The model's water surface is low by 1.23 m on average (MAE 1.49 m, RMSE 1.78 m), low at 56 of 62 marks, within 0.5 m at 21 %; Nashua -2.14 m, Sudbury -1.05 m, Assabet -0.44 m. Same direction as DEPTH1. Nothing changed.
- District shadow runs on Turing start dry, unlike the live forecast (no 12 h radar spin-up, no snow filter). Test written first (docs/proto/forecast/SPINUP_D3.md) and queued on the 15 Dec 00Z cycle with no site output; forecast_d3.slurm gains SPINUP, PHASE and PUBLISH switches, off by default. The queue now also lets segpd_dump take SCORE_AUDIT, which the scorer check needed.

## 2026-12-18
- DEPTH1 split by drainage area (descriptive): at gauges draining under 100 km² the model's peak rise is 0.02 m against 0.34 m observed (13 of 15 pairs barely rise); at 300-1000 km² it matches (0.74 m both). The low-depth bias sits in small streams. No change made.
- Open storms, Amendment 2 reruns reported (docs/proto/events_open/RESULT_BASE.md): 6 of the 7 re-windowed storms scored, with 0 official sites and 16 crowd sites (red-line 0/16, 3 % rate 0/16; 4 red-line flags in 21,337 segments). The Feb 2026 rerun failed in the solver step; a diagnostic is queued. Headline unchanged at 26.8%.
- Scorer check (from the 17:45Z autopilot note): proto/lit/segpd_dump.py now also writes which road segments each flood report matched in the deployed held-out runs, the segments within 60 m with distances, and a fingerprint of the road geometry, so the one-site gap between the deployed scorer and the catalogue re-read (aug2026 written record X01) can be traced. On the catalogue geometry X01 sits 4.7 m from segment 22329 and 17.5 m from 22328 and matches both. Read only; queued on Turing.
- 24 Dec 2026 storm forward test written before any HRRR cycle covers it (docs/proto/prospective/dec2026_24/PREREG.md): the 14-15 Dec rules with their amendments built in, the report window tied to radar with no fixed cap, a static H x V x C top 3 % list beside the model's list, two label reads because of the holidays, and a rain-on-snow tag. Changes no setting.
- Week outlook, ECMWF ensemble: the fetch now reads ECMWF open data from the Google Cloud mirror first and the AWS bucket second (AWS has answered 503 SlowDown since 17 Dec, so the outlook had no ECMWF probabilities), backs off on 503/429, uses 3 threads, and retries a failed message once before dropping a run (proto/outlook.py). Test on the 18 Dec 00Z run: 19 windows read, 46 s. NBM rain, gate and town lists are untouched; the ECMWF 25/50 mm thresholds stay as they were and unscored.
- Woodwell Leominster side-by-side, part (a) (docs/proto/lit/WOODWELL.md): all five places Woodwell names have MFW roads in the top 3 % for the September 2023 storm; Commercial Road, which Woodwell says flooded in that storm, is MFW's 4th of 4,542 roads. DRAIN1 amended before any run: D5, red-line hits with written records may not fall below deployed.
- LIT1 and LIT2 scored on the deployed held-out runs (docs/proto/lit/LIT1.md, LIT2.md; rules written first in PREREG_LIT1.md and PREREG_LIT2.md). No change adopted. Closure depth: 30 cm stays (15 cm raises the red-line rate from 8.9 % to 18.7 % but flags 4.4 times as many roads; the 3 % rate cannot move). Match distance (reporting only): 17.9 % at the nearest road, 29.3 % at 30 m, 43.1 % at 150 m, with chance rising from 3.2 % to 21.0 %. Depth inside H×V×C classes: 30.9 % vs 27.6 % (+3.3 points, interval -1.4 to +8.9), below the 5-point bar. NBI bridge and culvert condition: static 29.3 % -> 30.9 % (interval -2.0 to +5.4), model unchanged. The pre-registered reproduction check was off by one site (aug2026 written record X01; see the note at the top of LIT1.md), so comparisons use the re-read model (34/123).
- Turing queue: a big array that does not fit under the per-partition cap no longer blocks small jobs behind it on the same partition (the 2010 replay and drain-off smoke runs were waiting behind the 51-task design array).
- Measured depths for District 3 collected (DEPTH1 note): USGS STN has no high-water marks inside District 3 (the 2010 marks are in southeast MA; live re-check queued); the labels give 24 road-depth statements over 8 storms (docs/proto/depth/road_depths_d3.csv, rules of proto/depth_obs.py unchanged; the earlier readout found the model low on 22 of 24); USGS gauge records for the 69 open storms are fetched by workflow depth_obs.yml (proto/depth_gauges_fetch.py) and the kept runs re-scored on Turing (kind gauge_rescore) for DEPTH1 tier B.
- Design storms set up (docs/proto/design/PREREG_DESIGN1.md, written before any run; Mo's ask, for Prof. Tao's prioritisation): NOAA Atlas 14 10-year and 100-year 24-hour storms from the repo's Atlas 14 grids, alternating-block hyetograph per cell (sim/colab/lf_design.py, w9 STORM design<T>yr24h), deployed settings, 26 overlapping 20 km tiles over District 3 (proto/design_plan.py, plan design_v1), Turing kind design_storm, merged into one road ranking per return period (proto/design_rank.py). Observed-storm runs are unchanged (the new rain source is used only for design<T>yr24h ids).
- DEPTH1, water-level accuracy (docs/proto/depth/DEPTH1.md, pre-registered in PREREG_DEPTH1.md; Mo's ask, Texas State style): deployed model vs USGS gauges, 40 gauge-storm pairs over 23 catalogue storms. Peak stage rise: MAE 0.36 m, RMSE 0.48 m, R² 0.64, NSE 0.34, KGE 0.46; the model rises 0.38 m on average where rivers rose 0.70 m, and shows no rise at 7 of 40 gauges that rose 0.3 m or more. Texas State poster (Ike, measured depths): MAE 0.48, RMSE 0.64, R² 0.65, NSE 0.57, KGE 0.76. Decides nothing; headline unchanged at 26.8%. USGS STN has no high-water marks inside District 3 (the 2010 marks are in southeast MA).
- Open storms, first report (docs/proto/events_open/RESULT_BASE.md, proto/events_open_report.py): 62 of the 69 open storms scored at the deployed settings. Official labels: 3% rate 11/40 = 27.5%, red-line 2/40; crowd labels: 3% rate 17/195 = 8.5%, red-line 0/195; red-line flags 0.04% of roads in the boxes. The other 7 are the Amendment 2 reruns, reported apart when collected. New proto/runoff/g5_eval.py scores the open-storm decision for a soak-in step (official labels only, as PREREG_OPEN1 section 2). Headline unchanged at 26.8%.
- Soak-in GA3 started (docs/proto/runoff/PREREG_GA3.md, written before any GA3 number; Mo agreed to tune soak-in, not drop it). Red-line cut-off from the 2 practice storms with a 10% margin: p_close >= 0.997 (107 practice flags, target 108). Held-out 23 rescored on Turing (ga3_cutoff, a second look) and the decision on the open storms: 69 Green-Ampt runs (plan open_ga3_v1, proto/runoff/ga3_open_plan.py) against their baseline runs. inlets_plan now lets a plan set SCORE_RULE_P. Deployed model unchanged; headline stays 26.8%.
- Dec 14-15 test, check 2: official reports collected (LSR 0, MassDOT 0; Storm Events not yet published), so checks 2, 6 and 13 give counts only.
- Green-Ampt soak-in GA2 result (docs/proto/runoff/ga2_eval.md): cut-off p_close >= 0.991 set on the 2 practice storms (118 flags vs 120 deployed). On the 23 held-out storms: 3% rate 29.6% (29/98) vs 23.5% deployed; with written records 34.1% (42/123) vs 26.8% (33/123); red-line hits 8 vs 6; roads flagged 0.20% vs 0.19%; no storm loses more than 1 site. Check 2 fails: 269 red-line flags vs cap 256 (1.05 x 244), though lift is 14.7 vs 10.1. Verdict per PREREG_GA2: not adopted, no shadow run. Deployed model unchanged; headline stays 26.8%.
- Dec 14-15 forward test, check 6: top 3% list written (docs/proto/archive/20261214_arc20261214/forecast/top3pct.csv, 316 roads = 0.70%; proto/top3pct_csv.py). No located official report yet, so no rate. RESULT_PRELIM updated.
- Open storms, Amendment 2 (docs/proto/events_open/PREREG_OPEN1.md): new 48 h rain windows found for the 7 storms whose first run had no rain (proto/events_open_a2.py; docs/proto/events_open/a2_windows*.json). All 7 have at least 10 mm District-max rain in the block, so none is dropped. They rerun on Turing as storms <id>w2 (plan proto/turing/plans/open_a2_v1.json, same labels and boxes, deployed settings) and are reported apart. No model change; the 3% headline is not touched.

- Green-Ampt soak-in, step GA2 started (docs/proto/runoff/PREREG_GA2.md). New Turing job `ga2_cutoff` (proto/runoff/ga2_cutoff.py) reads
  per-segment closure chance from the 25 GA1 runs, sets the closure cut-off on the two development storms only (target: the deployed
  model's 120 development flags), and re-scores the Green-Ampt runs with it; proto/runoff/ga2_eval.py then runs checks 1-4 locally.
  `score_v2.py` gained `SCORE_RULE_P` (default 0.5, so every existing score is unchanged). No model or published figure changed.
- Live culvert check: the NWM reach flow is now scaled to each culvert by its own lidar drainage area, Q = Q_reach x min(1, A / TOT)
  (docs/proto/live/RESULT_CULVERT_AREA.md; the shadow ran through the 14-16 Dec storm). At the storm's NWM peak (16 Dec 01Z) the live
  "may overtop" list would have dropped from 11 culverts to 2 (Bacon St; Route 56, Leicester St); no report of an overtopped culvert came
  in. The low-flow rule stays (it now uses the scaled low flow, for barrel-record errors); the side-stream guess rule now applies only
  to culverts without an area. `nwm.json` keeps the unscaled list in `area_scaling`. The 3 % measure is not affected (live feed only).
- Radar nowcast: pysteps 2 (released 8 Dec) expects xarray input, so the Lucas-Kanade nowcast failed (`copy() got an unexpected keyword
  argument 'deep'`) and every nowcast since fell back to one uniform motion vector. The nowcast workflows now install `pysteps<2`.
- Dec 14-15 test, check 6: the first top 3 % list took 3 % of the 924 segments the run wrote (those that got water) instead of 3 % of the
  District's 45,099 segments. Fixed in proto/top3pct_dec2026.py before any report was scored against it; the list is re-made on Turing.

## 2026-12-17

- Turing no longer waits on a sign-in when it is Turing that stopped. On 16-17 Dec Turing stopped starting anyone's jobs (834 waiting,
  nodes reserved); our runner was fine and still queued. New: the runner writes `heartbeat.json` to `turing-queue` every tick (next tick
  queued?, our jobs, Turing's reservations; proto/turing/heartbeat.py); `turing_watch.yml` reads it hourly on GitHub and writes one
  plain line to `docs/site/data/turing_health.json` (running / WPI maintenance / Turing not starting jobs / runner down). A guard job
  (proto/turing/queue_guard.slurm, every 3 h) restarts the runner if it dies, and the runner starts the guard, so each restarts the other.
  Both start on the first tick after Turing resumes. No model or published figure changed.
- Dec 14-15 forward test, preliminary score (docs/proto/prospective/dec2026/RESULT_PRELIM.md): issue cycle 14 Dec 12Z forecast 0 likely
  and 1 possible closure; 24 h radar maximum 39.5 mm; no flood report yet from the scored sources, so counts only. No published figure
  and no model setting changed.

## 2026-12-15
- Soak-in (Green-Ampt) GA1 scored: not adopted. 3 % prediction rate 29.6 % (29/98) vs 23.5 % (23/98), the first change past the noise line,
  but the red line flags 3.7x as many roads (0.70 % vs 0.19 %) and two single-site storms lose their site. Ranking gain recorded; GA2
  (closure cut-off from development storms only) pre-registered. docs/proto/runoff/RESULT_GA1.md, PREREG_GA2.md.
- Leave-one-storm-out calibration LOSO1 scored: not adopted. 22/98 vs 23/98; 24 of 25 folds pick the same setting. Deployed runoff settings
  stay; SMAP stays data only. docs/proto/recal/RESULT_LOSO1.md.
- Measure context: static H x V x C and chance rescored on the MEASURE.md sites (proto/static_compare.py, STATIC_COMPARE.md). Static 31.6 %
  vs model 23.5 % (published), 29.3 % vs 26.8 % (with written records); chance 6.6 % / 7.2 %. Added beside the headline in MEASURE.md.
  Nothing on the live site changes.

## 2026-12-14
- **Real culvert sizes tested, not adopted (no model change).** Sizing 942 surveyed crossings to their NAACC barrels moved the 3 % rate from 23.5 % to 22.4 % on the 23 held-out storms, with 62 % more roads flagged at the red line (red-line rate 6.1 % -> 7.1 %). It fails both the main rule and the small-gain route. Stays opt-in. `docs/proto/culverts/RESULT_SIZED.md`.
- **Rescore with the recovered flood reports: 23.5 % -> 26.8 % at 3 % (within noise; model unchanged).** The same 23 held-out runs scored on the published labels (98 sites: 23.5 %, reproduced), plus 25 written-record sites (123 sites: 26.8 %, red-line 8.1 %), plus 19 city-call and crash sites (142 sites: 26.1 %). The change is under the ~5 point noise level. Running tests keep the published labels; from the next test the headline uses published + written records (baseline 26.8 %). Details: `docs/proto/audit/DATA_REASSESS.md`, `RESULT.md`.
- **Storm-drain maps: 11 more towns downloaded, no model change.** Public layers for Leominster, Ashland, Northborough, Mendon, Sturbridge, Webster, Westford, Pepperell, Dunstable and Worcester (catch basins only) are now in `data/drainage` (pipes_public.yml). With the earlier towns, 22 % of the model's road length is within 30 m of a mapped pipe and 21 % within 30 m of a mapped catch basin; 17 towns are at least half mapped. Worcester's pipes are not public, so the Worcester storm boxes sit at 0-22 % pipe coverage. The bar for wiring pipes into the model, set now before any pipe test, is 50 % of road length near a pipe in District 3 and in every held-out box; it is not met, so pipes stay out. Details: `docs/proto/drains/PIPE_COVERAGE.md`.
- Data reassessment (Mo: use every report we hold). `proto/labels_audit.py` placed the flood reports that the scored storms' label files
  did not use (NOAA / NWS reports, MEMA Sept 2023 town records, Worcester public-records calls, SeeClickFix 311, water-surface crashes):
  +36 written-record rows and +22 311/crash rows in the 23 held-out storm boxes (104 rows before). Opt-in for now (`SCORE_AUDIT=1/2`);
  the 3 % score old vs new is being run on Turing (`relabel_plan`) before the headline switches. `docs/proto/audit/DATA_REASSESS.md`.
- Turing queue: keeps itself running without a sign-in (Mo: yes, 14 Dec). The queue runner stopped on 13 Dec when Turing's per-user
  submit limit refused its self-resubmit. A Slurm cron (scrontab) watchdog was tried first and is not possible: scrontab is disabled on
  Turing ("scrontab is disabled on this cluster", install job 2781848). So the runner now never just ends when the limit is full: it
  tries 6 times at the start of each tick, and if all fail it keeps waiting and retrying every minute until about 40 minutes into its
  45-minute job, on every exit path. The watchdog script was tested once on Turing (runner present: nothing done; dry run with a missing
  runner: would resubmit). `proto/turing/queue_runner.slurm`, `proto/turing/watchdog.sh`, `proto/turing/install_watchdog.sh`.
- Scoring: one headline measure from now on (Mo: yes). Every model change and test is stated first as the **prediction rate at a 3 %
  road budget on the 23 held-out storms** (share of 98 report sites inside the model's top 3 % of roads; Chung & Fabbri 2003), with the
  red-line rate and the share of roads the rule flags beside it. Baseline 23.5 % (23/98); red-line 6.1 % (6/98). Changes under about
  5 points are reported as possible noise. Pass rules in the pre-registrations are unchanged. `docs/proto/scoring/MEASURE.md`.

## 2026-12-13
- Week outlook: a second model for an earlier heads-up. The Live tab's week strip now also reads the ECMWF ensemble (51 members): the
  chance of 24 h rain of 25 mm or more, and 50 mm or more, in each District 3 town, for days 1-10. It is information only: it never
  changes a day's level, verdict or the flood model. A day where ECMWF passes 50 % (25 mm+) or 10 % (50 mm+) while NBM is calm gets a
  note under it, and days 8-10 (beyond NBM) get one line. The flag levels are starting values, to be scored on the event database before
  they may do more. Checked live with `outlook_test.yml` (13 Dec 00z run: 19 windows read; Mon 14 Dec 56 % for 25 mm+, NBM 15 mm).
  `proto/outlook.py fetch_ecmwf`, `docs/proto/forecast/OUTLOOK.md` §6. Also starts recording the NWM 10-day river forecast at the
  crossings (`proto/archive_daily.py nwm_mr`), not shown until tested.
- District 3 test map on Turing: faster post-processing, same numbers. The CPU step after each forecast run read every 5-minute water
  grid two to four times, one after another (about 90 of its ~115 minutes; the 06Z run of 13 Dec took 1 h 36 min for this part). It now
  reads each grid once, on the job's 8 cores (`sim/colab/w9_lisflood.py post_snapshot_pass`, `LF_POST_WORKERS`), with a faster text
  parser that gives the same values, and keeps the culvert flows at the road crest between cycles instead of recomputing them
  (`sim/infra/culvert.py` memo, `CULVERT_QCACHE`; 740 s of the 19-min closure step). Outputs are identical by test (w9 selftest: frames,
  timing grids and crossing flows equal to the old loops with 1 and 3 workers; culvert selftest). Expected: the step drops from about
  1.5-2 h to about 20-30 min. The public map (GitHub boxes) is unchanged. `docs/proto/forecast/LATENCY_D3.md` fix 4, step 2.
- Forecast: no more "roads likely closed" from forecasts with almost no rain. When a forecast member never reached the rain-start
  threshold (1 mm), the model counted storm water from the first hour, so the start-up water already on the ground read as flooding.
  The 13 Dec 00Z District forecast showed 9 roads likely closed this way. Now such a member counts no storm water at all
  (`proto/forecast.py onset_frame`, `proto/prototype.py res_consistent_depth`). Checked on Turing against the 12 Dec 12Z, 18Z and 13 Dec 00Z
  forecasts (`docs/proto/turing/noonset_*/noonset.json`, `docs/proto/prospective/CHANGE_2026-12-13.md`): every flagging member had no
  rain start (0.0 to 0.8 mm); with the fix they give 0 closures, "likely" drops from 9 roads to 0, and members that did start raining are
  unchanged. The Dec 14-15 test (`docs/proto/prospective/dec2026/PREREG.md`) is not affected: it is a real storm with a rain start.

## 2026-12-12
- Culverts on the live map: no more "may overtop" from a bigger stream's flow. Two culverts (Allen Rd; State Rte 122, Northbridge) showed
  as over capacity on most hourly runs with no rain, because each was matched to a larger NHDPlus stream than its own. New checks move
  such culverts to `suspect` with the reason (`proto/live_feeds.py suspect_culverts`, `docs/proto/live/LIVE_FEEDS.md`): reach low flow
  ≥ 25 % of the crest capacity, or ≥ 30 m off the flowline while a culvert at most half as far on the same reach has ≥ 3× the capacity.
  Replayed on 843 earlier runs: the five always-on alarms drop out; the rest came on storm days.
- Segment split v2 on the other replays: the stretches from Turing (`finegrid` STEP=stretches) are in nine replay packs. Sept 2021
  District peak on Turing with v2: 329,458 residents lose timely access (hospital 54,590, fire 211,813, police 107,862; published v1,
  computed off Turing: 333,451), 10,068 cut off (v1: 12,209).
- Map look: the quiet map theme with violet rain is now the default (`?theme=classic` and `?rain=warm` keep the old look); the forecast
  rain bars follow the rain colour.
- Segment split v2 live (Mo: yes, after the test page): a closed road is cut only where it is under 30 cm or more of storm-added water at
  that moment (road points ≥ 30 cm, runs < 20 m apart joined, padded 5 m; `docs/proto/network/SEGSPLIT_PREREG_V2.md`); its dry pieces
  stay in the road network. The map draws exactly those stretches in red (`stretches.json` per replay pack) instead of the old 30 cm
  pieces; packs without the file keep the old pieces. `proto/cascade.py` uses v2 by default (`CASCADE_SPLIT=v1` for the old split).
  Sept 2023 District peak on Turing: 77,335 residents lose timely access (v1: 80,024), 2,645 cut off (v1: 4,159); red road length at the
  peak 0.9 km (old pieces 2.3 km). The forecast and the Turing shadow run write the stretches each cycle; the other replays get theirs
  from Turing (`finegrid` STEP=stretches).
- Sept 2023 District access figures corrected: the published 80,901 (split v1) was computed off Turing and was ~1 % high; on Turing, where
  the model runs, it is 80,024 (v1) and now 77,335 with v2 (`docs/proto/network/SPLIT_ACCESS_DIFF.md`). Cause: the two machines' projection
  libraries place road points ~21 cm apart, so some Census blocks attach to another road. Access figures are computed on Turing from now on.

## 2026-11-14
- C2 storm-drain sink on built-up road cells (25 mm/h): held-out test on 23 storms, **not adopted** (`docs/proto/drains/C2_ROADS.md`). Live forecast unchanged.
- 13 Nov storm results: `docs/proto/prospective/storm_2026-11-13_results.md` (forecast and radar replay both 0 closures; HRRR ~35 % low).

## 2026-11-13
- Precipitation phase (snow kept out of the water) on in the live forecast as an artifact fix (`docs/proto/prospective/PHASE_LIVE.md`).
- Forecast: non-issue members skip the per-frame images (speed).

## 2026-11-12
- Road list ordered by pi in the forecast (`docs/proto/scoring/PI_RANK_v3.md`).
- What-if blocked culverts v2: not adopted; the culvert switch is labelled "not reliable yet" (`docs/proto/whatif/BLOCKED_V2.md`).
- Held-out calibration of the chance of flooding: not adopted (pooled 0.56 vs 0.67 needed); site keeps "k of 8" (`docs/proto/latent/PI_HELDOUT.md`).
- Model + stream crossing ranking: not adopted (`docs/proto/scoring/CROSSING_v3.md`).
- Failure Issues now polled by the sentinel (`tools/health_issues.py`).

## 2026-11-11
- Model + traffic ranking: not adopted (`docs/proto/scoring/HYBRID_v3.md`).
- Phase 1 Leominster deep dive: 33 of 54 DPW damage sites missed, mostly edge washouts with ~2 cm modelled water (`docs/proto/phase1/LEOMINSTER_MISSES.md`).
- Held-out calibration of the chance of flooding pre-registered (`docs/proto/latent/PREREG_PI_HELDOUT.md`); code ready, Turing job waiting.
- apt retries in the live workflows after a runner DNS failure broke two forecast runs.
- Golden-storm regression test in CI (`golden.yml`, `docs/proto/GOLDEN.md`); first reference, repeat run identical.
- Container with pinned dependencies (`container/`), golden storm passes inside it; published to ghcr.io/horus331/mass-flood-watch.
- Keeper also re-runs the sentinel when GitHub's schedule is late.
- Sentinel: QUIET / WATCH / ACTIVE every ~10 min, `/status/` page, auto Issues on failing live workflows (`docs/proto/live/SENTINEL.md`).
- Benchmark v3 against six named baselines (`docs/proto/scoring/BENCHMARK_v3.md`): on 81 District 4–6 storms the model beats all, every
  difference significant; on District 3 the static H×V×C score ranks ahead (reports there favour busy roads).
- ADR-001..004, RUNBOOK, CHANGELOG started.

## 2026-11-10
- Evaluation protocol v3 pre-registered (`docs/proto/PROTOCOL_v3.md`), amendment 1 on 11 Nov.
- Rain percentile test: live 20 km / 90th percentile kept (`docs/proto/forecast/BOX_PERCENTILE.md`).
- NWS flash-flood warning polygons fetched for 107 storms (`docs/proto/baselines/`).

## 2026-11-09
- Radar nowcast blended into the first forecast hours of the issue cycle (`docs/proto/forecast/NOWCAST_WINDOWS.md`).
- Calibrated chance-of-flooding text hidden until held-out calibration is proven (`docs/proto/latent/LIVE_PI.md`).
- 5-minute frames everywhere; GPU jobs split into GPU solve + CPU post.

## 2026-11-05
- Terrain fix T2 and closure depth from the rain onset live (`docs/proto/prospective/CHANGE_2026-11-05.md`).

## 13 Nov 2026 — What-if: blocked culverts fixed (version 3, adopted)
- The blocked-culvert switch closed fewer roads than the open one because stream water standing in the notch cut through the road was
  read as water on the road (diagnostic `docs/proto/whatif/diag_*.json`: 27 of 27 open-only closures). Read against the lidar road
  surface in both runs, blocking closes more roads near culverts in 12 of 12 scenario pairs and raises the pool behind them in 12 of 12
  (pre-registered, `docs/proto/whatif/PREREG_BLOCKED_V3.md` → `BLOCKED_V3.md`). The explorer's "not reliable yet" label is removed and it
  shows the version-3 numbers per scenario. The live forecast is unchanged.

## 13 Nov 2026 — Forecast gate: trigger without a box (fixed)
- The 00Z cycle of 13 Nov fired the trigger (Uxbridge 6 h ≈ 25.0 mm) but chose no flood-model box, so no flood run happened and the
  outlook said "Flood model run failed" for Thu–Sat. Cause: the town test compared the value rounded to 0.1 mm with 25 mm, the box score
  used the unrounded value (just under 25). Now both use the unrounded value, and a fired trigger always gets at least one box (the
  wettest point inside District 3), marked `fallback`.

## 13 Nov 2026 — Forecast about an hour faster
- The "road closures" step spent ~63 of its ~64 min in `proto/resilience.py`'s all-pairs network efficiency curve, which the forecast
  never publishes. The issue member now runs `resilience.py --no-eff` (risk_segments.json byte-identical on the Sept 2023 Leominster run,
  4.5 min → 16 s there); the other 7 members skip resilience and risk (their outputs were never read).

## 13 Nov 2026 — LISFLOOD-FP source cached
- The 08:29Z forecast run failed because one member could not reach Zenodo (the LISFLOOD-FP 8.2 source; non-JSON answers for 3 min:
  rate limit or outage). The source zip is now kept in the Actions cache with its md5 and used without any Zenodo call when present.
- 2026-12-18: DEPTH1 tier B: on the open storms (57 storms, 76 gauge peaks) the deployed model's river rise is off by 0.25 m on average, again too low (0.22 m modelled vs 0.34 m observed); R2 0.15, NSE -0.02, KGE 0.22. Tier A stays the 40 catalogue peaks (MAE 0.36 m). docs/proto/depth/DEPTH1.md. Also queued HWM2010 (the March 2010 storms replayed with Stage IV rain against the 67 District 3 high-water marks, docs/proto/depth/PREREG_HWM2010.md).
- 2026-12-18: Added the USGS Open-File Report 2010-1315 high-water marks (March-April 2010 flood): 67 of 433 marks are inside District 3 (Sudbury 33, Nashua 16, Assabet 13, Charles 3, Otter 2). This corrects the earlier note that District 3 has no high-water marks; the USGS STN service simply doesn't hold these. docs/proto/depth/ofr2010_d3.csv.
- 2026-12-18: Soak-in GA3 (cut-off 0.997, set on practice storms only) passed checks 1-4 on the 23 held-out storms: 3% rate 34.1% (42/123) vs 26.8% deployed, red-line 11/123 (8.9%) vs 10, roads flagged 0.17% vs 0.19%. Not live yet: the open-storm check G5 and a shadow run come first (docs/proto/runoff/ga3_eval.md).
