# Autopilot log

The hourly autopilot routine runs read-only (from 12 Dec 2026, 10:43 AM ET). It posts an "Autopilot hand-off" to the Mass Flood Watch
task; the task's thread saves it here, updates BACKLOG.md and CLAIMS.md, and carries out its plan under its pre-registered checks.
Hand-offs are plans to check, not orders. Entries are in the thread's words, newest last.

## 12 Dec 2026, 15:45Z run (saved 16:35Z)
- Live feeds quiet. The 12Z forecast flags 0 segments. Ground (ground.json): dry, P5 2.9 mm, not frozen (CFGI 0), NWM top-40 cm soil
  at the 46th percentile.
- NWS Boston zone forecast (7:01 AM EST, southern Worcester County), as the routine read it: rain Monday 14 Dec (90%) and Monday night
  (near 100%), rain likely Tuesday 15 Dec, highs in the 60s; no flood watch yet, no amounts.
- Advisor read (Dec 1 minutes): an ongoing pre-storm "clock" of conditions (recent rain, frozen ground, groundwater) was asked for.
  ground_state.py gives it as context, but the dormant-season wetness classes and the frozen-ground index have never been scored,
  because the storm catalogue is June to September only.
- Plan saved: Dec 14-15 first cold-season prospective test (docs/proto/prospective/dec2026/PREREG.md).
- Small fix done by the thread: model_tree resolver now reads the `|| 'X'` default of matrix expressions in forecast.yml; `build` and
  `check` pass (51 parameters match, 0 differ) and the rebuilt tree.json is identical to the hand-edited one.

## 13 Dec 2026, 09:44Z run (saved 10:00Z)
- Live quiet: sentinel QUIET at 08:45Z, no NWS alerts, 0 mm on radar. Ground dry (AMC I, P5 2.9 mm, CFGI 0). The 00Z HRRR starts rain
  about 18Z Mon 14 Dec, District max 8.1 mm by 15 Dec 00Z; below the gate. Live forecast 0 segments.
- Archive health (01:29Z): yesterday incomplete, the 12 Dec 18Z IFS and AIFS files missing (probably not published yet at 01:29Z). The
  thread dispatched archive_daily at 09:58Z (the 03:20Z and 09:35Z scheduled slots had not run).
- Inflow test (06:17Z): not adopted, as recorded.
- New failure: the 13 Dec 00Z District shadow run reported 9 "likely" closures with almost no rain; closures per frame peak at frame 1
  and fall, so start-up water. The thread confirmed the mechanism in the code (onset_frame returns 0 when the onset is never reached)
  and wrote the change and its checks: docs/proto/prospective/CHANGE_2026-12-13.md. Read-only re-score queued (noonset_check_1);
  the code change stays off main until checks 1 to 3 pass.
- New backlog item: a local rain onset (segment's own HRRR cell or within 5 km) against the District-mean onset.

## Lost hand-offs, 13 Dec 2026 (10:44Z, 11:45Z, 12:44Z, 13:45Z runs)
- These four were posted to the channel and never reached the thread; they are not in the channel timeline either, so their text is
  lost. Per the 15:44Z run they covered: sentinel QUIET to WATCH, a backlog item and plan (10:44Z, 11:45Z), the local rain onset item
  (12:44Z), and the crossings item plus two backlog edits (13:45Z). The crossings and local-onset items stay unclaimed in BACKLOG.md.
  From the 15:44Z run on, hand-offs come straight to the task.

## 13 Dec 2026, 15:44Z run (saved 15:55Z)
- Live: 0.0 mm in District 3 over the past 48 h (MRMS). HRRR 06Z: District mean 22 mm in the next 48 h, peak 14 mm/h around 02-05Z
  Tue 15 Dec. The gate fired on the 06Z cycle (Sturbridge, Southbridge, Charlton, Dudley, Spencer; max 6 h 26-29 mm, window 00-06Z
  15 Dec); storm archived as arc20261214. 20 m ensemble: 0 of 8 members close a road. District run: 0 likely, 2 possible. Ground dry.
  Not a significant storm on these numbers. NWS pages are blocked from the routine; alerts read from the repo feeds only.
- 06Z cycle reached the ledger at 12:06Z (6.1 h after issue).
- Archive health (11:16Z): yesterday complete, 44 of 44 days, nothing missing in 14 days.
- Turing queue silent since 13:00Z; Mo was told at 15:11Z. The Dec 14-15 test is scored on the GitHub side; Turing is needed only for
  check 5 (a replay if a miss is found).
- Advisor-notes read is due (last saved 12 Dec 15:45Z); the next run takes it.
- Proposed PREREG amendment (secondary re-score from the rain-onset frame): not made. The routine's premise is out of date: the
  start-up water fix already passed its checks on the 12 Dec 12Z, 18Z and 13 Dec 00Z cycles and has been live since 13 Dec ~10:50Z
  (main 05bab387b, CHANGELOG 2026-12-13, CHANGE_2026-12-13.md "Result"), before the storm and before the issue cycle. CHANGE_2026-12-13.md
  check 3 shows members that reach the rain onset are unchanged, so the forward test is scored as pre-registered.

## 13 Dec 2026, 16:44Z run (saved 18:55Z)
- Live: sentinel WATCH (06Z forecast gate), radar 0.0 mm for 48 h, no NWS alerts in the repo feeds. HRRR 06Z: District mean 22.1 mm
  over 48 h, peak 14.1 mm/h, rain start about 18Z Mon 14 Dec. Not significant.
- 12Z cycle not yet on the ledger at 16:44Z (06Z took 6.1 h).
- Proposed: a ranking check for the Dec 14-15 PREREG (ranking beside its chance baseline, apart from the yes/no alert), and a plan for
  the local rain onset item (per-segment onset from the segment's own rain cell, behind a flag, live only after the Dec 14-15 scoring).

## 13 Dec 2026, 17:44Z run (saved 18:55Z)
- Live: radar 0.0 mm, no NWS alerts, sentinel raw state QUIET (WATCH held). 12Z HRRR: District max 6 h 20.4 mm, max 24 h 29.4 mm,
  mean 17.9 mm, peak 23Z Mon to 05Z Tue; gate did not fire; both boxes 0 likely, 0 possible. The live headline matches the data.
- Proposed: a spatial hold-out of the crossings damage ranking on the Sept 2023 District run, and a pre-storm watch list variant.

## 13 Dec 2026, 18:45Z run (saved 18:55Z)
- Live quiet: sentinel QUIET since 17:59Z, no NWS alerts, radar 0.0 mm, 48 h District mean 0.0 mm; all FLASH ratios 0.0.
- 12Z HRRR: District mean 22 mm over 48 h, peak 13.4 mm/h; gate false on 12Z, 0 segments. Storm stays archived as arc20261214 from
  the 06Z fire. Frames 13-18Z on 15 Dec missing (42 of 48 h). Not significant.
- Archive health (17:55Z): complete, 44 of 44 days. Turing queue still stopped since 13:00Z.

## Thread actions (18:55Z)
- Ranking check added as PREREG Amendment 1 (check 6) before any rain. Segments only; the crossings watch list waits for a fixed
  slope cap.
- Local onset and crossings hold-out: recorded, not claimed. They wait behind culverts, soak-in and calibration, and behind Turing.

## 13 Dec 2026, 19:44Z to 23:45Z runs (saved 14 Dec ~01:05Z)
- 19:44Z: live quiet (sentinel QUIET since 17:59Z, radar 0.0 mm, all feeds ok). Read-only finding on the held-out 23 storms: the
  wetter-ground run adds report sites in 5 storms, and measured soil wetness does not separate them (AUC 0.50); sep2022, the driest
  storm, still gained one. Proposed: SMAP data only; a read-only site table; a PREREG line on ground at the issue cycle; and softer viewer
  wording for "closes only if the ground is wet" (text only, not done: waits until after the Dec 14-15 test).
- 20:44Z: the 18Z HRRR was on AWS but not yet published; the routine's own read showed it much wetter than 12Z (District mean 31.5 mm,
  max 24 h 47.8 mm, max 6 h 31.3 mm near Webster/Dudley ending 06Z Tue). Proposed a PREREG note on rain by cycle.
- 21:44Z: still quiet; 18Z still unpublished. Proposed a SMAP start-state plan (conflicts with 19:44Z).
- 22:44Z: settled SMAP in favour of 19:44Z; LOSO1 already pre-registered; NOAA files hold no second District 3 crossing-damage storm.
  Proposed a forward crossing-damage label ledger from the MassDOT events log (Actions, no Turing).
- 23:45Z: found the work-zones feed skipped since 13 Dec 10:07Z: the keeper dispatches live_feeds.yml with an input default that leaves
  workzones out, while the feed kept reading "ok".

## 14 Dec 2026, 00:45Z run (saved ~01:05Z)
- Sentinel QUIET to WATCH at 00:35Z on the 18Z gate. Radar max 0.3 mm/h. No NWS alerts in the feeds.
- 18Z HRRR on the ledger at 00:18Z (6.3 h after issue). District max 6 h 30.6 mm (12Z 20.4), max 24 h 45.3 mm (12Z 29.4), mean total
  32.1 mm; heaviest 6 h 00-06Z Tue 15 Dec near Westborough/Grafton. 25 towns over the gate (06Z: 5); 4 boxes. Ensemble: 0 likely,
  0 possible in all 4 boxes. Ground dry. Not significant on these numbers.

## Thread actions (~01:05Z)
- Work-zones feed: `workzones` added to the live_feeds.yml dispatch default. Check on the next keeper run: workzones.last_attempt equals
  that run's time. live_feeds selftest passes. The "stale after 3 h" status idea is not done.
- Dec 14-15 PREREG Amendment 2 (lines 7-9, descriptive): rain by cycle, per-member max probability and max 6 h rain, ground at the issue
  cycle. Committed before any rain.
- BACKLOG: LOSO1 pointer, SMAP evidence (data only), crossings blocker (a) rewritten. Crossing-damage ledger, wet-site table and local
  onset recorded, not claimed (they wait behind culverts, soak-in, calibration and Turing).
- Turing queue still stopped since 13 Dec 13:00Z. Mo told again (the wetter 18Z forecast makes a restart before Monday afternoon worth it,
  so a District run can use the newer rain).

## 14 Dec 2026, 01:44Z to 07:45Z runs (saved ~08:00Z)
- Light rain overnight, about 16 h before the forecast start: MRMS 1 h District max 1.7 mm (02:05Z), 3 h max 2.0 mm, then 0.0 from
  about 05Z. No NWS alerts in the repo feeds; sentinel WATCH since 00:35Z. Not significant.
- Work-zones fix confirmed on every keeper run since 00:50Z.
- Archive health (01:38Z): 13 Dec 18Z ECMWF IFS and AIFS not yet published at run time (6 of 8); the routine judged it a timing
  artifact. The thread dispatched archive_daily at ~07:55Z, and health now marks cycles under 10 h old as pending.
- 00Z HRRR (on the ledger 06:16Z): District max 6 h 32.7 mm, max 24 h 54.3 mm, mean 26.7 mm; a second burst on Tue afternoon
  (heaviest 6 h 16-22Z Tue near Sturbridge and Spencer). 9 towns over the gate. Ensemble: 1 likely (East Park Terrace, Worcester,
  2 of 8, p 0.89), 1 possible (Spencer, 1 of 8), both in box b2. East Park Terrace first reaches 30 cm about 4 minutes after the valid
  window ends; it is the known Worcester suspect (closed in earlier storms and replays, never reported; 311 shows street-flooding
  reports nearby but none at this sag).
- Ideas from the routines' read of the advisor notes (recorded in BACKLOG without names): a list of critical locations before each
  storm checked after it; the chance baseline beside every ranking number; validation before anything else; parametric runs framed as
  inspection priorities; the rail-embankment miss at Hamilton St.
- Wet-ground gains (03:45Z, read-only): mostly from flagging 51 % more segments, not skill; SMAP stays data only.

## Thread actions (~08:00Z)
- Dec 14-15 PREREG Amendment 3 committed 07:48Z, before radar showed more than 2 mm: windows, storm period (both bursts), East Park
  Terrace scored separately (150 m), and CRITICAL.csv (2 model segments + 12 MassDOT repeat sites in gate towns; top 3 % to follow).
- archive_daily health: pending vs missing (10 h rule); test reproduces 01:38Z as pending.
- BACKLOG: curbs item updated, SMAP item closed with the 03:45Z finding, slope-cap plan pointer, six recorded items.
- Not done: the police response-time doc fix (in a folder the thread does not edit); live headline wording (waits until after scoring).
- Turing queue still stopped since 13 Dec 13:00Z; Mo told 13 Dec 15:11Z and 14 Dec 00:49Z.

## 14 Dec 2026, 21:45Z run (saved ~21:55Z)
- Light rain (radar peak ~6 mm/h, flash-flood ratios <= 0.15, sentinel WATCH): not significant yet.
- 18Z District run: 1 of 8 members finished, so "0 likely, 9 possible" is not a result (likely needs 2 of 8). Not to be quoted as one
  until all 8 finish.
- Start-up pulses (frames 1-3) are held out by onset (frame 12) and rise(). Check done by the thread: all 9 "possible" segments'
  30 cm intervals end at frame 34 or later (Route 9 Framingham 22-40, Salem End Rd 29-34, Route 117 Lancaster 120-312, the other 5
  run to the last frame). Raw-P map colouring can still show the pulses red: display only.
- Filling-without-draining idea recorded in BACKLOG (Worcester sags item): 5 of the 9 possibles are still rising at the last frame.
- NWM culvert feed 19Z: 6 crossings over capacity, top W Princeton Rd at ratio 1.98, peak 04Z Tue (descriptive; CRITICAL.csv frozen).
  NWPS cross-check units are right (ft3/s to m3/s).
- Advisor notes and literature not re-read this run (read earlier today).

## 14 Dec 22:45Z to 15 Dec 08:44Z runs (saved 15 Dec ~09:40Z, one block; hand-offs 22:45Z, 23:45Z, 00:45Z, 01:44Z, 02:45Z, 04:44Z, 05:45Z, 06:45Z, 07:45Z, 08:44Z)
- **Soak-in GA1 (22:45Z):** all 28 runs back 22:11Z. Not adopted (G1, G4 pass; G2, G3 fail): 3 % rate 29.6 % (29/98) vs 23.5 % (23/98),
  red-line 14/98 vs 6/98, roads flagged 0.70 % vs 0.19 % (891 vs 244), lift 8.1 vs 10.1, gauge error 0.285 vs 0.368 m. Re-run by the
  thread 15 Dec: same numbers. RESULT_GA1.md. Follow-up GA2 (cut-off from development storms only) pre-registered in PREREG_GA2.md;
  02:45Z: needs one collect job for per-segment p, since the run folders keep hits only at fixed budgets.
- **Calibration LOSO1 (23:45Z):** all 200 runs back 23:35Z. Not adopted: A1 22/98 vs 23/98, A2 fails (aug2020b -1, sep2018w -2,
  sep2021 -1), A3 passes (cn80_i38, 57 flagged vs 244). 24 of 25 folds pick 0.80 / 3.8. All 9 settings give 21-24 of 98 at 3 %.
  RESULT_LOSO1.md. SMAP reopen condition not met; SMAP stays data only.
- **Dec 14-15 storm test:** main rain from ~23Z 14 Dec; radar 1 h peak 21.1 mm (23:35Z), one cell ~105 mm/h; flash-flood ratios <= 0.3
  all night; no NWS alerts in the repo feed (api.weather.gov unreachable from the autopilot); sentinel WATCH since 14 Dec 00:35Z. Not
  significant. Rivers all below action stage: French at Webster peaked 5.57 ft at 04Z; North Nashua at Fitchburg peaked 3.54 ft 05:30Z;
  Leominster 4.02 ft and Blackstone at Millbury 3.57 ft still rising at 07Z; Blackstone at Woonsocket forecast peak 00Z Wed (3.4 ft).
  Keep the gauge record through Wednesday. Ware near Barre (3.18 ft for 23 h) and East Branch Tully (3.32 ft) read flat: mark "flat",
  not "no rise", in the check 3 table. No located report under check 2 yet (LSR, Storm Events, MassDOT log).
- **18Z 14 Dec District forecast (00:45Z, all 8 members):** likely Ash Street Clinton 25330 (8/8, peak 1.26 m) and 25331 (4/8), East Park
  Terrace Worcester 24147 (6/8); possible Shrewsbury Street Worcester 45262, Pine Grove Ave Bellingham 24879. Pre-run note (descriptive,
  PREREG unchanged): the likely three peak 16-18Z Wed, ~9 h after the rain, stay >= 30 cm for 31-39 h, and were also closed and unreported
  on 6 Nov, 26 Nov and 7 Dec. Ash Street is not in CRITICAL.csv: a named watch site only. Check MassDOT log, Clinton and Worcester 311 and
  local news for Ash Street and East Park Terrace, 06-24Z Tue.
- **00Z 15 Dec District shadow (05:45Z, all 8 members):** 12 likely, 12 possible; 18Z: 8 likely, 8 possible. About half of the 00Z likely
  are start-up water: Route 9 Framingham x2 (frames 22-40) and Salem End Rd (29-34) close at the same frames and depths in both cycles
  though the rain moved ~6 h; Route 62 Berlin, Little Tree Lane and Knight Rd Framingham close before rain-driven rise because rain
  reaches 1 mm in hour 0, so onset is frame 0. Net ~6 real likely. Score as pre-registered, plus a descriptive version without them,
  labelled not pre-registered.
- **00Z box forecast (06:45Z, all members):** 0 likely, 13 possible, each 1 of 8; 11 in one Worcester cluster (Green Island / Kelley Sq:
  Cambridge St, Parker, Dewey, MLK Jr Blvd, McGrath Blvd, Wellington, Murray, Hermon, Coolidge, Kinnicutt, Maybrook), 2 unnamed in
  Brimfield. 08:44Z: the Worcester cluster closes 07:45-10:49Z 16 Dec, 1-4 h after the forecast second burst (rain, not start-up);
  Cambridge St and MLK Jr Blvd stay >= 30 cm for 21-22 h (filling watch). Next to the Mill Brook conduit (T2 channel enforcement): score
  the cluster separately after the storm. Brimfield 554/555 first reach 30 cm after the 48 h window ends: second headline-window case.
- **Filling without draining:** 00:45Z step (b) by hand: Worcester catch basins 18 m from East Park Terrace and 8 m from Shrewsbury St
  (the model has no pipes, so these sags can only fill); no drainage data within 300 m of Ash St Clinton (positions approximate). 04:44Z
  step (a) on 00Z m0: 4 of 29 P >= 0.5 segments still rising in the last 3 dry hours (Route 117 Lancaster +8 cm, Oxford unnamed +5 cm, Ash
  St x2 +2 cm); Ash St rises 0 -> 23 cm in a 10 h lull and never falls: looks like a model artifact.
- **Culvert feed (descriptive, CRITICAL.csv frozen):** W Princeton Rd ratio 1.98 (19Z) -> 1.49 (23Z); 02Z: 3 over capacity, top Route 148
  N Brookfield Rd 1.30.
- **Nowcast:** pysteps still fails on every run ("copy() got an unexpected keyword argument 'deep'"; pysteps 2.x, unpinned). Fix waits until
  the storm is scored (no change during the test); archived nowcasts until then are phase-correlation.
- **SeeClickFix:** Auburn 10:34 ET and Marlborough 12:43 ET drainage items came before the rain: pre-storm, outside the hit window. A Sudbury
  road-repair item matched the flood keywords (SeeClickFix is not a scored source).
- **Measure context (07:45Z):** the 3 % headline was shown without the repo's own comparisons (static H x V x C 31.6 %, chance 6.6 % on the
  same 23 storms, HYBRID_v3). Rescored on the MEASURE.md site sets by the thread: STATIC_COMPARE.md.
- Advisor notes, literature, data scouting: done 14 Dec, not repeated overnight.

## 15 Dec 09:45Z to 20:44Z runs (saved ~20:55Z, one block; 12 hand-offs, one per hour)
- **Weather:** a light second round 09-12Z that the 06Z HRRR missed (District mean 0.69 mm/h at 09:42Z vs 0.14 mm forecast for 09-11Z):
  log as a forecast miss beside the storm, not in the PREREG. Dry from ~12:45Z; a short shower ~19:52Z (radar 1 h max 11.5 mm, ratio 0.25)
  put the sentinel on WATCH 19:56Z, QUIET again from 20:11Z. No NWS alerts in the repo feed all day.
- **12Z HRRR:** no District 3 town over the gate (6 h max 16.3 mm Dunstable, 24 h max 34.9 mm); the second burst's core moved west of
  District 3. 06Z and 12Z cycles ran forced. Box: 06Z 0 likely / 0 possible (1 may close), 12Z 0 / 0. District shadow: 06Z 0 likely /
  9 possible; 12Z 12 likely / 12 possible, but the two newest members flag only Ash Street Clinton x2; the rest come from older, wetter
  members. Log "likely in the newest 4 members" beside the 2-of-8 count, labelled not pre-registered. Cycle table for the result:
  18Z, 00Z, 06Z, 12Z (12Z town gate recomputed locally by the autopilot, matched the site's 06Z numbers exactly).
- **Start-up water:** the same Framingham/Berlin segments close at the same frames in 18Z, 00Z and 06Z though the issue time moved; 12Z
  member 0 has ~40 of 44 P >= 0.5 segments closing in the first ~10 h, before rain. The onset rule kept them out of the headline count,
  but the map colours them red. Water Street Clinton 45406 reaches 30 cm at 0.1 h and stays 30 h: confirm the onset rule excludes it.
  **Likely cause, checked by the thread:** proto/turing/forecast_d3.slurm never sets LF_SPINUP_H, while forecast.yml sets 12 (since 8 Nov),
  so the District runs start cold at the cycle time although the slurm comment says the settings match.
- **Ash Street Clinton 25330/25331:** closes in every cycle (8/8 at 12Z), rises from ~23-27 h to a flat 1.33 m and never falls; worst hour of
  rain 7 mm. Looks like a closed hollow in the ground model filling to its spill level. No NAACC crossing within 400 m, no Clinton layer in
  data/drainage. Route 117 Lancaster: NAACC 230 m and 354 m away. Oxford unnamed: none within 400 m. NHD and OSM lookups blocked for the
  autopilot. A SeeClickFix "Drainage & Stormwater" item in Oxford at 12:41 ET (light rain): note beside the Oxford segment (not scored).
- **Forecast history wiped (13:03Z):** forced cycles get no evidence, so cmd_history found no storm and wrote an empty history; the Forecast
  tab lost the 13 Dec 06Z to 15 Dec 00Z cycles. Confirmed by the thread (forecast_history.json storm null at 12Z). Display only.
- **Gauges (check 3), all below action stage:** Blackstone rising downstream all day (Rt 122 Uxbridge 9.48 ft, 922 cfs at 17Z; Woonsocket
  4.07 ft at 20Z, NWS peak forecast raised to 4.7 ft at 06Z Wed, action 8.0); French at Webster 5.78 ft and rising at 20Z; North Nashua
  peaked 4.13 ft (Leominster, 08Z); Millbury peaked 3.62 ft (07:30Z). Stuck, not flat: Ware near Barre and East Branch Tully held the same
  reading to the hundredth ~14 Dec 17Z to 15 Dec 15Z, then jumped: mark "stuck, excluded", re-pull after Wednesday. Regulated (dam steps):
  Quinebaug below Westville Dam (4.19 -> 3.02 -> 4.55 ft, 174 -> 13.2 -> 318 cfs, 14-16Z; 141 % of a small reference), East Brimfield Dam
  tailwater (Fiskdale), West Hill Dam (West River near Uxbridge), Nashua at East Pepperell (step 2.11 -> 2.80 ft, outside District 3).
- **Culverts (NWM, descriptive, CRITICAL.csv frozen):** over capacity at times: Route 148 N Brookfield Rd 1.45, Sheehan Rd 1.16, Route 56
  Leicester St 1.03; later 4-5 exceedances (top ratio 3.4).
- **Nowcast:** pysteps still fails; at 09:38Z phase correlation also returned 0.0 km/h (rain held in place, level 1 for Franklin and
  Bellingham); earlier vectors 57-133 km/h, too fast.
- **Faster forecast:** box 06Z cycle ran twice (13:03Z 3053 s, 15:06Z 5426 s) because the scheduled gate resolves the latest complete cycle,
  not the expected one. Latency: 12Z box issued 5.7 h after cycle time, 06Z 7.1 h. Profile of 06Z m0 post (442 s): ~55 % recomputes
  terrain-only results (priority flood 81 s, profile rims 79 s), critical_depth bisection ~70 s, z_raw loaded twice (67 s).
- **Literature (10:45Z):** Annis, Badas & Mascaro 2026, Advances in Water Resources 209, 105223 (as cited by the autopilot, not yet read by
  the thread): LISFLOOD-FP at 1 m in Brooklyn; inlet sinks with depth-dependent removal (k ~0.226, inlet 0.4 m2) cut depth bias to RMSE
  0.05-0.13 m. Basis for the Inlets v2 backlog item. **Data scouting:** USGS Neponset 1 m DEM with inlets as sinks (method reference
  only, outside District 3); Clinton's MS4 annual report says its drain map is ~81 % complete (data candidate).
- Archive health: 46/46 days, yesterday complete.

## 15 Dec 21:45Z to 16 Dec 23:45Z runs (saved 17 Dec ~08:30Z, one block; 26 hand-offs, condensed: each run's opening and its bullet heads, in the autopilot's words)

- **15 Dec 21:45Z:** It's quiet and nothing needs Mo. No gauge on the feed is above 70 % of its action stage, the 18Z HRRR is under the gate, and the archive is complete. One new item came from the advisor notes: the forecast gate has never been checked on a cold-season storm.
  - 18Z District shadow run (published 21:38Z): 0 likely, 5 possible, 24 segments at P ≥ 0.5, solve 1963 s
  - Rain ahead (18Z HRRR): District 6 h max 15.8 mm (03-09Z Wed, near 42.70 N, 71.96 W), 24 h max 34.2 mm, mean total 14.5 mm
  - Ash Street Clinton 25330/25331: P 1.00 again
  - Cold start, fifth cycle: Route 62 Berlin, Amy Road Framingham, Barnes Hill Road Berlin, Route 85 and School Street Southborough, and Hudson Street Northborough all reach 30 cm at 0.1-0
- **15 Dec 22:45Z:** It's dry and quiet (radar 1 h max 0.2 mm at 21:44Z, rate max 1.3 mm/h, no NWS alerts, WPC rain outlook "none" days 1-5), so nothing needs Mo. Archive health is fine (46/46, yesterday complete). One new finding and one new backlog item.
  - 18Z box forecast (built 22:11Z): 0 likely, 0 possible in both boxes, all 8 members finished
  - Two forecasts disagree on tonight's rain: HRRR 18Z gives Ashburnham 34.6 mm in total, with 15.8 mm in 6 h (03-09Z 16 Dec)
  - ECMWF ensemble: still "no index" for 14 Dec 00Z through 15 Dec 12Z in the outlook's notes
  - Why: this storm has already had one burst the 06Z HRRR missed, and now HRRR and NBM differ by about 3x
- **15 Dec 23:44Z:** It's dry now (radar 1 h max 0.2 mm at 23:36Z, flash-flood ratio 0.15, rain and nowcast level 0), so nothing needs Mo. A light overnight round is forecast for the north of the District, under the gate. The 23:41Z "alert change" commit was the model's own culvert list changing, not an NWS alert.
  - 18Z HRRR: no town over the gate
  - 18Z District shadow run (8 of 8 finished 23:43Z): 9 likely, 15 possible
  - Only Ash Street Clinton 25330/25331 closes in all 8 members.: Route 9 Framingham 52428/52497 and Salem End Rd 46437 close in 3 of 8 (18Z, 06Z, 00Z), each closed for only 2.5-8.5 h
  - Ash St 18Z member: reaches 30 cm at 26.4 h (20:24Z Wed), peaks at 1.29 m at 47.2 h with a worst hour of 5 mm
- **16 Dec 00:45Z:** It's dry now (rain and nowcast level 0, no flagged towns, sentinel QUIET), so nothing needs Mo. One new finding: the onset rule did not stop start-up water from reaching the 18Z District headline.
  - 18Z District shadow, all 8 members (23:43Z): 9 likely and 15 possible
  - Where the 9 likely come from: Ash Street Clinton x2 (8 of 8, the known hollow that fills)
  - Route 9 and Salem End Road: in the 18Z member they reach 30 cm 1.8 to 2.4 h in (19:50 to 20:25Z)
  - Headline count: unlike at 12Z, the onset rule did not keep it out, so an arterial now sits in the likely list
- **16 Dec 01:45Z:** Light rain is starting in the north of the District (radar 1 h max 1.1 mm, nowcast level 1 for 29 towns, flash-flood ratio 0.1, no flagged towns), and nothing needs Mo. NWS could not be reached from the autopilot this hour (api.weather.gov refused); the repo feeds show no alert.
  - 18Z HRRR, tonight's round: under the gate
  - 18Z District shadow, where the flags sit (new, descriptive): all 26 segments at P >= 0.5 are in 6 towns in the southeast: Framingham 9, Berlin 6, Northborough 5, Clinton 2, Southborough 2 and Marlborough 2
  - Check to fix before the spin-up rerun (add to the checks already in BACKLOG): (5) on a rerun of the 18Z 15 Dec District cycle, P >= 0.5 segments that reach 30 cm within 1 h of issue drop from 11 to 2 or fewer
- **16 Dec 02:45Z:** It's light rain only (radar 1 h max 9.1 mm, District mean 0.4 mm, flash-flood ratio 0.25, rain and nowcast level 0, no flagged towns, sentinel QUIET), so nothing needs Mo. The 18Z box forecast shows 0 segments at P >= 0.5. One new finding is in the culvert feed. NWS alerts could not be checked from this run (api.weather.gov is blocked here).
  - 00Z NWM roughly doubled the over-capacity ratios: compared with 22Z
  - 10 of the 13 peaks fall exactly at 18Z, the last hour of the window.: So q_peak is where the window ends, not the true crest, and the real peak may come later
  - Log the ratio jump beside the Dec 14-15 storm: (00Z vs 22Z NWM cycle), so it can be compared with the gauges after Wednesday
  - HRRR 18Z (whole box, larger than District 3): two more light rounds, 03-10Z (hourly peak 19.6 mm/h at 05Z) and 14-23Z (peaks 4-9 mm/h), then dry from 17 Dec 04Z
- **16 Dec 03:44Z:** Light rain only, so nothing needs Mo. The radar 1 h max is 8.1 mm at 03:30Z. The flash-flood ratio is 0.35 at most, and peak unit streamflow is 1.3 against a threshold of 2.0. The NWS feed on the site shows no alerts (api.weather.gov is still blocked for the autopilot). The sentinel shows WATCH from 02:48Z only because of the 60-minute hold, and its raw state is QUIET.
  - Same cycle run twice again: the box forecast ran the 18Z cycle a second time (built 01:32Z, again 03:12Z, both 0 likely and 0 possible)
  - Rain gate: this run was forced (no town over the gate)
  - Box and Turing disagree on 18Z: the box run shows 0 closures, but the Turing District 3 shadow run at 23:43Z shows 9 likely and 15 possible
  - New report: SeeClickFix logged a blocked catch basin in Worcester at 21:33 ET on 15 Dec (42.302, -71.825), status Acknowledged, during light rain
- **16 Dec 04:45Z:** The 00Z HRRR now shows a real rain burst over District 3 on Wednesday afternoon, and it passes the flood-model gate without forcing for the first time since the 14-15 Dec storm. It's dry now, there's no flood risk tonight, and Mo doesn't need to act. The 5 AM brief can tell him.
  - 00Z gate (site status): trigger true, forced false, 22 towns over the gate
  - Checked locally on the District 3 box (not town maxima): the 01Z HRRR gives 22.6 mm in 6 h (13-19Z) and the 03Z gives 28.9 mm (15-21Z) with up to 54 mm by 21Z, so the newer cycles keep the burst
  - 00Z District shadow run: 0 likely, 12 possible (all from 1 of 8 members)
  - Do before the rain (~15Z): confirm that cmd_history / storm_archive opens a new storm for the 00Z unforced trigger, so that this burst counts as a prospective test, separate from arc20261
- **16 Dec 05:45Z:** Light rain is passing through the north of the District, and nothing needs Mo. The sentinel went to WATCH at 05:35Z only because radar 1 h max reached 12.5 mm. District mean is 0.81 mm, flash-flood ratio 0.25 at most, unit streamflow 1.3 against a threshold of 2.0, and the repo feed shows no NWS alerts. (api.weather.gov is blocked for the autopilot.)
  - NWM 03Z culverts (descriptive, CRITICAL.csv frozen): the ratios rose sharply for Wednesday afternoon
  - Site headline is behind: the sentinel still shows the 18Z issue ("No road closures expected", gate false)
- **16 Dec 06:45Z:** Moderate rain is passing over the east of the District, with no alerts and no flagged towns, so nothing needs Mo.
  - Now: the sentinel has been on WATCH since 05:35Z only because of the radar rule (1 h max 14.1 mm at 06:34Z)
  - Nowcast at 06:14Z: the wettest 0-2 h totals are Franklin 15.0 mm, Holliston 14.1, Medway 13.2, Ashland 12.3 and Framingham 9.9
- **16 Dec 07:45Z:** Light rain now (radar 1 h max 6.6 mm at 07:34Z, flash-flood ratio 0.3, no NWS alerts, no flagged towns), so nothing needs Mo. The 00Z District forecast finished at 07:33Z with 0 likely and 0 possible closures in all 4 boxes, even though up to 62 mm is forecast for Hubbardston today between 16Z and 22Z. One new bug: the storm archive folded today's rain into the Dec 14-15 storm, and the radar check window now stops at
  - What happened: at 07:33Z, storm_archive.py (MERGE_H = 12) joined the 00Z cycle to arc20261214
  - Second problem: the merge only checks time, not place
  - Plan (please save): (1) Data fix, deleting nothing: put arc20261214's evidence end back to 16 Dec 07:00Z and its window back to what it was before 07:33Z, using the commit before 7
  - Checks, set before running: replay cmd_archive on every gate in docs/proto/archive
- **16 Dec 08:45Z:** Light rain now (radar 1 h max 4.9 mm at 08:36Z, flash-flood ratio 0.35, unit streamflow 1.3 against 2.0, no NWS alerts in the repo feed). Nothing needs Mo. The main burst is still on for this afternoon: 00Z HRRR, 16-22Z, 6 h max 37 mm (Oakham, North Brookfield), 24 h max 62 mm (Hubbardston), 22 towns over the gate with no forcing.
- **16 Dec 09:45Z:** Light rain now (radar 1 h max 3.9 mm at 09:36Z), no NWS alerts in the repo feed, so nothing needs Mo. One new finding below needs fixing before the 14-15 Dec storm's radar run.
  - Finding: the 16 Dec 00Z cycle (Wednesday burst, max 6 h window 16-22Z) was archived into arc20261214 at 07:33Z and again at 09:38Z
  - Cause: proto/storm_archive.py merges when evidence windows overlap within MERGE_H = 12 h
  - PREREG is safe: Amendment 3 item 11 already limits the test to 14 Dec 12Z to 16 Dec 06Z (reports until 16 Dec 12Z at the latest)
  - Plan: (1) Before the arc20261214 radar run, move forecast/2026121600 out to a new storm arc20261216 and restore arc20261214's evidence end to 16 Dec 07Z
- **16 Dec 10:45Z:** Light rain now (radar 1 h max 5.5 mm at 10:38Z, peak unit streamflow 1.3 against 2.0, 3 h flash-flood ratio 0.1 at most, no flagged towns, no NWS alerts in the repo feed). Nothing needs Mo. The 00Z run still shows the afternoon burst (HRRR peak 12.8 mm/h, District mean 22.4 mm over the next 48 h) with 0 likely closures in 8 of 8 members. The sentinel has been on WATCH since 05:35Z because of the forecast gate, which 
  - Gap: proto/forecast.py run_summary drops a segment as start state only when it already holds 30 cm or more at the onset frame (box-mean cumulative rain reaches 1 mm)
  - Fix: for each box and start setting, run one member with zero rain over the same 48 h
  - Files: proto/forecast.py (new rises_vs_dry(d, d_dry) beside rises(); run_summary reads `<box>/dry/segments.geojson` when present and falls back to the current rule), p
  - Checks, written before running: (1) On stored 15 Dec 06Z and 12Z District members, the dry run alone closes the Framingham/Berlin segments and most of the ~40 early 12Z m0 closures
- **16 Dec 12:44Z:** Light rain now (radar 1 h max 7.3 mm at 12:40Z, rain and nowcast level 0, no flagged towns, no NWS alerts in the repo feed; api.weather.gov is blocked for the autopilot). Nothing needs Mo. The main burst is still forecast for 16-22Z today, heaviest in the west of the District (00Z HRRR 6 h max 37.3 mm Oakham, 24 h max 62.1 mm).
- **16 Dec 13:45Z:** Light rain now (radar 1 h max 8.9 mm at 13:42Z, sentinel WATCH only for forecast rain, no NWS alerts in the repo feed; api.weather.gov still blocked for the autopilot). Nothing needs Mo. One gap below is worth fixing before about 16Z, when the main burst starts.
  - Gap: today's burst falls outside the test's own window
  - Plan (write before about 16Z): add a short separate pre-registration, docs/proto/prospective/dec2026/PREREG_DEC16.md
  - Still open: proto/turing/forecast_d3.slurm still does not set LF_SPINUP_H; forecast.yml sets it to 12
  - Box ledger: ledger.csv ends at 00Z 16 Dec
- **16 Dec 14:44Z:** Light rain now and nothing needs Mo. The main burst is still forecast for 16-22Z (06Z HRRR: District 6 h max 36.7 mm near Framingham, 1 h max 19.8 mm). Rain and nowcast level 0, no flash-flood towns (peak unit streamflow 1.3 against 2.0, 3 h ratio 0.25 at most). api.weather.gov is still blocked for the autopilot.
  - New report: a SeeClickFix "Flooding Condition on Street" in Worcester at 09:33 ET (scf:23446802, 42.2627, -71.8172), during light rain before the burst
  - During the burst (16-22Z): archive every MassDOT event and SeeClickFix flood item, and the 12Z and 18Z District cycles, so the burst can be scored against the 06Z forecast (0 likely, 8 po
- **16 Dec 15:44Z:** Light rain now and nothing needs Mo. Radar 1 h max is 7.5 mm at 15:28Z, rain and nowcast level 0, and there are no flagged towns or NWS alerts in the repo feed (api.weather.gov is still blocked for the autopilot). The main burst is still forecast for 16-22Z, with a District 6 h max of 36.7 mm and a 24 h max of 39.9 mm. That's over the gate, but it isn't a significant storm.
  - 06Z District shadow done (15:30Z): 8 of 8 members finished, 13 likely and 1 possible (it read 0 likely and 8 possible at 13:03Z with 1 member)
  - What the 13 are: about 5 are start-up water
  - LF_SPINUP_H: still absent from proto/turing/forecast_d3.slurm (forecast.yml sets 12)
- **16 Dec 16:45Z:** Rain is picking up but stays below flood levels, and nothing needs Mo. Radar 1 h max is 11.1 mm at 16:40Z, flash-flood ratio 0.35 at most, unit streamflow 1.3 against 2.0, no NWS alerts in the repo feed. The 06Z HRRR still shows a 19.7 mm/h peak in the next 2-3 h.
  - 12Z HRRR moved the burst north: no District 3 town is over the gate
  - 12Z District shadow run (16:39Z): 7 likely, 6 possible.: Only Ash Street Clinton x2 holds 8 of 8 (first reaches 30 cm at 23.8 h and 28.5 h)
  - Observed flood report the model misses: a SeeClickFix "Flooding Condition on Street" item in Worcester at 09:33 ET (42.2627, -71.8172; archived 14:37Z)
- **16 Dec 17:45Z:** Moderate rain, below flood levels, and nothing needs Mo. The 12Z HRRR weakened this afternoon's burst, and two known bugs showed up again in today's runs.
  - Now: radar 1 h max 8.5 mm at 17:40Z, rain and nowcast level 0, no flagged towns, flash-flood ratio 0.3
  - 12Z HRRR downgrade: District 6 h max is 22.0 mm (Ashby, 16-22Z), against 36.7 mm in the 06Z run
  - New report, possible miss: SeeClickFix scf:23446802, "Flooding Condition on Street", Worcester (42.26267, -71.81717), 14:33Z, during light rain (radar about 7 mm)
  - Gauges: all below action stage
- **16 Dec 18:44Z:** Moderate rain, well below flood levels, and nothing needs Mo. Radar 1 h max is 11.8 mm at 18:26Z (sentinel on WATCH for that reason only). District mean is 2.9 mm, 3 h max 18.2 mm, flash-flood ratio 0.4 at most, and unit streamflow 1.4 against 2.0. No NWS alerts in the repo feed. The 12Z District forecast still shows 3 likely and 3 possible.
  - Gauges, all below action stage: North Nashua at Fitchburg rose 119 cfs in 3 h to 390 cfs (4.15 ft)
  - Reference check: Millers near Winchendon shows 88 % of its reference peak flow (285 cfs, 5.64 ft) and Westville 129 %
- **16 Dec 19:44Z:** The rain is easing, it stays well below flood levels, and nothing needs Mo.
  - Now (19:11Z feed): radar 1 h max 7.7 mm (down from 11.8 mm at 18:26Z), 3 h max 18.6 mm
  - 12Z box forecast (issued 19:24Z, 3811 s run): 0 segments at P >= 0.5, 0 may close, 0 culverts overtopped; storm total max 43 mm, peak hour 8.4 mm
  - SeeClickFix: Fitchburg "Storm Drains" item at 13:37 ET (42.5766, -71.8008), during this afternoon's rain
- **16 Dec 20:44Z:** The rain is ending, every river gauge stays below its action stage, and nothing needs Mo.
  - Now: the sentinel went back to QUIET at 20:16Z, with no NWS alerts
  - Rain total and end: the District mean over the past 48 h is 43.0 mm (MRMS Pass 2)
  - Gauges at ~19:30Z: the closest to action is French River at Webster, 6.18 ft against 7.0
  - Stuck gauge again: Ware River near Barre read exactly 3.40 ft from 15 Dec 20Z to 16 Dec 13Z, then jumped to 3.59 ft
- **16 Dec 21:45Z:** Moderate rain is still passing through, every reading stays below flood levels, and nothing needs Mo.
  - Now: the sentinel went back to WATCH at 20:47Z because radar 1 h max reached 10.3 mm at 21:33Z (at 20:58Z it was 8.9 mm, with a District mean of 2.9 mm)
  - 21:04Z "alert change": this only reflects NWM exceedances on 6 segments (u137299, u52309, u55252, u56036, u63516, u68402)
  - 18Z District forecast: 0 segments at P >= 0.5 (12Z had 3)
- **16 Dec 22:45Z:** The rain is over, the sentinel went back to QUIET at 22:33Z (radar 1 h max 4.8 mm, no NWS alerts), and nothing needs Mo.
  - Forecast: the 18Z cycle ran at 21:30Z with 0 segments flagged
  - Report to keep for scoring: SeeClickFix "Flooding Condition on Street", Worcester (about 42.263, -71.817), 16 Dec 09:33 ET
  - Plan (checks set before running): after the storm, score raw NWM exceedances and area-shadow exceedances against reports within 300 m and ±12 h of the peak
- **16 Dec 23:45Z:** The storm is over, the sentinel stays QUIET (radar 1 h max 1.8 mm at 23:36Z, no NWS alerts), and nothing needs Mo. The log still has nothing saved after 15 Dec 20:55Z, so save today's hand-offs in one block first.
  - 18Z box forecast: gate not met (District 6 h max 16.5 mm, 24 h max 16.8 mm), but it ran forced: 0 likely, 0 may close, 0 culverts overtopped
  - Rivers after the rain (check 3, descriptive): North Nashua near Leominster is still rising, at 907 cfs at 22:15Z (+277 cfs in 3 h, from 409 cfs)

## Thread actions (17 Dec ~08:30Z)

- Scored the Dec 14-15 test as far as the repo and public radar allow: docs/proto/prospective/dec2026/RESULT_PRELIM.md (issue cycle
  14 Dec 12Z, 0 likely / 1 possible; 24 h radar max 39.5 mm; no report from LSR / Storm Events / MassDOT yet; counts only).
- open1d: the 7 failed runs are array indices 20, 25, 35, 40, 50, 62 and 70; each stopped after 2-4 min with exit 1. Their logs are not
  read yet (the diag tailed index 5, which succeeded).
- Turing queue STATUS.md has not changed since 16 Dec 16:51Z, so the runner looks stopped; the 16 Dec 18Z District forecast request
  (queued 19:54Z) has not run. A restart needs Mo's sign-in.
- 17 Dec 00:45Z to 07:45Z hand-offs other than 07:45Z are not in the thread; the 07:45Z one is the source of this block's list.

## 17-20 Dec 2026 (condensed by the thread, 20 Dec ~12:00Z)

Hand-offs 17 Dec 08:45Z to 20 Dec read and acted on below; the hourly status lines (dry, sentinel QUIET, needs_mo false) are not copied.
- **Pause:** 19 Dec 14:39Z Mo said "stop everything"; on 20 Dec ~10:52Z he said on a call that this was for the meeting minutes and
  OneDrive only, and that model development never stops. Nothing ran from the thread between those times.
- **GA3 soak-in:** held-out 23 storms 34.1 % vs 26.8 % (written records); open storms G5 failed under the old rule (0 vs 2 official
  red-line hits, cut-off 0.997), 3 % rate 33.3 % vs 28.2 % (13 vs 11 of 39). Not adopted. Next: re-tune with the other settings.
- **New adoption rule (20 Dec, Mo's call):** docs/proto/scoring/MEASURE.md. 3 % on untuned storms decides; red-line count vetoes only on
  a clear loss; calibrate, then test once on unseen storms; 38 locked final-test storms untouched.
- **Depth:** DEPTH1 small streams (< 100 km²) barely rise (0.02 m vs 0.34 m), big rivers match. HWM2010: model water 1.23 m low at 62
  USGS 2010 marks (56 low). The model is short of water; parts that remove water (drain-off, soak-in) lose skill because of it.
- **DRAIN1:** all 78 runs in; published labels fail D4 for every arm (autopilot read 19 Dec 05:45Z); written-record relabel queued.
- **LADDER1 / DESIGN1:** all tiles in; merge fixed to one home tile per road; 2 roads at 2->10 yr remain; 10/100-yr tiles rerun on
  the ladder commit (design_v1b) before sharing.
- **Forecast fixes:** ECMWF from the Google mirror (18 Dec); keeper no longer reruns published cycles (20 Dec); outlook reads NBM only
  from its 01/07/13/19Z long-range cycles (20 Dec); District shadow runs start dry, test SPINUP_D3 queued (decide by 21 Dec 18Z).
- **24 Dec forward test:** PREREG (18 Dec) and Amendment 1 (20 Dec) with list (d) frozen, before any forecast covered the storm.
- **Open storms:** Feb 2026 rerun was all snow under the snow filter, not a crash. Dec 19 ECMWF archive is complete (8/8).
- **Findings logged, not yet acted on:** HAND is 0 m for about half of District segments (stream mask includes the water mask);
  SeeClickFix "flood" tag leaks non-drainage categories (53 of 137); site ground line uses only 5-day rain; scorer gap on one aug2026
  site (check queued); ARIPS (MoDOT/FHWA 2026) noted as the closest DOT analogue.
- **Work rules agreed 20 Dec:** this log is saved at least daily; BACKLOG.md keeps one ranked queue with at most 3 items in progress.

## 21 Dec 2026, 00:45Z to 12:45Z (condensed by the thread, ~13:00Z; one block)

- 00:45Z-02:45Z: forecast and feed checks quiet; Ash Street, Clinton (segments 25330-25331) again "likely closed" in the shadow run at
  0.78 m with 8 mm of rain: likely a Wachusett dike leak in the 20 m terrain (DEM_CREST1 before 22 Dec 12Z; reported as a known artifact
  in the 24 Dec score). SeeClickFix "flood" tag: 935 of 3,549 rows are real flood or washout types (tiers A/B/C in Amendment 2 of the
  24 Dec PREREG). HWM2010's 1.2 m low result came from runs with no river inflow (corrected in BACKLOG and CHANGELOG).
- 03:45Z: found that 25 of 62 open runs got under half the catalogue rain (window opened after the rain) -> thread: OPEN1 Amendment 3.
- 04:45Z: 6 Amendment 3 storms dropped by an unstated 48 h rule -> thread: OPEN1 Amendment 4 (short blocks).
- 05:45Z, 06:45Z: MISS1 rule gap (street never weighed against "short of water"); street misses rest on 2 dev storms and other_damage
  reports -> thread: MISS1 Amendment 2.
- 07:45Z: the DCIA "no" was tested with 2 mm/h still on -> retested inside VOL1; VOL1 arms B-D.
- 08:45Z: all 18 reruns in; MISS1 short of water 65 vs 204; all reruns box-dry; 6 snow storms rain-short (LF_PHASE, correct).
- 09:45Z, 11:45Z: VOL1 step 1 landed; only C passes (check 2 by one site for B and D); post-hoc check beds queued.
- 12:45Z: LF_CN_SCALE 0.88 was fitted under the old loss chain -> CAL1 Amendment 1; step 2 report gets the C - A interval.
- 13:45Z: VOL1 check beds in (more water, report sites still dry) -> VOL1_CHECK; SITEDIST1 proposed -> pre-registered and run.
- 14:45Z: SITEDIST1 overstated ("46 of 53 wet on own road"; true 14, 18 more touch a wet road at a junction); pooled reading driven by
  sep2023 -> reconciliation and storm-weighted reading added to SITEDIST1.md; BACKLOG corrected; RANK1 queued after VOL1 step 2.
- 15:45Z: Ash Street Clinton floods with almost no rain in the shadow runs (1.27 m at 12Z, depth grows with run time) -> DEM_CREST1
  pre-registered and queued (no-rain runs: default, no channel start water, dams on, both). Thread also found VOL1 step 2 waiting since
  ~11:50Z: one 116-task array is over the 90-per-partition cap; split in two (58 + 58).
- 16:45Z: AWS bucket outage 16:02Z (NoSuchBucket on MRMS and NWM; recovered 16:44Z) -> http_get retries it (FEED_RESIL1 part 1); NWM
  mirror and sentinel "radar blind" on BACKLOG. SeeClickFix Auburn "Stormwater or flooding issues" 21 Dec 10:23 ET on a light-rain day:
  tier check before any scoring (likely drainage upkeep). SPINUP_D3: adopted 20 Dec (spinup/RESULT.md); defaults already SPINUP=12
  PHASE=1 in forecast_d3.slurm, so the 21 Dec 18Z deadline is met. VOL1 step 2 first half running; DEM_CREST1 running (1 of 4 done).
- 17:45Z-20:45Z: DEM_CREST1 not reproduced (benchmark path) -> DEM_CREST2 on the District path; RAIN_SCALE also scaled the spin-up
  (fixed: forecast hours only); a3 reproduces Ash Street with rain, b3 (no channel start water) clears it cleanly, c3 (dams) clears it but
  adds 3 Nashua-valley closures, d3 does not. DEM_CREST3 (no start water on lake cells) pre-registered and queued.
- 21:45Z: DEM_CREST3 check 3 on sep2023 passes (33 of 86 both arms; closures +1, Oakmont Avenue Westminster); the larger gauge rise is a lower pre-storm level, peak levels unchanged; e3 forecast arm running.
- ~22:05Z: DEM_CREST3 e3 on the 21 Dec 12Z member closes 0 segments; all checks pass; LF_BASEFLOW_WATER=0 live (forecast.yml, forecast_d3.slurm).
- 22:45Z: the 18Z shadow run still lists Ash Street (2 of 8 members). That cycle was submitted at 19:49Z, before the fix went live (~21:59Z), so its
  members ran the old settings. Shadow-run members now carry the git commit and LF settings they ran with, and a cycle whose members differ is marked
  "mixed settings" on the site. Check, written before it runs: on the 22 Dec 00Z cycle every member shows LF_BASEFLOW_WATER=0 and Ash Street
  (segments 25330-25331) is closed in 0 of 8; if not, DEM_CREST3 reopens.
- 23:55Z: OUTLOOK_REFRESH1: the outlook was stuck at 19:55Z (NBM 13Z) because skipped slots skipped the outlook too. forecast.yml now refreshes
  only outlook.json on those slots when a newer long-range NBM run is posted or it is 3 h old. Checks written first; manual test with a test prefix next.
  24 Dec forward test: any pre-HRRR storm total quoted names its NBM cycle.
- 23:55Z: OUTLOOK_REFRESH1 live and working: the 23:50Z slot rebuilt only outlook.json on NBM 19Z (was 13Z), no model jobs; test-prefix run clean. 48 h age watch running.

## 22 Dec 2026
- 00:55Z: GND_RESIL1: frost went "unknown" at 19:55Z after one failed station fetch. ground_state.py now retries 3 times and carries the last
  good reading (under 48 h) with its time. Selftest passes; 02:40Z slot is check 3. Thursday storm NBM trend steady (District mean ~55-60 mm on 24 Dec).
- 01:45Z hand-off: dry; 00Z shadow cycle not posted yet; GND_RESIL1 check 3 due on the 02:40Z slot. SeeClickFix Fitchburg "Storm Drains" (21 Dec, ~1 mm rain)
  is tier C. Literature: Li, Ma, Brody, Mostafavi, arXiv 2512.17785v2 (rain / Atlas 14 100-yr depth by HAND class), noted for backlog 12 after HAND v2.
- 02:45Z hand-off: item 18 of the 24 Dec PREREG (upper-case arm) cannot run as written: the outlook stores only ECMWF exceedance probabilities.
- 03:45Z hand-off: Amendment 3 before the 06Z HRRR cycle; outlook 02:52Z on NBM 01Z: 24 Dec District mean 63 mm, town max 77 mm, 24 h max 84 mm.
- 03:50Z / 03:54Z: Amendment 3 committed (proto/prospective_upper.py): q75 of the ECMWF members' District 24 h maximum for 24 Dec, s = q75 / m0's
  District 24 h max, 0.05 steps, 1.0-2.0, s = 1.0 -> not run. Dry pull ECMWF 21 Dec 12Z: 50 members, q75 105.3 mm, median 85.6, all members >= 50 mm.
- 03:5xZ: GND_RESIL1 checks 2-3 pass (02:52Z slot: frost thawed, fresh). VOL1 step 2: vol1s2_runs ended FAILED (38 of 58 done, 20 failed: MRMS
  "no hourly QPE" from 00:54Z and 2 tasks at the 8 h limit, in the same window the IEM fetch failed on Actions), so runs2/relabel/segpd/collect never
  started. run_inlets got SKIP_DONE=1 (keeps finished tasks); re-run queued as vol1s2r_* (runs 0-57 and 58-115, relabel, segpd, collect).
- 05:45Z hand-off -> 05:49Z: DEM_CREST3 live check passes on the 22 Dec 00Z shadow cycle (8 of 8 with LF_BASEFLOW_WATER=0, Ash Street 0 of 8); closed.
  SETTINGS_PARITY1 written (research runs still put start water on lake cells; VOL1 step 2 stays like for like; baseline restated before any
  held-out judgement). DESIGN3 pre-registered, design_v3 plan (78 tasks) queued after the VOL1 re-run.
- 06:16-06:31Z: VOL1 step 2 re-run failed again on the same 20 tasks: Iowa State's mtarchive no longer serves MRMS before 2026 (403; IEM had
  announced the scale-back). All 14 step 2 storms before Oct 2020 (28 tasks) lost their rain. MRMS_SRC1: the dynamical.org public copy of the
  same MRMS products (matches AWS Pass2 to 0.003-0.011 mm mean) is staged by mrms_stage.yml onto the mrms-cache branch and read first by w9;
  vol1s2p_runs (28 tasks) queued; old relabel/segpd/collect cancelled, to be queued again when vol1s2r_runs2 and vol1s2p_runs end.
  DESIGN3 requeued as design_v3b_* (the first queueing was rejected behind the failed VOL1 job).
- 06:45Z hand-off -> 06:50Z: times corrected in the log and docs (MRMS_SRC1 06:16-06:31Z; SETTINGS_PARITY1 / DESIGN3 05:49Z). OUTLOOK_REFRESH1
  cut-off 3 h -> 2 h 45 min. 24 Dec PREREG Amendment 4 (edge inflow, descriptive); edge_inflow.yml. BACKLOG: skill thresholds, minutes /
  newspaper label tier, 30 cm rubric. Names and meeting content removed from DESIGN3, BACKLOG and ANTECEDENT_BAND_PROPOSAL (repo is public).
- 07:45Z: EDGE1, grid_entries ties (a_in == a_out) count river exits as entries (E1 Merrimack east edge is downstream of E2); direction fix
  (NLDI downstream main stem) and inflow-arm audit pre-registered (docs/proto/inflow/PREREG_EDGE1.md); edge_inflow.yml rerun with the audit.
  First EDGE_GAUGES: 3 edge-starved gauges (01096508, 01111500, 01162500).
- 08:10Z: EDGE1 v1 failed its check 1 (only the Merrimack east crossing read as an exit; Blackstone, Quinebaug, west-edge Ware / Chicopee
  read as entries): the start flowline can cross the edge. v2 tests the downstream end of the first 10 km; list and audit rerun.
  VOL1: vol1s2p_runs 18 of 26 done on the dynamical rain, none failed; vol1s2r_runs2 39 done.
- 08:35Z: EDGE1 v2: check 1 passes (Merrimack east, Blackstone, Quinebaug, west-edge Ware / Chicopee are exits); check 2 fails (the
  north-edge Merrimack crosses the NE corner and leaves within 10 km). v3 adds 'through' (in and out within 10 km, still injected) and
  leaves the starting flowline out of the inside test; list and audit rerun.
- 09:00Z: EDGE1 v3 result: District 11 exits / 10 entries / 11 through; check 1 passes except the 477 km2 west crossing ('through'),
  check 2 fails as written (north-edge Merrimack is 'through', NE corner). Audit: 9 of 35 water-getting grid points of past inflow
  inputs were exits, in 7 storms (aug2018b 685 km2, aug2023 404, sep2018b 483, jul2023b 296, ...). 13 Dec inflow verdict marked
  "to rerun with EDGE1"; no rerun before the 24 Dec shadow runs. Amendment 4 table regenerated.
- 09:45Z hand-off -> 09:49Z: SENTINEL_WATCH1: the sentinel read QUIET while NWS had a Flood Watch out for 24 Dec (it counted a watch only
  from onset). A watch now counts from its sent time, reason names the onset; selftest passes; live check on the next sentinel run.
  Outlook 08:54Z on NBM 07Z (OUTLOOK_REFRESH1 moved it). Storm s1 24-25 Dec: District mean 81 mm, max 95.5 mm; NWS Flood Watch on 72 towns.
- 10:01Z: SENTINEL_WATCH1 live: the sentinel reads WATCH ("Flood Watch from 24 Dec 06Z until 25 Dec 15Z"), check 2 passes (the first try
  still read QUIET because the NWS query only fetched alerts sent in the last 15 min; now 48 h). Updated versions of one watch are merged.
  VOL1 step 2: all runs done (vol1s2r_runs2 50/50, vol1s2p 28/28); relabel / segpd / collect pending on Turing. DESIGN3 38 of 49 runs.
- 10:45Z hand-off -> 10:50-11:00Z: VOL1 step 2 scored (VOL1_STEP2.md): no pick. C 11.9 % vs A 11.3 % pooled (+0.55 [-2.36, +3.41]);
  gauge guard fails on one lake-outlet gauge (Cochituate Brook); wet threshold 71 -> 38 mm; 161 extra flagged roads for 1.2 extra sites.
  HAND v2 / routing moves ahead of CAL1. MRMS_SRC1 check 2 passes (14 storms within 0.04 %). Ops note 24 (12Z shadow member timing) written.
- 11:45Z hand-off -> 11:50Z: dry; sentinel WATCH since 10:00Z; outlook on NBM 07Z (13Z NBM posts ~14:30Z). HAND2 pre-registered
  (docs/proto/hand/PREREG_HAND2.md), next after the 24 Dec shadow runs, ahead of CAL1. VOL1 verdict unchanged (no rescue of arm C).
- 13:45Z hand-off: dry; WATCH; outlook day 3 wording bug (OUTLOOK_WIN1) found and fixed (partial HRRR window verdict, Flood Watch named
  once; selftest passes; test-prefix check on today's data next); advisor read of 1 Dec minutes done for today; 12Z HRRR cycle is the
  first at onset (Ops note 24 applies when its shadow runs are requested). DESIGN3 runs done (78 of 78), collect done.
- 14:00Z: DESIGN3 scored: check (a) fails (Ash Street, Clinton stays at the red line in design storms without lake start water,
  1.23 m at 2-yr); red-line counts change under 3 %; the design-storm list stays held. Turing watch workflow alive (runs every ~2 h).
- 13:55Z: OUTLOOK_WIN1 test run passed (24 Dec partial wording; Flood Watch once; other days unchanged). CHANGELOG entry added.
- 14:01Z: ASH1 probe (read-only, Actions): Ash Street sits in a 5 m closed hollow behind a ~10 m embankment with no culvert in the
  crossing list; the 4 m breach cap leaves it closed; 2-yr runoff from its 53 ha gives 1.18 m (model 1.23 m). Not reservoir water.
  HOLLOW1 queued; design list stays held.
- 15:04Z: 22 Dec 12Z HRRR cycle in the forecast (District 24 h max 8.7 mm; the 48 h window ends 24 Dec 12Z). ECMWF 22 Dec 00Z dry pull:
  75th-pct town max 116.9 mm (Dudley). Op note 26: item 20 is read at the item-1 issue cycle, not 22 Dec 12Z. DESIGN3 done, so no
  design tasks to cancel for Op note 24.
- 15:20Z: the 14:40Z scheduled forecast never fired; the keeper reran it at 14:49Z with turing=0. I took that to mean the 22 Dec 12Z
  District shadow run was never requested and queued it by hand (15:20:15Z). Wrong: the queue runner's own auto_d3 had requested it at
  14:18:19Z (running since ~14:30Z); my request has the same id and is skipped. Keeper now passes no turing=0 (a second path only).
- 15:33Z: HOLLOW1 (prereg e734c6eda, then run): 216 of 52,698 segments in deep closed hollows; Ash Street on the list; 9.7 % with a written
  record -> flag "closed hollow, unverified" in the design list, no outlet rule. Only the Shrewsbury Street hollow in Worcester has records
  among the 21 roads that 2-yr runoff would cover by 30 cm.
- 15:44Z Op note 24 log, 22 Dec 12Z shadow cycle: requested 14:18:19Z (queue runner auto_d3, FORCE=1); solve array started ~14:30Z
  (49 min elapsed at the 15:18:56Z tick, 2 of 8 members solved); post array pending on the solves. No DESIGN3 tasks left to cancel.
- 15:45Z autopilot: dry; WATCH; thread active; HOLLOW2 queued (below).
- 15:47Z: HOLLOW2 (prereg 15:47Z, then counted locally): 2 of 322 misses (0 of 70 caught) within 100 m of a deep-hollow road, both on the
  Shrewsbury Street hollow in Worcester; Sep 2023 Leominster 0. Check (a): not a miss cause; flag stays a design-list note. Hollow roads in
  the 24 Dec rain footprint are listed at the issue cycle.
- 17:45Z autopilot: dry; WATCH; outlook 16:42Z (NBM 13Z): 24 Dec District mean 67.1 mm, town max 85.4 mm (Sturbridge), 24 h max 97.6 mm;
  25 Dec 17 mm (down from 81 / 95.5 at 08:54Z). NWS Flood Watch 24 Dec 06Z to 25 Dec 15Z. 22 Dec 12Z shadow cycle: 8 of 8 ok, 0 likely,
  0 possible, every member LF_BASEFLOW_WATER=0.
- 17:47Z: Op note 24 timing, 22 Dec 12Z: requested 14:18:19Z; m0 solved 15:07:54Z, post w9 16:19:59Z, finished 16:28:53Z; members 1-7
  finished 17:03-17:27Z. ISSUE_LATENCY1 written (docs/proto/forecast/ISSUE_LATENCY1.md); diag lat1_diag_2212 queued for sacct and m0 logs.
- 18:12Z: ISSUE_LATENCY1 step 1: m0's 72 min = 53 min Slurm wait for the post task (160 GB / 8 h ask) + 19 min w9 post; user caps not
  reached. Step 2 live: post asks 112 GB / 2 h 30 min (peak use 60 GB, 36 min). Checks (b)/(c) on 23 Dec 06Z or 12Z.
- 18:47Z: 18:45Z autopilot hand-off logged. ISSUE_LATENCY1 step 2 live; checks (b)/(c) due on 23 Dec 06Z or 12Z (m0 request-to-map
  time to log beside 22 Dec 12Z: 2 h 10 min). Data scouting (leads only): (1) USGS "30 stream crossing sites, Massachusetts" hydraulic-model
  releases (+ Deerfield, Westfield, Housatonic): check for District 3 sites as an independent check of crossing capacity, not an input.
  (2) data.gov "Open Conveyances" / "Other Drainage" / "Closed Conveyances" are CTDOT's (Connecticut) drainage network, not MassDOT: out of
  scope. MassDOT's own Assets/Stormwater layers are already known (docs/proto/stormwater/SNAPSHOT.md, PUBLIC_DATA_AUDIT.md). Order unchanged:
  24 Dec runs and score, HAND2, EDGE1 rerun, CAL1; feature freeze holds.
- 19:50Z: 19:45Z hand-off: HEADLINE_WATCH1 live (display only: headline names the Flood Watch past its 48 h window; selftest; checked on
  the 12Z files). Op note 27: expected ranking run 24 Dec 06Z (onset 12-15Z per NBM 13Z), with the clock table. USGS 30-site crossing
  models: site list fetch next (Actions; ScienceBase blocked locally).
- 20:04Z: USGS 30 stream-crossing models (current release 10.5066/P14HJGZI): 6 in District 3 (Leominster, Holliston, Milford x2,
  Brookfield, Pepperell), all within 11 m of a crossing in our list; 4 have NAACC sizes. Lead for the culvert work only
  (docs/proto/culverts/USGS_XING30.md).
- 20:23Z: 22 Dec 18Z District run requested 19:49:50Z by the queue runner (auto_d3; 1 h 50 min after the cycle, 28 min sooner than 12Z),
  submitted 19:51:38Z; post array carries the new ask (112 GB / 2 h 30). Solve running at the 20:22Z tick. Finish times logged when done.
- 21:09Z: 22 Dec 18Z HRRR gate: District 24 h max 18.3 mm, 6 h max 14.4 mm (window to 24 Dec 12Z), no town over the 40 mm gate; forecast
  hour 46 missing. The public 18Z forecast (keeper run 19:47Z) was still running its last flood members at 21:09Z; HEADLINE_WATCH1 check (c)
  read once it publishes.
- 21:49Z: HEADLINE_WATCH1 check (c) not tested on 18Z (run started 19:47Z, before the change) -> 23 Dec 00Z. 18Z f46 missing at read time
  but on AWS later: hrrr_rain now retries gap hours before the last posted hour (3 x 60 s); Op note 28 written with the check.
- 23:04Z: MRMS_FALLBACK1 live: when AWS's MRMS bucket fails, the live feeds read NCEP's realtime directory. Check (a) passed (9 products,
  zero difference over CONUS; rain, nowcast and flash all ran from NCEP alone). (b)/(d) on the next live runs, (c) after 25 Dec.

## 23 Dec 2026
- 00:48Z: 00:45Z autopilot: dry; outlook 22:52Z Thu 24 Dec District mean 66.6 mm, town max 90.4 mm (Sturbridge), 24 h max 103.9 mm; Fri 21.4 mm.
  AMC I dry, frost thawed, SNODAS District mean 0.83 mm (rain-on-snow tag will not fire unless snow falls first). HEADLINE_WATCH1 (c) passed
  on the 22:47Z 18Z build. Second 18Z read had no missing hours. Live feeds report source aws for every MRMS product (MRMS_FALLBACK1 (b)).
- 00:48Z: 22 Dec 18Z District run (Op note 24 log): requested 19:49:50Z; m0 solved 20:36:31Z, post started 23:09:10Z, finished 23:30:47Z
  = 3 h 41 min request-to-map, worse than 12Z (2 h 10 min) even with the smaller post ask: m0's post waited 2 h 33 min while m1 and m2's
  posts started 21:12Z. Diag lat1_diag_2218 queued for the Slurm record. ISSUE_LATENCY1 (b) not met on this cycle.
- 00:48Z: Calibration lead (gauge skill words): Moriasi et al. 2007, Table 4 (monthly streamflow: NSE > 0.75 very good, 0.65-0.75 good,
  0.50-0.65 satisfactory; PBIAS +-10/15/25) read from a secondary copy, to check against the DOI; Moriasi et al. 2015 table not yet
  quoted. Both are monthly watershed criteria, not storm stage at road sites: DEPTH1 keeps no rating words until the 2015 table is quoted.
- 01:02Z: ISSUE_LATENCY1 step 3 live: the issue member's post is its own job on solve task 0 (18Z showed the aftercorr array held task 0
  for 2 h 32 min while tasks 1-2 started). First look on 23 Dec 00Z.
- 03:58Z: ISSUE_LATENCY1 first look on 23 Dec 00Z: issue map 1 h 29 min after the request (post waited 18 s; the solve waited 17.5 min for
  a GPU). Check (b) not met as written; judged on 06Z/12Z. 00Z HRRR: District 24 h max 68.1 mm, 35 towns over the gate. Shadow m0:
  0 likely, 14 may close (below P 0.5), 31 culverts overtopped, rain max 106 mm. Every 24 Dec cycle's 48 h window (06Z: to 26 Dec 06Z)
  covers the peak now forecast for 24 Dec 18Z to 25 Dec 00Z, so Op note 27 stands.
- 03:58Z: public 00Z forecast: run 51221379807 (keeper, 01:45Z) looked stuck as queued; I cancelled it at 03:48Z, but it was working
  through 44 box jobs on GitHub's runners (22 done). My mistake. It published at 03:53Z with 18 of 32 box-member runs (0 likely, 1 possible);
  its 22 cancelled jobs are queued again, and the 03:40Z scheduled run is also redoing 00Z. Both write the same cycle; the newest full one
  stands. Lesson: a forecast run "queued" with completed jobs is waiting for runners, not stuck; never cancel one.
- 03:58Z: MISS1 decision was taken 21 Dec (all 18 reruns in; verdict short of water); VOL1 then adopted nothing (22 Dec). HAND2 steps that
  need no Turing wait until ISSUE_LATENCY1 closes (in-progress cap 3: 24 Dec test, ISSUE_LATENCY1, MRMS_FALLBACK1 live checks).
- 04:47Z: 04:45Z hand-off: dry; outlook 03:53Z Thu District mean 66.6 mm, town max 90.4 mm. Public 00Z: the 03:40Z scheduled run is working
  through its box jobs (22 done, 14 running, 9 waiting for runners); the full 00Z cycle publishes when it ends; nothing cancelled.
  ISSUE_LATENCY1 (c) holds on 00Z (members' posts waited 0.5-32 min, all done 2 h 26 min after the request). Op note 29: scoring readiness.
- 04:49Z: HAND2 build started on Actions (no Turing): 20 m, District + 10 km, D8 HAND to NHDPlus HR flowlines (channels30), sensitivity
  streams at 0.25 / 1 km2; checks (a)-(c) read locally after. Report-site segment lists written (117 sites, 29 on a stream, 104 HAND 0 in
  v1, same as SITEDIST1). Use stays after the 24 Dec score (PREREG_HAND2).
- 05:06Z: HAND2 built (Actions, 2 runs; first failed on a pysheds nodata type, fixed). Checks (a)-(c) pass: HAND 0 on 1.0 % of District
  roads (v1 ~half), 3 of 117 report sites (v1 104), no lake-side zeros; Ash Street 17 m. But report sites sit at the 48th percentile of
  road HAND: v2 barely separates flooded sites. Use (static list / SITEDIST1 rerun on open storms) after the 24 Dec score.
- 05:45Z autopilot: dry; thread active (HAND2 result 05:06Z); Turing running; no Mo action.
- 05:48Z: public 00Z forecast: the 03:40Z run is still working through its box jobs on GitHub's runners; the 03:53Z partial (18 of 32)
  stands until it ends. SITEDEP1 added to the backlog (after the 24 Dec score; prereg first).
- 07:01Z: public 00Z forecast now complete: the 03:40Z scheduled run finished at 06:58Z with all 32 box runs (8 per box), 0 likely, 3 possible; it replaces the 03:53Z partial (18 of 32). No run was cancelled. The pending rerun of 51221379807 (attempt 2) will be skipped by the gate as already published. 23 Dec 06Z shadow request not yet made (HRRR f48 not posted); ISSUE_LATENCY1 (b) timing to be logged when it lands.
- 07:52Z: OUTLOOK_RAN1 live (site only): flood-model result moved off dry Wed onto Thu's storm; selftest and local rebuild pass; check (c) on the next live outlook build.
- 08:03Z: 23 Dec 06Z shadow run requested on Turing at 08:03:36Z (HRRR f48 on AWS by 07:52Z; request waited for the half-hourly tick). Solve, post0 and post jobs submitted together. ISSUE_LATENCY1 (b) timing to follow.
- 09:45Z autopilot: flagged that the rerun of 51221379807 (attempt 2, started by me at ~03:55Z) published at 09:06Z (8184e41b0) from its original 01:45Z commit and its 01:46Z data fetch, replacing the full 06:58Z 00Z outputs.
- 09:47Z: restored the 06:58Z full-run outputs (25 files, from 8184e41b0^; rain.json kept, a newer live-feed write). The 09:04Z versions stay in git history at 8184e41b0. The ledger 23 Dec 00Z row is again the 06:58Z row (0 likely, 3 possible, max6h 38.9, max24h 68.1). Cause: a rerun of failed jobs uses the old commit and the old gate output, and the publish step does not check whether the cycle was already published by a newer or fuller run. Guard RERUN_GATE1 follows. Lesson: never rerun an old forecast run after a newer one has published the same cycle.
- 09:49Z: RERUN_GATE1 live: publish guard (proto/publish_guard.py) as the first publish step; selftest (a),(b) pass; (c) on the 24 Dec cycles. Rule: never re-run an old forecast run after a newer run published the same cycle.
- 09:50Z: ISSUE_LATENCY1 judged on 23 Dec 06Z: request 08:03:35Z, issue map 09:48:15Z = 1 h 45 min (00Z 1 h 29 min). Check (b) 75 min fails (solve+post alone 70-78 min); (c) passes (post wait 21 s). Step 3 stays; target dropped as unreachable without model work. 06Z shadow m0: 0 likely, 132 possible on 2 of 8 members (shadow only).
- 10:45Z autopilot: dry; outlook stale since the 09:47Z restore (pre-OUTLOOK_RAN1 build: Wed level 4, storm peak 23 Dec); live feeds 10:38Z change was a new gauge in the site list; no alerts change.
- 10:47Z: the 06Z public run (51293234743, started 09:03Z on 330da78a8, which includes OUTLOOK_RAN1) is in its flood jobs (14 of 32 box runs still running); its publish rebuilds the outlook on RAN1 code. If it has not published by ~12:15Z, rebuild the outlook alone with forecast.yml outlook_only (same concurrency group, so not before it ends). OUTLOOK_RAN1 (c) read then: (a) Wed level <= 1, no result_here; (b) storm peak 24 Dec; (c) Thu/Fri rain as in the new NBM fetch. Backlog RESTORE_SITE1 added.
- 11:07Z: plan revised (call with Mo via the main chat, 11:05Z): post-storm fix is a ranking / where-water-lands fix (RANK1, prereg 26-27 Dec), no more volume tweaks; decision point 7 Jan: 32 % on held-out -> adopt, else switch base to static H×V×C (31.6 % on 15 Dec) with the model as an add-on. PLAN_3WEEKS.md/.png updated.
- 11:45Z autopilot: outlook still the 06:58Z (pre-RAN1) build; Thu storm D3 mean 64.1 mm, town max 84.0, 24 h max 97.2; Turing running.
- 11:56Z: 24 Dec PREREG Op note 30 (1bfe9ac2d): rules 1-9 are what counts; RANK1 never tuned on this storm, scored on it only as a descriptive line; 7 Jan decision = 23 held-out storms only. 06Z public run 51293234743 still in its last 8 box runs (37 of 45 jobs); it rebuilds the outlook on RAN1 code when it publishes; outlook_only fallback only after it ends (same concurrency group).
- 12:45Z autopilot: dry; Flood Watch 24 Dec 06Z-25 Dec 15Z for southern D3 towns; public outlook still 06:58Z pre-RAN1 build past the 12:15Z fallback; thread active; no Mo action.
- 13:11Z: 06Z public run 51293234743 published at 13:08Z (32 of 32 box runs; last wet-band job took 11:02-12:5xZ; publish 12:56-13:08Z): 2 likely (unnamed road Winchendon; Charlton Street Southbridge), 71 possible; District 24 h max 106.4 mm (Ashburnham), 6 h max 47.6 mm (Gardner, 24 Dec 18Z-25 Dec 00Z). OUTLOOK_RAN1 (c) passed on its outlook (Wed Quiet, Thu level 4, storm Thu-Fri); outlook_only fallback not needed. 12Z run 51335214423 pending behind it (concurrency), expected to publish ~16:30-17Z; RERUN_GATE1 (c) is read from the 24 Dec cycles. 24 Dec PREREG freeze: Op note 30 at 1bfe9ac2d, before 24 Dec 06Z. Map for Mo: STORM24_06z.png.
- 14:45Z autopilot: dry now; Flood Watch 24 Dec 06Z-25 Dec 15Z (southern D3 towns) per sentinel WATCH; MRMS/FLASH district max 0 at 14:25Z; 06Z public run (2 likely, 71 possible, 24 h max 106.4 mm) is the live forecast; 12Z run pending ~16:30-17Z; Turing running, needs_mo false; archive health complete (no missing days); nowcast.json shows no pysteps_error. Thread active (last real work 13:11Z, OUTLOOK_RAN1 (c)).
- 14:48Z: 24 Dec PREREG Op note 31: per-segment 5-min depth series already saved for every District segment (no post change, freeze holds); ranking run to be backed up off scratch before 31 Dec; label capture running (events log 14:35Z). RERUN_GATE1 (c) read at the 12Z publish.
- 15:45Z autopilot: dry; live forecast still the 06Z public run (2 likely, 71 possible, 24 h max 106.4 mm Ashburnham). Ground going in: AMC I dry (5-day 2.6 mm), frost thawed (CFGI 0), SNODAS District SWE mean 0.75 mm, max 11 mm, so rain-on-snow should not fire. First cold-season check of the forecast gate (advisor-notes item from 15 Dec): after the storm, compare the gate's towns_over against MRMS 6 h / 24 h town maxima. Literature leads (unread; host blocked from here): EGUsphere preprints 2026-6041 and 2026-4082 on road-flood depth/duration ranking, to read before the RANK1 prereg (26-27 Dec).
- 15:47Z: 12Z public run 51335214423 (on 061e1dba5, which includes RERUN_GATE1) in its flood jobs (36 of 45 done); expected to publish ~16:30-17Z; RERUN_GATE1 (c) and 12Z vs 06Z read then. 12Z shadow requested 14:06Z, m0 running.
- 16:45Z autopilot: dry; sentinel WATCH. 12Z shadow (built 16:06Z): 0 likely, 150 possible (06Z shadow 132). Rain up and later than 06Z public: District 24 h max 122.8 mm (Sturbridge; 06Z 106.4 Ashburnham), 6 h max 47.3, 1 h max 15.6, mean total 74.7 mm; peak now 25 Dec 01-08Z (06Z: 24 Dec 18Z-25 Dec 00Z), heaviest south and south-west. The 24 Dec 06Z window (to 26 Dec 06Z) still covers it: Op note 27 and the freeze stand; no PREREG change.
- 16:56Z: PREREG descriptive check D1 (cold-season gate vs MRMS by town) written before rain. USGS RTFI checked: open API, 8,142 impact locations, none in District 3; DATA_IDEAS.md updated; nothing added to the label capture. 12Z public run still in its last jobs (43 of 45 at 16:47Z); RERUN_GATE1 (c) read when it publishes.
- 17:06Z: 12Z public run waits on its last box run (b1, member 06Z, running since 15:13Z; job limit 330 min); publish follows. Not cancelled or rerun.
- 17:45Z autopilot: dry; storm on for Thu-Fri; 12Z shadow puts the peak at 25 Dec 01-08Z. LIT_RANK1: egusphere-2026-6041 (Peregrina Gonzalez et al., resolution and road flood exposure; no depth-vs-duration ranking) read from a stored abstract copy by the autopilot, quote to be checked against the PDF; proposed RANK1 side check 20 m vs 5 m on Leominster Sep 2023 (descriptive). egusphere-2026-4082 not found.
- 17:48Z: the 12:43Z scheduled run turned out to be a second 06Z run (stale status at due); RERUN_GATE1's guard skipped its publish correctly. Fix live: due reads the status from main. Public 12Z comes from the keeper's run 51392165049 (dispatched 17:16Z), ~3.5-4 h. The 24 Dec 06Z prospective window (to 26 Dec 06Z) covers the later peak (25 Dec 01-08Z): Op note 27 stands.
- 19:45Z autopilot: dry now (MRMS 1 h max 0.0 at 19:26Z); sentinel WATCH (Flood Watch 24 Dec 06Z-25 Dec 15Z, southern D3 towns). Live public forecast is still the 06Z run built 13:08Z (2 likely, 71 possible). Turing running, needs_mo false (18:14Z). Last real thread commit 17:48Z. Daily items done: advisor notes 15:45Z, literature 17:45Z, data scouting (RTFI) 16:56Z. Nothing for Mo. NWS API not reachable from the autopilot run.
- 19:48Z: keeper run 51392165049 (12Z cycle, on 6bdef5f4a, guard included; due-fix not included but it is a manual run) in its flood jobs, 31 of 45 done; publish expected ~21Z. The 17:50Z scheduled forecast run never appeared (GitHub dropped it); next scheduled slot 20:40Z, which will queue behind and, with the due fix, run 18Z (not 12Z again). Op note 32 written: events log is the one perishable scored source (poll gaps from git history, largest 23 min today); MRMS/gauges/LSR fetched after the storm, missing hours listed, never zero.
- 20:45Z autopilot: dry; NWS re-sent the Flood Watch 19:45Z (24 Dec 06Z-25 Dec 15Z). Public forecast still 06Z (2 likely, 71 possible); 12Z shadow 81 likely, 120 possible (8 of 8 members), labeled shadow on the site. Nothing for Mo.
- 20:47Z: keeper run 51392165049 (12Z) at 38 of 45 jobs; the 20:40Z slot did appear (51427262668, created 20:09Z on 99e66ae88 with the due fix), pending behind it, so no hand dispatch. Events-log polls since 18:54Z: 18:54, 19:16, 19:35, 20:17 (42 min gap), 20:36: under the 1 h line of Op note 32. PREREG check D2 written (public box vs shadow products against reports, red-line rate and % roads beside).
- 21:45Z autopilot: dry (MRMS 1 h max 0.0 at 21:30Z); sentinel WATCH, Flood Watch 24 Dec 06Z-25 Dec 15Z unchanged (sent 19:45Z); thread active (last real commit 20:47Z, PREREG D2); Turing running, needs_mo false (20:21Z); nothing for Mo.
- 21:49Z: the 12Z keeper run 51392165049 did not publish: its publish job hit the 20 min job limit in the commit step (checkout 3.7 min, packs 12 min; started 21:19:40Z, cut 21:39:55Z). The guard had said publish (newer cycle) and stamped it. Nothing was overwritten; the site still shows 06Z. The 20:09Z slot was replaced (pending) by the 21:14Z slot 51439684602, which started 21:40Z on the 18Z cycle (due fix working: 18Z, not 12Z); it carries the old 20 min publish limit, so it may hit the same limit (~01:30Z). Fix live for later runs: publish limit 45 min. If 18Z also fails, the next scheduled slot runs 24 Dec 00Z with the fix. Not rerun (a rerun would queue behind 18Z and be skipped by the guard). Public box maps are not scored; the shadow run is.
- 22:45Z autopilot: dry; Flood Watch 24 Dec 06Z-25 Dec 15Z; 18Z District shadow (8 of 8, 22:36Z): 185 likely, 512 possible (12Z 81/120); District mean total 107.1 mm, 24 h max 134.7, 6 h max 68.6 (25 Dec 01-07Z), 1 h max 28.8, no missing hours. 18Z hourly District max first passes 2 mm in the hour ending 24 Dec 14Z, so Op note 27 holds (issue 12Z, ranking run 06Z). River forecasts reach action, not minor (N Nashua Fitchburg 6.4 ft vs 6.5; Squannacook 6.4 vs 7.0; Assabet Maynard 4.8 vs 5.0). 18Z shadow request 20:10:20Z, m0 finished 21:51:23Z = 1 h 41 min.
- 22:50Z: member-coverage finding verified in code (hourly members 18 h): PREREG check D3 written; backlog ENS_COVER1 (after the score). 41 of 185 likely are in STATIC_TOP3 (verified). Public 18Z run 51439684602 still in flood jobs (6 done, 14 running, 25 queued); 22:17Z slot 51451360105 pending behind it (will take 24 Dec 00Z with the 45 min publish limit). No dispatch needed.
- 23:45Z autopilot: dry, WATCH; public forecast still 06Z; open-storm ranking check (58 storms, 219 sites; exploratory, not yet reproduced): model 11.3 %, static 10.5 %, equal rank average 15.1 % (difference -1.0 to +8.5); traffic alone 43.9 % on 41 official sites; plan fallback 31.6 % is on 98 sites, 29.3 % on the headline's 123.
- 23:49Z: verified in docs/proto/scoring/STATIC_COMPARE.md: static H×V×C 29.3 % (36/123) on the headline's 123 sites; 31.6 % (31/98) was the published-only set; static minus model -6.3 to +13.3 points. PLAN_3WEEKS.md/.png corrected (fallback = change approach decided from official open storms and Districts 4-6, not "static as base"). RANK1 backlog gets items 0 and a-f. Mo told (he heard 31.6 % on 23 Dec).
- 00:45Z autopilot: dry; WATCH; flagged that rule 5's CRITICAL.csv had no builder and onset may be ~10-11Z (06Z issue cycle). Public map still 23 Dec 06Z (built 13:08Z); 18Z shadow 185 likely, 512 possible, k>=3 81, k>=4 none (fits D3).
- 01:16Z: FREEZE24 live (proto/critical24.py, freeze24.yml, PREREG Op note 33). Turing readout top3pct_2026122318 submitted 01:13Z, published, and freeze24 wrote freeze/2026122318 (top3pct 1,353 = 3.0 %, segments_total 45,099, budget 1,353; CRITICAL lists a 76, b 38, c 1,353, d 1,353) at ~01:15Z, before any rain. 00Z/06Z/12Z readouts are chained to their post0 jobs. Public 18Z run at 37 of 45 jobs (old 20 min publish limit); 00:46Z slot pending behind it for 24 Dec 00Z (45 min limit). PUBLISH_RESCUE1 not needed: 00Z should publish before onset.
- 01:45Z autopilot: dry; WATCH; findings: status file cuts shadow k-of-n at 200; list (a) per freeze folder fixed at build time; checks (ii)/(iii) pass; (c) and (d) share 198 segments; 46 of list (c) within the Mill Brook circle (7 in the top 100); Ash Street ranks 8 and 12, left in (Op note 22).
- 01:49Z: Op note 34 live: freeze/2026122318/shadow_kofn.csv (695 rows; 185 likely, 510 possible; 2 possible short, not in m0's map), freeze/list_a_upto_2026122306.csv (76 rows), Turing kofn dumps queued (18Z now; 00Z/06Z/12Z after each run's last post). freeze24.yml now also runs these on each tick. Backlog KOFN_CAP1. Public 18Z run: last box run (b1) since 23:49Z, then publish (old 20 min limit); 00Z slot 51476080706 pending behind it.
- 02:45Z autopilot: dry; WATCH. Public 18Z published 02:08Z (37 likely, 154 possible). list_a_upto_2026122318.csv written 02:15Z (267 = 76 + 191). 00Z HRRR at the top-3% cells: 48 h mean 96.2 mm, max 24 h 129.8, max 6 h 45.1 (18Z 67.1), max 1 h 18.3; onset (hourly max over 2 mm) 24 Dec 14Z on 00Z, 15Z on 01Z, so Op note 27 (issue 12Z, ranking run 06Z) looks more likely than Op note 33's 10-11Z. NWM 00Z: State Rte 56 / Leicester St crossing ratio 1.08, P(overtop) 0.60 at the window's last hour (descriptive).
- 02:50Z: verified the overlaps (693/695 shadow-flagged, 185/185 likely, 188/191 public in list (c)); PREREG check D4 written (equal-size comparison). RERUN_GATE1 (c) on 18Z: published once with stamp. 00Z District run m0 solving; top3pct_2026122400 and kofn chained. Check at ~10:30Z that freeze/2026122406 is committed before onset.
- 03:45Z autopilot: dry (radar 0.4 mm 03:36Z); WATCH. HRRR at 531 road cells: 00Z 48 h mean 95.8 mm, max 24 h 130.6, max 6 h 46.4, max 1 h 20.7; first cell over 2 mm ends 14Z (00Z), 15Z (01Z, 02Z); nothing over 0.4 mm through 12Z: supports Op note 27. Finding DECK1 (deck-only segments never in list (c); 4 nan rows in list (d)).
- 03:52Z: verified (761 no-point segments; 0 in top3pct/shadow; 4 nan rows in list (d)); PREREG Op note 35 (match by segment geometry, not CRITICAL lon/lat; D5 descriptive); freeze24 backup schedule extended to all 24 Dec and 25 Dec morning; backlog DECK1.
- 04:45Z autopilot: dry (radar 0.2 mm 04:28Z; nowcast 0-2 h max 0.1); WATCH; Turing running. 00Z gate: 1 h 20.2, 6 h 46.4 (Sturbridge, 24 Dec 16-22Z), 24 h 130.6, mean 94.5 mm, no missing hours. Shadow 00Z partial (3 of 8): 293 likely, 390 possible, not a trend against 18Z's 185 until complete. NWM 02Z: Rte 56 / Leicester St crossing ratio 1.58, P(overtop) 0.94 at 24 Dec 20Z (window's last hour); Ames St 0.98. Found KOFN_PARTIAL1.
- 04:48Z: KOFN_PARTIAL1 fixed in proto/critical24.py (full ensemble only; full file beside a partial one); PREREG Op note 36; no frozen file changed. kofn_2026122400 dump is chained to the 00Z members' post array (after the last member). Public 00Z run 51476080706 (on 39a4e6030, 45 min publish limit) runs the 00Z cycle since 02:11Z: 28 of 45 jobs done at 04:50Z; publish expected ~06-07Z, before onset. 03:44Z slot pending behind it.
- 05:45Z autopilot: dry (radar 0.3 mm 05:38Z); WATCH. Found MAP_RACE1 (00Z shadow final commit updated only the status; map still 3 members) and that shadow_kofn_full.csv for 00Z was the 3-member file. Full 00Z ensemble (Turing copy): k=1 399, k=2 119, k=3 99, k=4 81; all 185 18Z likely still likely; 299 likely and 641/698 flagged in the 00Z top 3 %; 61 of 299 in STATIC_TOP3. HRRR over a District box: first cell over 2 mm ends 14Z (00Z) / 15Z (03Z, 04Z); nothing over 1 mm through 12Z; 04Z brings more rain by this afternoon (box mean 37.6 vs 28.7 mm, hours ending 05-22Z). Assabet at Maynard forecast 5.2 ft on 27 Dec 00Z (minor 5.0). NWM 03Z: Rte 56 / Leicester St ratio 1.83, P(overtop) 0.98 at 21Z.
- 05:49Z: critical24.py: roads.json path needs kn = n_members; shadow_kofn_turing.csv written beside every folder from the full Turing copy (18Z 697 rows 185/512; 00Z 698 rows 299/399); no existing freeze file changed. PREREG Op note 37. MAP_RACE1 to backlog; forecast_d3.slurm not touched during the storm; 06Z map checked by hand.
- 06:45Z autopilot: dry (radar 0.3 mm 06:40Z; nowcast 0-2 h 0.4); Flood Watch re-sent 05:53Z, in effect to 25 Dec 15Z. HRRR box read: 00Z 48 h mean 94.8, 24 h max 138.9, 6 h max 49.0, 1 h max 20.7 (25 Dec 04Z), no missing hours; 05Z 6 h max 56.6 ending 21Z (Sturbridge side). First cell over 2 mm: 14Z (00Z), 15Z (04Z, 05Z; 04Z borderline 2.0 at 13Z). Rivers: Assabet Maynard 5.2 ft forecast (minor 5.0); N Nashua Fitchburg 6.4 (6.5), Squannacook 6.4 (7.0), Blackstone Woonsocket 8.4 (9.0). NWM 04Z Rte 56 / Leicester St ratio 2.14, P(overtop) 0.99 at 21Z.
- 06:49Z: PREREG check D6 (list (c) vs headline-style ranking) and tie note written. Public 00Z run 51476080706 in its publish step since 06:36Z.
- 06:55Z: public 00Z published 06:51Z (run 51476080706): 114 likely, 63 possible, valid to 26 Dec 00Z (whole storm); most likely closures in Southbridge 20, Charlton 15, Worcester 11, Spencer 10, Bellingham 9. RERUN_GATE1 (c) on 00Z: published once, stamped. Map STORM24_00z.png sent to Mo.
- 07:45Z autopilot: dry (radar 0.4 mm, gauge-corrected 0.0; nowcast 0.7; FLASH 1.3); list (a) snapshot for public 00Z missing. HRRR 06Z box (42.00-42.74N): 48 h mean 113.1 mm vs 93.9 on 00Z; 6 h max 55.4 (18Z-00Z); more rain early (51.0 mm to 25 Dec 00Z vs 35.4); first cell over 2 mm 14Z (06Z 3.2, 00Z 2.2), 15Z (05Z); 13Z 1.3 on 06Z. NWM 05Z: Rte 56 / Leicester St 2.25, P 0.997; Ames St 1.29, 0.81; Sheehan Rd 1.05, 0.57. 00Z public vs shadow: 170 of 177 public in shadow's 698, 171 in the 00Z top 3 %; 109 of 114 public likely are shadow likely.
- 07:48Z: freeze/list_a_upto_2026122400.csv written by hand (444 rows = 3 + 73 + 191 + 177); no existing freeze file changed. Cause: forecast.yml commits with the Actions token, which fires no push workflow, and freeze24's cron has not fired at all. freeze24.yml now also runs on forecast.yml completion (workflow_run); I also dispatch by hand after each public publish and readout until onset. Backlog FREEZE_TRIGGER1.
- 08:45Z autopilot: onset read from MRMS (2-min 07:24Z Ashland; clock hour ending 08Z 3.4 mm); proposed issue 06Z, ranking run 00Z. HRRR 06Z (476 District points): mean 115.1 mm, 1 h 17.0, 6 h 55.4 (Douglas, ending 25 Dec 00Z), 24 h 134.8; 07Z slightly drier; both missed the onset showers.
- 08:53Z: verified onset myself (hour ending 08Z, District max 3.4 mm Ashland; 05-07Z max 0.3). PREREG Op note 38: issue cycle 24 Dec 06Z; ranking run 24 Dec 00Z (freeze/2026122400, 04:28Z); list (a) primary list_a_upto_2026122400 (07:48:50Z), sensitivity list_a_upto_2026122318; forecast/top3pct.csv and CRITICAL.csv copied; item 20 not run (q75 121.0 / 134.8, raw 0.898).
- 09:23Z: FC_ALLBOXES1 queued (Mo: after this storm, before 28 Dec). Nothing pushed for it.
- 09:50Z: D7 timing check written (Op note 39) and 00Z arrivals frozen (112 segments). WHY_CLOCK1 queued; MAP_RACE1 extended (map_pending unread).
- 10:51Z: 10:45Z autopilot hand-off logged. Op note 40 (D7 times from a drier run, may run late). REPEAT1, PARTIAL_HEAD1 queued; D8 not written (repeat finding not reproduced yet).
- 11:51Z: 11:45Z hand-off logged. Op note 41 (D8 00Z/06Z/shared split; overlaps verified 1240/1075/1035). REPEAT1 step 2 note added.
- 12:49Z: public 06Z live (90/36); Worcester outside all 06Z boxes (verified). Op note 42; BOX_PLACE1 queued; FC_ALLBOXES1 extended. Autopilot posted Mo the Worcester correction.
- 13:54Z: 13:45Z hand-off logged; Op note 43 (12Z HRRR core, D2 equal-area). Dispatched public 12Z (51598903663, turing=0) after the 12:50Z slot found f48 missing. ENS_COVER1, BOX_PLACE1 extended. Correction for next report: District-wide shadow vs public gap is mostly area (autopilot read, reproduce first).
- 14:51Z: Op note 44 (D9 rain volume, D10 radar-rain solve after storm end). RAINVOL_D3 not added: DISTRICT.md candidate (b) volume-preserving was already scored 27 Nov (DISTRICT_MAP_VP.md, fail: site recall 2/29). Public 12Z running with the predicted boxes.
- 15:54Z: 15:45Z hand-off logged. HRRR 12Z/13Z/14Z re-read on town mask (79.9/51.4/59.1 mm, hours ending 15Z-06Z). Op note 45 (D8 core split, D9 extended). Public 12Z run 51598903663: 18 jobs done, 14 running, 13 queued at 15:49Z.
- 16:53Z: 16:45Z hand-off logged. Op note 46: 06Z-15Z HRRR on town mask (12Z 81.0 vs 13Z-15Z 52-67 mm, common window); regulated gauges named (French R. Webster below Hodges Village/Buffumville). Public 12Z run: 29 jobs done, 14 running, 2 queued at 16:51Z. 18Z public run to be checked once 18Z f48 posts (~19:45Z).
- 17:51Z: 17:45Z hand-off logged. Franklin radar spike confirmed in repo rain.json (max_1h 25.3 > max_3h 22.3); sentinel false ACTIVE 17:29Z; not changing live alerting mid-storm, RADAR_SPIKE1 queued. Op note 47 (D9/D10 treatment). Public 12Z run: 37 of 45 jobs done.
- 18:50Z: 18:45Z hand-off logged. Sentinel ACTIVE now held by an outside-District cell (src_radar uses box max; verified in code). SENTINEL_MASK1 queued; LIT_RANK1 lead added. Op note 48. Public 12Z: 2 flood jobs left. Corrected my 17:52Z wording to Mo (cycles disagree).
- 19:49Z: 19:45Z hand-off logged. Public 12Z live 19:34Z (251/65). Public 18Z started 19:46Z by the keeper (51655535044). Op note 49.
- 20:50Z: 20:45Z hand-off logged. Spin-up memory limit verified in code (Op note 50). SPINUP_LONG1, LAB_COLD1 queued. Lead: arXiv 2611.03381 (neural-operator LISFLOOD-FP surrogate, Forli; summary only) for a bigger ensemble after 7 Jan. Public 18Z 7/45 jobs done. Sentinel back to WATCH 20:02Z.
- 21:51Z: 21:45Z hand-off logged. Op note 51. CULV_FIT1 queued. CORRECTION to earlier log lines today: the State Rte 56 / Leicester St culvert P(overtop) 1.0 readings are probably a wrong stream match (46 km2 on a 0.9 m pipe), not a real crossing at risk; do not quote it in briefs. Public 18Z 17/45 jobs done.
- 22:50Z: 22:45Z hand-off logged. Flood Warning 22:32Z-03:30Z; sentinel ACTIVE 22:41Z on it (real, not spike). Op note 52. EARLY_RISE1, ALERT_TOWNS1 queued. Public 18Z 33/45 jobs; expect publish ~01Z; 00Z f48 ~01:45Z, keeper should start it.
- 23:51Z: 23:45Z hand-off logged. Op note 53: 18Z District 612/211 (member 66), river forecasts frozen, EARLY_RISE1 paper estimate before D10. Public 18Z 40/45 jobs.
- 00:49Z: 00:45Z hand-off logged. Public 18Z live 00:43Z (163/70); Worcester out of the boxes again (verified). Op note 54. ALERT_TOWNS1, BOX_PLACE1, FC_ALLBOXES1 extended. Autopilot told Mo about Worcester coverage.
- 01:48Z: 01:45Z hand-off logged. Op note 55. 00Z f48 not posted yet (404 at 01:48Z). RANK1 local-runoff candidate noted. u122392 culvert swung 6.37 -> 1.70 with the cycle (CULV_FIT1).
- 01:50Z: OPEN_RANK_CHECK passes: proto/rank/open_rank_check.py rescoring the 58 open storms from segpd.json reproduces VOL1 step 2 arm A exactly (219 sites, 24.8 hits, 0 storms differ). RANK1 item (0) done; no held-out or 24 Dec data read.
- 02:51Z: 02:45Z hand-off logged. Keeper started forecast at 01:49Z before 00Z f48 -> re-ran 18Z, 00Z waits behind; KEEPER_F48 fixed in keeper.yml (wait for f48). Op note 56. ALERT_TOWNS1 FFW edge case added.
- 02:54Z: RANK1_TABLE (open storms only): both fixed checks pass; equal average 28.0 hits vs placebo p95 22.0 (model ranks add information to static); +3.6 pts over model, not established; ties traffic alone (traffic leads on official sites).
- 03:53Z: 03:45Z hand-off logged. Op note 57. NWPS_CAT1 queued. Advisor note (autopilot): Prof. Tao's 'middle of nowhere vs cuts off first responders' supports traffic as a consequence term, reported apart from flood physics. Public 00Z still behind the 18Z re-run. RANK1: equal3 arm, same-traffic placebo and search placebo being added to rank1_table.py; placebo seed fixed (crc32).
- 03:59Z: RANK1_TABLE updated: equal3 (model+static+traffic ranks) 37.0/200 = 18.5 %; same-traffic placebo p95 31 (max 36) vs 37; search placebo over 8 combinations p95 32 vs best 38 (0.5 % of draws reach it); not shown better than traffic alone (-1.0 to +9.4). Candidate primary arm for the RANK1 prereg: equal3.
- 04:52Z: 04:45Z hand-off logged. Op note 58. Public 00Z running (51716995545). RANK1 controls (static+traffic, once-counted model+hazard+traffic, 10 % budget, top-traffic share) being added and rerun.
- 04:58Z: RANK1 controls reproduced: static+traffic 13.0 % (equal3 beats it +0.5..+10.4); once-counted model+hazard+traffic 13.0 % (vs model -2.4..+7.7). equal3's lead leans on traffic counted twice; told Mo plainly.
- 05:49Z: 05:45Z hand-off logged. Op note 59 (EARLY_RISE1 basins and windows, before D10). RANK1 pass odds checked by 23-storm resample (SD 4.5; no-gain pass ~10 %, true +5.7 ~50 %, +8.1 ~70 %); traffic-tenth scoring added to the prereg list. Data lead essd-2026-569 parked (licence unknown). Public 00Z 13/45 jobs.
- 06:54Z: 06:45Z hand-off logged. Pass2 vs Pass1 gap reproduced (24 h 59.3 vs 46.4 mm box mean); Op note 60 makes D9/D10 Pass2 and marks the Pass1 rows superseded. 00Z District 7 of 8 (m1 post failed; not rerun mid-storm). MassDOT feed returns 1 item since 23 Dec (EVENTS_FEED1). RAIN_PASS2, POST_FAIL1 queued. Public 00Z still running.
- 07:59Z: 07:45Z hand-off logged. EVENTS_FEED1 was our parser (feed wraps events); fixed live 07:56Z, first poll 2 items 1 new. Op note 61 corrects Op note 60, adds the 10 % basin-area rule for EARLY_RISE1, D9 Pass2 read. BASIN_AREA1 queued.
- 08:56Z: 08:45Z hand-off logged. EVENTS_FEED1 part 2: live_feeds massdot_events now uses shared proto/massdot_parse.py; raw copy saved when raw/ empty; loss sized (77 % of polls since 21 Oct dropped events); notes in MASSDOT_CHECK.md, RESULTS.md and their generators; SUSPECT_ROWS.md. Op note 62.
- 09:23Z: Mo asked to drop the boxes (via coordinator). SWITCH_D3_PREREG.md written before any 24 Dec flood report: 7 checks. Equal-area numbers reproduced: inside public boxes District 55/146/145/298 vs public 37/114/90/251 (holds 96 % of public likely).
- 09:27Z: FINE1M_FLAGGED queued after 7 Jan (PLAN 10b, BACKLOG); RESULT_P1 20->10 m same-closure 94.6-100 % (L1 94.6 %).
- 09:49Z: 09:45Z hand-off logged. Public 00Z live (160/61); public 06Z running. Op note 63 (old members, lost soil memory sized, rivers). SWITCH_D3 Amendment 1 (newest-run split; SPINUP_LONG1 dependency with onset rule). HEAD_AGE1 queued.
- 09:49Z: SWITCH_D3 check 1 passes (95.6-97.8 %); check 2: District-only likely inside boxes mostly away from the outer 1 km (16-47 % near edges), so not mainly edge inflow by that measure; stream-entry split next.
- 10:50Z: 10:45Z hand-off logged. Op note 64 (District 589->68 causes; newest-run split 185/185, 294/299, 598/611, 639/697; D10 expectation). KOFN_FULL1 dumps queued for 18Z/00Z/06Z. OBS_FILL1, SHADOW_KIND_TEXT queued.
- 11:28Z: plan changed (coordinator, after Mo's call): learned ranking is the main line; physics tweaks stop. PLAN_3WEEKS.md and figure rewritten. Data notes: D4-6 test-only by PROTOCOL T-2 and has class-default traffic, so training is District 3 dev + open (392 sites); street-drainage share 65 of 292 confirmed (MISS1), with 73 % of misses at street locations.
- 11:28Z: LEARN1 stop rule written before any run (must beat static hazard + traffic, interval excluding 0, else say the road is not working). Reports open with one plain right-road / wrong-road line (Mo asked for the truth).
- 2026-12-25 11:42Z DRAIN_EST1/2 done: both fail their bars; not in LEARN1; 38-town search: none public, 9 behind coalition password; PIPES_VIEWERS1 queued low.
- 2026-12-25 11:48Z hand-off logged: PAST1 lead (history of labels on the same road: exploratory 31.2% label-level; model adds nothing on top of history there), LEARN1 fold fix + PAST controls + power line, D11 split. Op note 65 written 11:52Z.
- 2026-12-25 12:50Z hand-off logged: non-SCF leak confirmed (curated label from SCF, LSR wind); label Amendment 1, stop-rule edit (best of static+traffic and traffic), power line, Op note 66. GROUND_LAG1 queued.
- 2026-12-25 13:07Z morning brief pick: pages_deploy 3 fails (in-progress deployment, transient; latest deploy 13:00Z success) -> PAGES_RETRY1; Sentinel 01:29Z rebase conflict -> SENTINEL_PUSH1. Site current.
- 2026-12-25 13:49Z hand-off logged: LABEL_PLACE1 (midpoint labels, verified place_roads fallback) -> Amendment 2 + Op note 67; LABEL_MORE1 to backlog.
- 2026-12-25 14:49Z hand-off logged: STORM_TAIL1 built on branch storm-tail1 (merge at rule-3 end); pipe-map placebo control added to LEARN1; Op note 68 (rivers, Northbridge peak 8.88 frozen).
- 2026-12-25 15:47Z rebuild-flow (rebuild branch, max-parallel 10) + forecast.yml matrix (max-parallel 14) > the account's 20 concurrent jobs: risk that a live cycle waits. Rebuild session (session_01R7LGNfAg7xWQPgUxxVDWoh) said: if it slows live jobs, cancel rebuild-flow and tell it. Watch at the 18Z cycle (~19Z).
- 2026-12-25 15:48Z hand-off logged: SENTINEL_PUSH2 (my 13:07Z bug; status.json stuck 12:58-15:51Z; fixed 35b002da4, first good commit 15:51Z, Issue #16 open until next run closes it); Op note 69; GROUND_LAG2 merged into GROUND_LAG1; WET_START1 backlog.
- 2026-12-25 16:50Z hand-off logged: shadow wording fixed (3x -> 20-60 % in boxes, not scored); WEBGL_MSG1 fixed; RIVER_AHEAD1 to build on storm-tail1; Op note 70; river gate not pursued (few river-tail labels); literature lead arXiv 2312.11754 not added as an arm.
- 2026-12-25 17:49Z hand-off logged: Op note 71 (Route 117 Lancaster dated claim before 22Z); STORM_TAIL1 carry-over fix; 28 Dec coverage notes; HOLLOW_FLAG1 and COVER_TEXT1 queued.
- 2026-12-25 18:49Z hand-off logged: FREEZE28 built (dry run on 26 Dec 12Z readout); D12 written (Op note 72); forecast.yml schedule slots 14:40/16:10/17:50Z skipped by GitHub, 12Z already published, keeper in progress for 18Z; outlook refreshes only with forecast runs (stale limit 20:51Z). HEADLINE_EXPIRE1 queued.
- 2026-12-25 19:48Z hand-off logged: ALERT_BADGE1 built on storm-tail1 (b293691a3); 28 Dec Op note 3 (NWS 2:15 PM, NBM chances, ground check); LEARN1: ties get average ranks, road-length control.
- 2026-12-25 20:48Z hand-off logged: LEN_BUDGET1 written into LEARN1 rules and Op notes (24 Dec 73, 28 Dec 4). 18Z public quiet (0); no slot contention seen (quiet cycle has no matrix).
- 2026-12-25 21:55Z hand-off logged: ALERT_SPAN1 built; storm-tail1 merged live 21:56Z (rain over; text wrong in public); sentinel WATCH with river warnings 21:58Z; Op note 74 (18Z District 9 possible: 3 hollows, 6 storm water); 28 Dec Op note 5; RIVER_CUT1 (old model uses 60 m notches).
- 2026-12-25 23:09Z hand-off logged: 18Z District 9 likely on 0.0 mm (3 hollows, 6 storm water); SWITCH_D3 Amendment 2 check 8 (dry cycle) written before any report; DRY_CYCLE1, BURN_HOLE1 to backlog; outlook headline to recheck after the 00Z run.
- 2026-12-26 00:08Z hand-off: not idle (last model commit dc5a5b397 23:22Z rebuild branch; main 860048d76 23:10Z). Rebuild probe at Blackstone/Millbury Aug 2021: outfalls moved 25 ha to 400 ha, peak 35.6 to 44.2 vs 65 measured (one gauge, one storm; 3% not run, 26.8% stands); PIPE_OUT1 to backlog, owned by the rebuild. Sentinel ACTIVE at 00:00Z from the Bellingham/Blackstone river Flood Warning coming into force (to 06Z); rule 3 storm end uses radar only, unchanged. NWS/USGS pages not read by the autopilot. Turing running, needs_mo false. Thread: the 23:50Z forecast slot was skipped by GitHub, so the outlook (21:18Z, old code) still read Fri-Mon; forecast dispatched at 00:09Z to refresh it.
- 2026-12-26 00:20Z outlook refreshed 00:12Z by the dispatched run: headline now 'Heavy rain possible Mon, up to 54 mm in a town; NWS Flood Warning in force to Sun 1 AM'; Fri-Sun marked alert-only. ALERT_SPAN1 confirmed live.
- 2026-12-26 00:48Z hand-off: not idle (106ca5faa 00:10Z rebuild). Radar max 0.3 mm/1 h 00:28Z; sentinel ACTIVE on river Flood Warnings only; Woonsocket 9.19 ft (minor 9.0), Northbridge 8.33 ft, Assabet 4.28 ft (fcst 5.0). Public forecast quiet, 0 segments. Turing running (22:59Z). RIVER_WINDOW1, FLAT_RIVER1, SOIL_DELAY1 added as rebuild-owned. Fixed-hour check of the 24 Dec gauge reads: Op note 75 (only EARLY_RISE1, by design). 26.8% stands.
- 2026-12-26 01:48Z hand-off: not idle (d66f25141 01:42Z rebuild). Radar max 0.3 mm/1 h 01:28Z; sentinel ACTIVE on river Flood Warnings only (Bellingham/Blackstone to 06Z; Assabet/Sudbury 26 Dec 11Z to 27 Dec 06Z); public forecast quiet, 0 segments on 0.0 mm. Outlook Mon 28 Dec 48.6 mm mean, 54.3 mm max, 73 towns, WPC marginal. Turing running 01:06Z. SNOW_JUDGE1 added and RIVER_WINDOW1 detail (rebuild-owned). Next here: 28 Dec Op note from the 06Z outlook; FREEZE28 dry-run check on the 26 Dec 12Z readout. 26.8% stands.
- 2026-12-26 03:02Z hand-off: not idle (f65c0a96c 02:52Z rebuild). Radar 0.2 mm/1 h 02:20Z; sentinel ACTIVE on river Flood Warnings; Woonsocket 9.29 ft rising (minor 9.0), Northbridge 8.07 falling, Assabet 4.37 rising. Outlook Mon 28 Dec unchanged. Turing running. LEN_BUDGET1 controls reproduced (length 24.4/17.8, length x traffic 35.6/15.6, old model 17.3/12.7, traffic 34.4/6.4) and written into the LEARN1 rule (PLAN_3WEEKS item 6, edit 03:04Z). Rebuild-owned backlog: FAIR_LENGTH1, LOOK19_CONTROL, WHOLE_OPEN_JOB0, RIVER_LOSS1. 26.8% stands.
- 2026-12-26 03:50Z hand-off: not idle (rebuild ad2ff11b0 03:41Z). Radar 0.0 mm 03:16Z; sentinel ACTIVE on river warnings only; Woonsocket 7020 cfs rising, Maynard 774 rising, Northbridge 2140 falling. 00Z District shadow 1 of 8 in (0/0). Outlook 03:28Z Mon 46.7 mm mean, 49.3 max, 73 towns. Turing running 01:47Z. LEARN1 length control corrected (log10 cars error was mine): reference = committed length 24.4/18.4, length x raw cars 33.3/21.3, length x log10 cars 35.6/15.6; traffic-fair bar 21.3 %. 26.8% stands.
- 2026-12-26 04:50Z hand-off: not idle (5311ace55 04:49Z rebuild). Radar 0.0; sentinel ACTIVE on river warnings (Bellingham/Blackstone to 09:45Z; Assabet/Sudbury 26 Dec 11Z-27 Dec 06Z). Woonsocket 7010 cfs level, Northbridge 2060 and Millbury 976 falling, Maynard 799 rising. 00Z public and District shadow both 0/0 on 0.0 mm. Outlook 03:28Z unchanged. Turing running 03:54Z. Rebuild-owned: MARKS2010_FLOW1, BASE_FALLBACK1. Thread: rule-3 end computed 26 Dec 03:00Z from archived MRMS (Op note 76). 26.8% stands.
- 2026-12-26 06:09Z hand-off: not idle (rebuild c142bfc1f 06:07Z; main 99e2d22af 04:55Z). Radar 0.0 06:02Z; sentinel ACTIVE on river warnings only. Public forecast quiet. Outlook 03:28Z unchanged. Turing running. DRY_CYCLE1 second example: 26 Dec 00Z District shadow, 8 of 8, 4 likely / 5 possible on 0.0 mm, all from the two oldest members (25 Dec 06Z, 12Z). Plan: count a member's closure only if District rain after issue >= 2 mm in that member. 26.8% stands.
- 2026-12-26 06:48Z hand-off (autopilot 07:05Z): its 06:46Z 'placeholder' post was its mistake, ignored. Not idle (c142bfc1f 06:07Z rebuild; main 24691a901 06:10Z). Radar 0.0; sentinel ACTIVE on river warnings only; public 00Z quiet; outlook unchanged; Turing running. Rebuild-owned: SOIL_LIMIT_RULE1, CULVERT_REREAD1. Thread: D10 solve running on Turing since 05:04Z. 26.8% stands.
- 2026-12-26 07:50Z hand-off: not idle (rebuild 88a6c7bbe 07:43Z). Radar 0.0; sentinel ACTIVE on river warnings only; public 00Z quiet; outlook Mon up to 49 mm; Turing running 06:01Z. DRY_CYCLE1 replays pass a-c (reproduced). MID_STORM1 + HOLLOW tag built (Amendment 4), replays queued. 26.8% stands.
- 2026-12-26 08:50Z hand-off: not idle (main 3971d549f 07:51Z; rebuild 88a6c7bbe 07:43Z). Radar 0.0; sentinel ACTIVE on river warnings only; Maynard 867 cfs rising, others falling; public 06Z quiet; outlook Mon 46.7/49.3 mm, 73 towns. Turing running. Amendment 4 replays: (d) FAILED on 25 Dec 06Z (3 lost) and 12Z (2 lost); Amendment 5 written and built; replay 3 queued. Rebuild-owned: WORC_BLIND1. 26.8% stands.
- 2026-12-26 09:51Z hand-off: not idle (main e2a9e3ef1 08:51Z; rebuild e4f673756 09:21Z). Outlook 09:33Z: Mon 28 Dec 50.4 mm mean, 59.7 max (Wayland), 6 h 29.5, 73 towns, WPC slight, NWS Flood Watch. Public 06Z quiet; District 06Z 0/0. Turing running. Amendment 5 replays reproduced (strict d fails, changed d passes). D10 done: 10 roads on radar rain (Op note 78). SWITCH_D3 cannot pass before Monday (check 3 needs reports); FC_ALLBOXES1 ships. SPREAD_ARM1 backlog. 26.8% stands.
- 2026-12-26 10:50Z hand-off: not idle (main a17d4fd34 09:56Z; rebuild 38972a69f 10:47Z). Radar 0.0; sentinel WATCH 10:36Z on river warnings; Maynard 4.65 ft rising, Woonsocket 8.79 and Northbridge 6.92 falling. Public 06Z quiet; District 06Z 0 likely / 4 possible on 0.0 mm. Outlook unchanged. Turing running. FC_ALLBOXES1 review items 1-3 done (per-road left count, same-cycle keep, one-line note + ui_check). WEBGL in start() and HEADLINE_EXPIRE1 live case logged. 26.8% stands.
- 2026-12-26 11:50Z hand-off: not idle (main f30938561 10:57Z; rebuild 5e8b7f0e7 10:52Z). ui_check 11:11Z failed both all-boxes shots (likely served the older a17d4fd34 page; version now recorded). Fixed fc-other visibility with the flood window and tick box, and agree restore (06e892477). Outlook 09:33Z: Mon 52.4 mm mean, 61.5 max (Wayland), Flood Watch 28 Dec 12Z-29 Dec 12Z; ground wet. Gauges: Woonsocket, Northbridge falling; Maynard 897 cfs rising. Sentinel ACTIVE 11:16Z on river warnings. Rebuild-owned: DAM_HOLD1. Advisor note (3 Nov minutes): validation first, then parametric study; never mix ranking and yes/no; name limits. Literature lead: Casado-Rodriguez et al. 2026 HESS 30 4629 (reservoir operation benchmark, 164 US reservoirs), via summary only. The autopilot run installed shapely, pyproj, playwright-core in its own sandbox and removed them; no result uses them. 26.8% stands.
- 2026-12-26 12:53Z hand-off: not idle (main 06e892477 11:52Z; rebuild 6c280f8ad 12:42Z). Radar 0.0; sentinel ACTIVE on river warnings; Maynard 4.70 ft rising (minor 5.0); Woonsocket 8.56, Northbridge 6.64 falling. Public 06Z quiet; District 06Z 0/4 on 0.0 mm. Outlook 09:33Z: Mon 50.4 mean, 59.7 max. GitHub runners still slow: n27 (06e892477) not deployed yet, ui_check waits on it. SPREAD_ARM1 made ready (NBHD env); HAZ_V1 to backlog. Monday's heavy rain falls after the 12Z and 18Z windows; first full cycle Sun 00Z. 26.8% stands.
- 2026-12-26 13:50Z hand-off: not idle (main 4e5224ad3 12:54Z; rebuild 6c280f8ad 12:42Z). Sentinel ACTIVE 13:45Z on alerts only (Assabet/Sudbury river warning to 27 Dec 05Z; Flood Watch 28 Dec 12Z-29 Dec 12Z). Outlook 09:33Z unchanged. Turing running 13:35Z. Thread: n27 deployed (4e5224ad3 at 13:38Z, a2d8a47fd 13:49Z); ui_check dispatched. Rebuild-owned: EDGE_ROADS1. 26.8% stands.
- 2026-12-26 13:54Z LEARN1_PREREG.md written (all rules in one place; model, inputs, folds, pass rule; key = rebuild fc01b7d7 + Amendments 1-2, Amendment 1 only + flagged midpoints if readers not done by 27 Dec 18Z). Nothing run.
- 2026-12-26 14:51Z hand-off: not idle (rebuild b389ade95 14:49Z; main 0eba62990 13:54Z). Radar 0.0; public 12Z quiet (4.1 mm max to 28 Dec 12Z); outlook 14:19Z Mon 50.4/59.7 mm, 73 towns, Flood Watch; Maynard 4.74 ft rising, others falling; Turing running. ui_check 14:11Z on n27: other-box roads and town notes pass; slider probe could not reach a 7 Nov test cycle -> debug-only forced frame + tick-box check (n28). LEARN1 Amendments 1 (no-water arm B, wet-metres arm C) and 2 (LABEL_MORE1, one shared key). 26.8% stands.
- 2026-12-26 15:54Z hand-off: not idle (main 33e5a9ebe; rebuild 7072607e8 15:43Z). ui_check 15:06Z on n28 PASSES the all-boxes checks on phone and desktop (other-box roads, notes, slider in/out/back, tick box); only problem an overview.png screenshot timeout. FC_ALLBOXES1 is ready for Monday. DESIGN_EAST1 queued (6 eastern tiles). Found DISTRICT_EAST1: the District run box also stops at 206 km. Public 12Z quiet; District 12Z 0/0; outlook unchanged; Turing running. 26.8% stands.

- 17:13Z 26 Dec: LEARN1 key built (65 sites, 13 official) with two blind readers; EAST_BOX1 built and replayed, GitHub test running; D10_RANK1 queued; uncomputed-roads rule in the Dec 24/28 PREREGs; DISTRICT_EAST1 corrected to 11.4 %.
- 18:55Z 26 Dec: 18:55Z hand-off logged. EAST_BOX1 passed checks (a)-(d); going live held for Mo (auto mode stopped the live push in an unattended turn). EDGE_STRIP1 backlogged.
- 19:58Z 26 Dec: 20:05Z hand-off logged. design_v1f identical to v1e: pin not the cause (my 18:55Z explanation wrong); edge effect; join column design_v1g queued. 28 Dec outlook 39.7 mm mean, Natick 47.8, 49 towns (Op note 7). EAST_BOX1 still waits for Mo.
- 20:53Z 26 Dec: 20:55Z hand-off logged. design_v1g join check passes (98.9 / 98.2 %), deepest-tile east file written (after-seeing choice). D10_RANK1 dump lost ids >= 45,099: fixed, retry queued; 24 Dec Op note 80 tie rule. Woonsocket jump and Army Corps dam feed backlogged. EAST_BOX1 still waits for Mo.
- 21:50Z 26 Dec: 21:55Z hand-off logged. Outlook up: 55.1 mm mean, Wayland 61.3 (28 Dec Op note 8). D10_RANK1 passes (820 above 0); 24 Dec Op note 81 (fill 533 / 44,279; 10 deep-at-onset roads). EAST_BOX1 still waits for Mo.
- 22:49Z 26 Dec: 22:55Z hand-off logged. Quiet: radar 0, public and District 18Z 0/0, outlook 55.1 mm mean (Wayland 61.3). Freeze folders 2026122612 and 2026122618 present (CRITICAL, FREEZE, top3pct); 27 Dec 00Z to be checked. NEVER4 fallback wording ready (not live). DAM_FEED1 low.
- 23:49Z 26 Dec: 23:55Z hand-off logged. Quiet: radar 0, nowcast 0, public 18Z 0 likely (11.8 mm mean to 28 Dec 18Z). 27 Dec 00Z cycle (first with most of Monday rain) not out yet: check its public, District and top3pct freeze files and missing hours when it lands.
- 00:49Z 27 Dec: 01:05Z hand-off logged. Quiet: radar 0; public 18Z no closures, no missing hours; outlook 21:32Z unchanged (55.1 mm mean, Wayland 61.3). 27 Dec 00Z cycle not in the repo yet; freeze check waits for it.
- 01:48Z 27 Dec: 01:50Z hand-off logged. Quiet: radar 0; public 18Z 0 likely; outlook 01:31Z (NBM 19Z) 28 Dec mean 55.1 mm, Wayland 61.3, storm total mean 57.8. 27 Dec 00Z cycle not landed yet. New backlog DESIGN_X_RAIN1 (lead).
- 02:52Z 27 Dec: 03:05Z hand-off logged. Autopilot read HRRR 00Z directly: mean 59.7 mm to 29 Dec 00Z, max 81.9 near Webster/Oxford, up to 53 mm in the last 6 h; over the gate. The 00Z forecast run (GitHub 52044110782) has sat queued since 02:25Z; when it lands: freeze files, missing_hours, rain vs these numbers, count roads still rising at the last frame (28 Dec Op note), compare with NBM.
- 03:53Z 27 Dec: 04:05Z hand-off logged. District 00Z: 0 likely / 33 possible, floor only (rain heaviest at the last hour); 28 Dec Op note 9. Public 00Z run in progress on GitHub (jobs running since about 03:xxZ after a queue); freeze28 runs queued, 2026122700 folder not written yet; 06Z will wait behind 00Z (same concurrency group).
- 04:55Z 27 Dec: 05:00Z hand-off logged. SLOTS1 confirmed in part: 00Z public flood jobs 12 running / 13 queued, rebuild_flow 6 running / 13 queued, flood jobs started 1.5 h after gate; ask for the rebuild to cap at 4 machines is in BACKLOG (cannot message it from here). FREEZE_B1 built (28 Dec Op note 10). 2026122700 freeze present.
- 05:50Z 27 Dec: 05:50Z hand-off logged. Public 00Z run still running on GitHub (33 jobs done, 12 running, none queued); one forecast run pending behind it (same concurrency group, newest pending kept). Rivers falling (Maynard 944 cfs). Outlook unchanged.
- 06:57Z 27 Dec: 07:00Z hand-off logged. Public 00Z run: 36 of 40 flood jobs done, last 4 started 05:26-05:43Z (about 1.5 h each), so publish near 07:30-08:00Z, about 8 h after the cycle (gate 02:36Z, first flood jobs 03:53Z). One forecast run pending behind it; its due step picks the newest full cycle when it starts. SLOTS1: rebuild now on up to 14 machines (autopilot read); the ask to cap at 4 until 29 Dec 12Z stands in BACKLOG for the coordinator to pass on; 27 Dec 12Z (first full-storm cycle) must start flood jobs within 15 min of its gate. DESIGN_X_RAIN1 support noted.
- 07:53Z 27 Dec: 08:00Z hand-off logged. Public 00Z landed 07:20Z (0 likely, 39 possible, no missing hours). TAIL_D3 confirmed (nf 721 vs 793), not fixed mid-test: 28 Dec Op note 11, SWITCH_D3 note. COVER_TEXT1 backlogged. NEVER4 stays the 18Z fallback.
- 08:50Z 27 Dec: 09:00Z hand-off logged. 06Z public run moving (gate 07:59Z, flood 08:01Z). HRRR 06Z 65.7 mm mean to 29 Dec 06Z; same hours as 00Z lower (51.8 vs 57.8). 28 Dec Op note 12 (floors, same-hours rule). CYCLE_AGREE1 backlogged.
- 09:52Z 27 Dec: 10:00Z hand-off logged. District 06Z: 28 likely / 128 possible (first likely for this storm), freeze 2026122706 present. SAME_LIST1 noted; MAP10_28 control lists (e) and (f) frozen before rain (28 Dec Op note 13, 24 Dec Op note 82). DESIGN_X_RAIN1 to top of after-storm queue.
- 10:50Z 27 Dec: 11:00Z hand-off logged. Public 06Z run: 31 jobs done, 14 running (last started 10:39Z, about 1.5-2 h each), so it should publish about 12:30-13:00Z, before the 12Z cycle's gate (about 14Z); a pending run waits behind it. No forecast run cancelled (rule). FINE_CASE1 is the rebuild's; no separate 1 m test here.
- 11:56Z 27 Dec: 12:00Z hand-off logged. Public 06Z run 37 of 45 jobs done, 8 running. rebuild-flow has 12 machines running (above the 4 asked); 12Z gate about 14Z; nothing cancelled. 28 Dec Op note 14 names the rebuild frozen list (a581a739f, order.csv). INLET1 backlogged.
- 11:57Z 27 Dec: COVER_TEXT1 built and checked on a branch (not live).
- 12:55Z 27 Dec: 12:50Z hand-off logged. Public 06Z landed 12:33Z: 9 likely / 44 possible, 2 of 8 members reach the storm (COVER_TEXT1 line correctly not shown); 28 Dec Op note 15. NONROAD1 list built (672 paths, check (a) passes, (b) pending).
- 13:26Z 27 Dec: coordinator note (weekly review): LEARN1 handed to the rebuild (docs/proto/rank/LEARN1_HANDOVER.md); BACKLOG queue top refreshed (old lines marked finished/parked, none deleted); PLAN_3WEEKS revision line.
- 13:55Z 27 Dec: 14:00Z hand-off logged. HRRR 12Z wetter over the same hours (+14-18 %), peak moved north to Ashburnham (28 Dec Op note 16). 12Z public gate started 13:54Z. MEASURE.md note: held-out intervals should draw 20 weather storms, not 23 entries.
- 13:58Z 27 Dec: 12Z public run: gate done about 13:55Z, first flood jobs 13:55:47Z (within 15 min: pass). 14 flood jobs running, 26 queued; no rebuild jobs running. Boxes moved north with the rain (b1 x 157-177 km, y 924-944 km; b2 Fitchburg/Leominster; b4 north-central; b3 south).
- 14:21Z 27 Dec: EAST_BOX1 live on Mo's yes (14:20Z, relayed by the coordinator). Selftests pass; 06Z and 12Z replays give identical boxes. 28 Dec Op note 17.
- 14:53Z 27 Dec: 15:00Z hand-off logged. 12Z public run still computing (see counts in the next entry); its freeze, missing hours, members reaching the storm and footpaths among likely roads to be checked when it lands; EAST_BOX1 first used from 18Z.
- 15:54Z 27 Dec: 16:00Z hand-off logged. District 12Z: 114 likely / 229 possible (3 of 8 members reach the storm); 8 paths among the likely. 28 Dec Op note 18, including the map-switch decision: no switch for Monday. Public 12Z still computing.
- 16:51Z 27 Dec: 17:00Z hand-off logged. OUTLOOK_SEAM1 guard built and checked, NOT live: auto mode stopped the push in an unattended turn; waits for Mo; 28 Dec Op note 19.
- 17:51Z 27 Dec: 18:00Z hand-off logged. 12Z public run 42 of 45 jobs done. 28 Dec Op note 20 (NBM 17Z; expected landing times; 28 Dec 06Z probably the last public map before the heaviest block). OUTLOOK_QUEUE1 backlogged. OUTLOOK_SEAM1 fix still waits for Mo.
- 18:56Z 27 Dec: 19:00Z hand-off logged. Public 12Z: 21 likely / 45 possible. 28 Dec Op note 21. SPREAD_ARM1 spreading-off member queued for 12Z. WINTER_SPREAD1 backlogged.
- 19:53Z 27 Dec: 20:00Z hand-off logged. 28 Dec Op note 22 (HRRR 18Z 93.5 mm; reading note on spreading vs wet ground). WET_RAW1 backlogged, not run for Monday (slurm frozen mid-test). 18Z public run not started yet.
- 20:49Z 27 Dec: 21:00Z hand-off logged. Spreading-off 12Z: 82 roads closed, all inside the live 301. top3pct reads shadow runs by name; 3 % lists for spreadoff 12Z/18Z and the 18Z member queued. 28 Dec Op note 23. REPORT_SPLIT1 backlogged.
- 21:51Z 27 Dec: 22:00Z hand-off logged. 28 Dec Op note 24 (RIVER_LATE1 separate river count, gauge file frozen; spreadoff 12Z 3 % list passes checks, frozen, reading note; GFS range). WARN_END1 and RFC_FIM1 backlogged.
- 22:51Z 27 Dec: 23:00Z hand-off logged. 28 Dec Op note 25 (District 18Z 313/74 explained by the count rule; reading rule; freeze-gap addenda for 2 roads; spreadoff 18Z list frozen). KOFN_REACH1, FREEZE_GAP1 backlogged. 00Z spreadoff waits for its HRRR.
- 23:39Z 27 Dec: OUTLOOK_SEAM1 guard put live on Mo's yes (23:38Z).
- 23:55Z 28 Dec: 00:00Z hand-off logged. LABEL_WORDS1 fixed (whole-word ice; tree/wire impassable rule), op notes 26 (28 Dec) and 83 (24 Dec). OUTLOOK_SEAM1 B rethink backlogged.
- 00:52Z 28 Dec: 01:00Z hand-off logged. OUTLOOK_SEAM1 cut widened (5 mm and 20 %), applied to the 00:39Z outlook.
- 00:53Z 28 Dec: 28 Dec Op note 27 (public 18Z 66/13; coverage gap). BOX_KEEP1, KOFN_EDGE1 backlogged.
- 01:50Z 28 Dec: 02:00Z hand-off logged. Spreadoff 00Z member and 3 % list queued. 28 Dec Op note 28 (HRRR 00Z 74 mm; likely count cannot fall; 00Z member expected 100-200). KOFN_STALE1 backlogged.
- 02:54Z 28 Dec: 03:00Z hand-off logged. 28 Dec Op note 29 (correction to Op note 25 NBM read; NBM by run). NBM_ROWS1 backlogged.
- 03:53Z 28 Dec: 04:00Z hand-off logged. 28 Dec Op note 30 (District 00Z 332/57; 00Z member 211, a miss of the 100-200 guess; rule-4 clock about 11Z). freeze28 dispatched; shadow_kofn for 00Z waits for the map. Backlog KOFN_STALE1 update, KOFN_PARTIAL_TEXT1.
- 04:52Z 28 Dec: 05:00Z hand-off logged. 28 Dec Op note 31 (river crests earlier; spreadoff 00Z 35/211 frozen; check (i) reading; FREEZE_GAP1 00Z addendum). Spreadoff 06Z queued behind the live 06Z member 0. SHIFT_ARM1 backlogged.
- 05:49Z 28 Dec: 06:00Z hand-off logged. HRRR 03Z/04Z 2-7 mm wetter than 00Z to 21-22Z; public 00Z not landed yet (due ~06:30-07:20Z); spreadoff 06Z waits on the live 06Z member 0. SEALED_FILES1 backlogged for the rebuild.
- 06:54Z 28 Dec: 07:00Z hand-off logged. 28 Dec Op note 32 (public 00Z 70/6; 31 roads left the boxes, none shown dry). LEFT_ALL1 built and tested, not live (auto mode stopped the push; waits for Mo).
- 07:50Z 28 Dec: 08:00Z hand-off logged. 28 Dec Op note 33 (onset earlier than 11Z; ranking run 00Z expected; rain back up to 68-95 mm; likely floor 312 rebuilt). Forecast workflow had not run since 03:26Z; started one at 07:49Z for the 06Z cycle (another start at 07:49:40Z ran first).
- 08:51Z 28 Dec: 09:00Z hand-off logged. 28 Dec Op note 34 (corrects 33: onset over the town mask; hour ending 08Z masked max 0.9 mm; deadline rules; rule 4 as written). Public 06Z workflow waiting for a runner since 07:49Z. SENTINEL_MASK1 not built mid-storm.
- 09:14Z 28 Dec: LEFT_ALL1 put live on Mo's yes (09:13Z); current status updated (16 -> 30 roads named).
- 09:50Z 28 Dec: 10:00Z hand-off logged. 28 Dec Op note 35 (ranking run: primary 06Z, sensitivity 00Z; 06Z k-of-n partial; floor 344). WET_LIST1 backlogged. Public 06Z run 22 of 45 jobs done.
- 10:48Z 28 Dec: 11:00Z hand-off logged. 28 Dec Op note 36 (onset hour ending 10Z: ranking run 06Z; late items labelled; District 06Z 345/49; addendum; power note; river pre-rise copy).
- 11:57Z 28 Dec: 12:00Z hand-off logged. 28 Dec Op note 37 (second onset reading 11Z; gauge-corrected rain lower; NBM 81 mm town mask). ARCH_WIN1 backlogged. Public 06Z: 41 of 45 jobs done. Literature scouting: nothing to test.
- 12:55Z 28 Dec: LEFT_ALL1 re-applied to the public 06Z status (Mo's 09:13Z yes): left 22 -> 42 roads, none likely now; only town_coverage changed.
- 12:55Z 28 Dec: 13:00Z hand-off logged. 28 Dec Op note 38 (public 06Z 79/13, boxes moved south; LEFT_ALL1 42 roads; where-uncertainty). EDGE_STRIP1 evidence added.
- 13:54Z 28 Dec: 14:00Z hand-off logged. 28 Dec Op note 39 (rain; freeze untouched; counts written ahead of the 12Z District run). Spreadoff 12Z queued behind the live 12Z member 0. LOOKUP1 and rebuild note backlogged.
- 14:53Z 28 Dec: 15:00Z hand-off logged. 28 Dec Op note 40 (radar ahead of the ranking run in light rain; HRRR 12Z wettest in the east; rule 2 close about 29 Dec 22Z; gauges below flood; alert caveat). WARN_END1 widened to three faults (after the storm). Rebuild: 7 of 53 sealed parts in.
- 15:55Z 28 Dec: 16:00Z hand-off logged. 28 Dec Op note 41 (radar still light; HRRR main block steady 51-54 mm; LOOKUP1 estimate for the 12Z member written ahead). LOOKUP1 check (b) not passed so far. Rebuild 8 of 53.
- 16:52Z 28 Dec: 17:00Z hand-off logged. 28 Dec Op note 42 (District 12Z 456/68; misses logged). NWS outage dropped all warnings at 16:40Z; NWS_HOLD1 built and tested (local branch nwshold1), push stopped by auto mode; asked Mo.
- 17:50Z 28 Dec: 18:00Z hand-off logged. 28 Dec Op note 43 (radar correction; amount on track, place not; rivers rose, West Groton added; NWS outage was one reading). Gauge file copy saved.
- 18:54Z 28 Dec: 19:00Z hand-off logged. 28 Dec Op note 44 (main block starting; place still moving; D10 radar-rain run named for this storm). Public 12Z not landed at 18:43Z.
- 19:55Z 28 Dec: 20:00Z hand-off logged. 28 Dec Op note 45 (radar 18 % under the ranking run; HRRR 18Z lower; scoring definitions fixed; RANKDUMP28 queued; public 12Z slow, last box run in its flood step since 19:22Z). FWD_SCORER1 backlogged.
- 20:55Z 28 Dec: 21:00Z hand-off logged. RANKDUMP28 passes. List d full static ranking rebuilt (first 1,353 match). Tie and repeated-report rules fixed in 28 Dec Op note 46 and 24 Dec Op note 84. Site ACTIVE since 19:59Z on an areal Flood Warning. French River at Webster above action stage.
- 21:53Z 28 Dec: 22:00Z hand-off logged. 28 Dec Op note 47 (radar 26 % under the ranking run; eastern band in HRRR 20Z; District 18Z 375/51 with 7 of 8; member 4 post retried; length-budget stop rule fixed).
- 22:56Z 28 Dec: 23:00Z hand-off logged. 28 Dec Op note 48 (radar 34 % under the ranking run; storm heading for about 57-61 mm; District 18Z complete 393/46; D10 reading rule; D10 count written ahead). SPREAD_SCALE1 backlogged.
- 23:56Z 29 Dec: 00:00Z hand-off logged. 28 Dec Op note 49 (Pass2 correction: ranking run 17 % too wet over 13-22Z, not 34 %; storm total about 61-63 mm; D10 count revised 20-75). RADAR_PASS2 backlogged.
- 00:00Z 29 Dec: FWD_SCORER1 scorer built (proto/forward_score.py), selftest ok; RANKDUMP24 queued; report collector still to build.
- 00:01Z 29 Dec: FWD_SCORER1 collect step built and tested on 14-15 Dec labels; op notes 86 (24 Dec) and 51 (28 Dec).
- 00:02Z 29 Dec: 24 Dec report-window gap found (archive labels start 10Z, rule window 00Z); plan written as 24 Dec Op note 87; WIN24_GAP1 backlogged.
- 00:09Z 29 Dec: WIN24_GAP1 supplementary labels pass ran (Actions, success), file committed unread; source flags checked at read 1.
- 00:51Z 29 Dec: 01:00Z hand-off logged. SNAP_SCORE1 fixed (source points; op notes 89 / 52). RANKDUMP24 passes. Supplementary 24 Dec pass re-run to keep raw LSR rows.
- 00:57Z 29 Dec: 24 Dec supplementary pass re-run, raw LSR side file committed unread.
- 01:51Z 29 Dec: 02:00Z hand-off logged. LSR_ROUND1 fixed (op notes 90 / 53). WIN28_GAP1 queued for after the storm. Rain heads for about 64-69 mm (autopilot); Fitchburg near minor stage.
- 02:52Z 29 Dec: 03:00Z hand-off logged. SRC_CHANCE1 fixed (op notes 91 / 54); SeeClickFix header disclosure written. WIN28_GAP1 and D10_28 wait for measured radar.
- 03:51Z 29 Dec: 04:00Z hand-off logged. STORM_TAIL2 built on a local branch (not live, mid-storm). ISSUE_WIRE1 replays queued; BACKLOG line on DRY_CYCLE1 wiring corrected. Partial-headline label item added.
- 04:55Z 29 Dec: 05:00Z hand-off logged. ISSUE_WIRE1 replays pass (check d confirmed: only the three replay files). RAIN_SOFAR1 test fixed in 28 Dec Op note 55. SPIN_ZERO1 member check queued.
- 05:50Z 29 Dec: 06:00Z hand-off: SPIN_ZERO1 closed (no zero-filled hours; 00Z member spin-up equals Pass2); RAIN_SOFAR1 hour wording (28 Dec Op note 56); 00Z member 15.7 against 10.6 mm over 01-05Z; Woonsocket at minor stage; gauge copy saved.
- 06:50Z 29 Dec: 07:00Z hand-off logged. Public 00Z (87 / 38): newest two members close none of them; logged as descriptive (28 Dec Op note 57). BOX_FALLEN1 added to BACKLOG after WIN28_GAP1, D10_28, RAIN_SOFAR1. Fitchburg just over minor stage.
- 07:50Z 29 Dec: 08:00Z hand-off logged. Four gauges over minor stage; gauge copy saved. WARN_END1 live case (end before start) kept for replay. Storm window end set from radar, checked hourly through 13Z.
- 08:51Z 29 Dec: 09:00Z hand-off logged. Rain about 65-66 mm (autopilot box); HRRR 07Z has no cell over 2 mm after the hour ending 09Z, end still set from radar. Gauge copy saved (feed 2026-12-29T08:36:11Z). Sealed-look note passed to the rebuild by the autopilot; no action here.
- 09:51Z 29 Dec: 10:00Z hand-off logged. Public 06Z reads 0 likely / 14 possible during Flood Warnings; STORM_TAIL2 widened on its local branch to cover it (replays pass), still not live, waits for Mo.
- 10:52Z 29 Dec: 11:00Z hand-off logged. FRAMES_KEEP1 done (archive branch, 5,142 blobs identical). RAIN_DRIVE1, FLOW_D3, RAIN_VIOLET1 added (display only, new site). Live headline in the repo names the 87 / 38 run and the Flood Warning. Rain nearly over; Woonsocket 10.24 ft, rising.
- 11:51Z 29 Dec: 12:00Z hand-off logged. GAUGE_GAP28 rule in 28 Dec Op note 59 (Leominster gauge peak not scored unless filled); gauge copy saved; D10_28 inflow check and GAUGE_STALE1 in BACKLOG. Rain nearly over.
- 13:04Z 29 Dec: 13:00Z hand-off logged. Rule-2 end provisional 29 Dec 21Z (last hour over 2 mm ended 09Z), pending the 13Z hour (28 Dec Op note 60). WIN28_GAP1 first pass done, unread. TAIL_NOTE1 in BACKLOG. Gauge copy saved.
- 13:52Z 29 Dec: 14:00Z hand-off logged. Rule-2 end fixed at 29 Dec 21Z (28 Dec Op note 61). D10_28 queued (D10 settings; old engine starts channels a third full, so no gauge-flow inflow either way). Gauge copy and second WARN_END1 case saved.
- 13:52Z 29 Dec: EDGE_WALL1 check: old engine's Sept 2023 District run keeps Route 2 (51321 / 51400) open, peak 3 cm.
- 14:10Z 29 Dec: RELIAB1 and FAST_RAIN1 added to BACKLOG (low priority, coordinator's note from a video Mo shared); RELIAB1 not covered before, FAST_RAIN1 partly covered by HINDCAST.md.
- 15:05Z 29 Dec: 15:00Z hand-off logged. STORM_TAIL3 live (wording; 12Z headline now names the 00Z run as the last run with likely closures). Road-height gap closing like the rebuild's deck(): not shared (this engine's only grey_dilation is on channel depth in w4_flood_gpu.py). Gauge copy saved; Fitchburg back under minor.
- 15:13Z 29 Dec: four ideas from the coordinator's idea search queued after the storm work (BACKLOG IDEAS_DEC29: NO_RAIN_LABELS1 first, then DRY_CONTRAST1, NFIRS_FLOOD1, TOWN_SHARE1).
- 15:52Z 29 Dec: 16:00Z hand-off logged. D10_28 solve done, post running. District 12Z votes logged (Op note 62). Third WARN_END1 case and gauge copy saved.
- 16:00Z 29 Dec: D3_TOWNS77: District 3 now 77 towns (Acton, Ayer, Medfield, Millbury added, as MassDOT lists); 24 / 28 Dec tests keep the 73 (towns73.json, scorer filter). Wetlands result parked.
- 16:19Z 29 Dec: first warnings check on the 77 towns ran cleanly (16:17Z, ACTIVE, NWS read, alerts now include the four towns). Four-town backfill for six open storms: 0 flood reports. ms4_fetch list now 77.
- 16:51Z 29 Dec: 17:00Z hand-off logged. D10_28 post still running on Turing (started about 15:02Z, 6 h limit; not stuck, not restarted). SMALL_RAIN1 added. Gauge copy saved; Maynard 5.80 ft still rising.
- 17:50Z 29 Dec: 18:00Z hand-off logged. D10_28 post still running. RAIN_PLACE1 added. Gauge copy saved; Maynard 5.82 ft still rising.
- 18:55Z 29 Dec: 19:00Z hand-off logged. D10_28 landed: 12 roads at P >= 0.5 (written-ahead 20-75 missed). Forecast lists hold all 12 but ~94 % stay under 20 cm in D10_28 (28 Dec Op note 64). SPREAD_SCALE1 closed (counts only); SPREAD_ARM1 (i): 00Z pass, 06Z fail. DEEP_CORE1 and CHRONIC8 added. Gauge copy saved.
- 19:55Z 29 Dec: 20:00Z hand-off logged. RAIN_SOFAR1 scorer built (proto/rain_sofar.py), 7 replays queued; truth placed for both storms (10 and 12 roads). SAG_RATE1 logged with code pointers: the old engine's likely list has no point drains (uniform 2 mm/h); the 10-year sag rule is only the map layer. Gauge copy saved; Maynard 5.96 ft.
- 20:49Z 29 Dec: 21:00Z hand-off logged. RAIN_SOFAR1 re-run and closed as NOT ADOPTED (28 Dec Op note 65). RAIN_SOFAR2 fixed for the next storm. Next: CHRONIC8, SMALL_RAIN1, BOX_FALLEN1. Gauge copy saved.
- 21:53Z 29 Dec: 22:00Z hand-off logged. Scorer for the 24 Dec read 1: proto/forward_score.py at 87730d87a 2026-12-29T16:00:48+00:00 carries SNAP_SCORE1 (collect_src, source points), LSR_ROUND1 (4+ decimals; coarse lines apart), SRC_CHANCE1 (per-source lines, MassDOT by road class, Storm Events 150 m) and TOWNS73_FROZEN (in_t73); its selftest last passed on this version (29 Dec 16:0xZ); 'counts only' expected. CHRONIC8 first pass written (docs/proto/calib/CHRONIC8.md): East Park Terrace already inside the Mill Brook known-artifacts zone; three Clinton roads share a late-filling pattern. Gauge copy saved.
- 22:55Z 29 Dec: 23:00Z hand-off logged. CHRONIC8 updated (second-engine depths; no mapped lake near the Clinton roads; 46146 added). ISSUE_WIRE1 18Z replay queued with its mark (likely to 2 or fewer). Soak-in fact noted: quick river rise 15-27 mm on 57-78 mm of rain (autopilot, not finished).
- 23:51Z 30 Dec 00:00Z hand-off logged. ISSUE_WIRE1 18Z case passed (likely 10 -> 0); --issue wired into forecast_d3.slurm (shadow only, between cycles). Gauge copy saved; East Pepperell 7.42 ft rising, Maynard 5.88.
- 00:55Z 30 Dec: 01:00Z hand-off logged. RIVER_BRAKE1 step 1: brake confirmed in sim/solver.py at theta 0.7 (rotated 40 m river carries 52-62 %), but the live engine is LISFLOOD-FP at theta 1.0, so the forecast, District run and D10 are not braked; earlier w4-based verdicts to be listed.
- 01:55Z 30 Dec: 02:00Z hand-off logged. RIVER_BRAKE1 (a): December verdicts all ran on LISFLOOD at theta 1.0, not braked; three LF_THETA=0.7 experiments and the w4 scenes marked. LEVEL_OLD1 rules fixed (28 Dec Op note 66); D10_28 re-run with gauge output queued. Gauge copy saved (01:15Z).
- 01:58Z 30 Dec: SMALL_RAIN1 method fixed and the Turing readout queued (62 open storms, counts only).
- 02:55Z 30 Dec: 03:00Z hand-off logged. SMALL_RAIN1 corrected (raw hmax, start-up water). PRERAIN_PEAK1: cause confirmed in res_consistent_depth; switch PROTO_RC_PEAK=after_onset (default off), checks fixed (28 Dec Op note 67), re-post of 62 kept open runs queued; frozen-list caveat written (24 Dec Op note 93, 28 Dec Op note 67).
- 04:02Z 30 Dec: 04:00Z hand-off logged. BOX_FALLEN1 replayed on 58 cycles: not adopted (9 of 20 after-onset cycles gain, 10 needed; Sept 2023 core unboxed either way). Gauge copy 03:02Z saved. PRERAIN_PEAK1 re-post and LEVEL_OLD1 re-run still running on Turing.
- 04:56Z 30 Dec: 05:00Z hand-off logged. PRERAIN_PEAK1 eval reproduced: (a) and (b) pass, (c) not met (exactly 5.0 points), switch stays off; correction on the lost hits recorded (28 Dec Op note 69). CUT_DEPTH1 added to events_open_report.py (numbers match). SAMEROADS1 rule written. SMALL_RAIN1 rerun queued. Live gauges.json not updated since 03:02Z (no new copy).
- 05:53Z 30 Dec: 06:00Z hand-off logged. SMALL_RAIN1 rerun: inconclusive (10 of 100, all Framingham start-up water). OPEN_SPIN1 rules fixed (28 Dec Op note 70); LF_SPINUP_H confirmed HRRR-only in w9, so T0 is the hindcast route (pin 7c1aee21 reads T0); list readout queued. Held-out caveat written without a count (sealed). Gauge copy 04:54Z saved (East Pepperell over minor flood).
- 06:51Z 30 Dec: 07:00Z hand-off logged. OPEN_SPIN1 plan made (11 storms), committed; 4 a2/a3 storms stated as not mended beside (iii). Pre-2020 rain staging dispatched for 4 storms.
- 07:52Z 30 Dec: 08:00Z hand-off logged. LEVEL_OLD1 read and saved: passes its marks but the District run carries almost no river flow; caveat added (28 Dec Op note 71, BACKLOG). WET_LOSS28 marks fixed, run queued after OPEN_SPIN1.
- 08:58Z 30 Dec: 09:00Z hand-off logged. OPEN_SPIN1: 4 of 11 failed (pin without the staged-rain reader). New pin cc20a788f (reader only), 4 re-queued; segpd, collect and WET_LOSS28 re-queued under new ids (WET_LOSS28 without dependency).
- 09:53Z 30 Dec: 10:00Z hand-off logged. OPEN_SPIN1 10 of 11 in (the 4 pre-2020 storms re-ran on pin cc20a788 with all staged rain); waiting collect + segpd + collect queued for ev20260415. LEAD_PEAK1 written in the PREREG before any spin1 score is opened. Storm-tail quote noted as a display item.
- 10:52Z 30 Dec: 11:00Z hand-off logged. READ1_FRESH1 written (24 Dec Op note 94, 28 Dec Op note 72): read 1 from a fresh labels pull at 03Z. FWD_SCORER1: list e, 820 cut, length shares added (match the autopilot's figures: c and e share 1,015, c and d 167, e 6.3 %). GRID150 fixed with a brute-force selftest.
- 11:52Z 30 Dec: 12:00Z hand-off logged. OPEN_SPIN1 read at 11 of 11 and reproduced ((iii) 27.5 -> 22.5 %; 20 same start-up roads in two dry-lead storms); recorded in 28 Dec Op note 73. LEAD_PEAK1 additions written, both re-posts queued. START_POOL1 and PUBLIC_SPIN1 added (forecast.yml has no --issue: confirmed).
- 12:50Z 30 Dec: 13:00Z hand-off logged. LEAD_PEAK1 reproduced (lp and lprain 11/40, 20 start-up roads cleared, one red-line hit was start-up water; lp fails its 1 cm check in 3 storms). 28 Dec Op note 74. ISSUE_WINDOW1 checks written; PUBLIC_SPIN1 public case recorded (autopilot). 28 Dec automatic archive files noted, unopened.
- 13:51Z 30 Dec: 14:00Z hand-off logged. WET_LOSS28 read: (a) fails on the saved gauge file (4 of 6), met on the completed record from copies saved before the result (5 of 6); 384 roads, all 12 kept; 28 Dec Op note 75. gauges_dec2026_28_v2.json written.
- 14:50Z 30 Dec: 15:00Z hand-off logged. ISSUE_WINDOW1 replay of 16 Dec 06Z still pending on Turing's GPU queue. START_POOL1 marks written (docs/proto/calib/START_POOL1.md), arm 1 queued. Rebuild cross-check noted from the autopilot: the two models lead in different storms (building storms, not a result).
- 15:56Z 30 Dec: 16:00Z hand-off logged. LF_START_FROM added to w9 (off by default) for START_POOL1 arm 2. FLAT_RIVERS1 added. Gauge copy 20261230T1521Z saved.
- 16:51Z 30 Dec: 17:00Z hand-off logged. START_POOL1 arm 1 reproduced (mark 1 passes, 20 of 20; pulse gone by hour 4); id list restored one per line; arm 1b with today's lake setting queued. ISSUE_WINDOW1 replay is District-wide and post-21-Dec settings: does not answer (a). CHRONIC8 note added.
- 17:52Z 30 Dec: 18:00Z hand-off logged. ISSUE_WINDOW1 District replay reproduced (8 likely / 5 possible, mostly CHRONIC8, no Framingham road); public-box replay dispatched as a test (publish off). WET_LOSS28 (b) overlap recorded as the autopilot's, not reproduced. START_POOL1 arm 1b not landed yet.
- 18:53Z 30 Dec: 19:00Z hand-off logged. START_POOL1 arm 1b reproduced: the 21 Dec lake setting removes the pulse (0 of 20); no physics commit between the two shas; Vol column checked. SCORE_START0 written and queued on pin 45adfa29 (cc20a788 + LF_BASEFLOW_WATER switch only).
- 19:55Z 30 Dec: 20:00Z hand-off logged. SCORE_START0 plan check agreed (only LF_BASEFLOW_WATER differs; pin 45adfa29). SECOND_RECORD0 checked and closed: no live or shadow step reads crossings_d1.json; unsized records are skipped by the culvert rule (off live). Public-box replay (run 52806812063) still queued. Gauge copy saved (East Pepperell rising).
- 20:58Z 30 Dec: 21:00Z hand-off logged. Rivers (USGS provisional, 2:15-2:45 PM ET): East Pepperell 8.99 ft rising (minor 8.0, forecast 9.1), Maynard 5.93, Woonsocket 8.42, Northbridge 6.46, Fitchburg 4.79; gauge copy saved. 12Z forecast 1.5 mm at most in 48 h. Turing running, needs_mo false. FLAT_GUESS1 done: flat guess 0.81 m vs rebuild 0.79 m vs old engine 1.49 m on the 64 marks. SCORE_START0 runs in progress. Public-box replay still running (members finishing).
- 23:10Z 30 Dec: 22:00Z and 23:00Z hand-offs logged. Rivers (repo copy, USGS provisional, ~21:15-21:45Z): East Pepperell flow still rising (4,940 cfs); Maynard, Woonsocket, Northbridge, Fitchburg falling; gauge copy saved. 18Z forecast quiet, 0 likely, no storm in 7 days. Turing running, needs_mo false. SCORE_START0 read (Op note 77): 20 Framingham roads gone, 3 % rate 10-13 of 40 pending ev20180814 (rain not staged; staging dispatched), red-line 1/40, flags 121; check (c) cannot be read (no gauges). New BACKLOG: RIVER_EMPTY1, RAIN_SPLIT1, WARN_TWO_TIMES1 (one warning, stale version in the forecast headline).
- 00:05Z 31 Dec: 00:00Z hand-off logged. RIVER_EMPTY1 cause confirmed in code (water mask = wide rivers, ftype 558 paths, channels > 50 km2; not lakes only): 28 Dec Op note 78, CHANGELOG correction, PREREG_RIVER_BASE1 written. ROW_MIX1 rule written (24 Dec Op note 95). ev20180814 rain staged (box mean 18.9 mm vs 17 mm IEM in base_v1, max differs); re-run queued (score_start0_r18 + segpd + collect). USGS provisional 4:30-5:30 PM ET: East Pepperell 9.07 ft (minor 8.0, forecast 9.1), Maynard 5.88 falling, Woonsocket 8.16, Northbridge 6.27, Fitchburg 4.73; gauge copy saved. Forecast quiet; Turing running, needs_mo false.
- 01:05Z 31 Dec: 01:00Z hand-off logged. SCORE_START0 15/15 reproduced (Op note 79): 3 % rate 11/40 = 27.5 % (unchanged), red-line 1/40 (base 2), flags 121 (base 130), crowd 15.8 (16.6); cut depth median 1.0 cm; (c) unread; ev20180814 on staged rain (18.9 vs 17 mm box mean). RESULT_BASE regenerated. Forecast dry; WARN_TWO_TIMES1 still shows; Turing running, needs_mo false.
- 02:05Z 31 Dec: 02:00Z hand-off logged. RIVER_BASE1 step 0 landed (Framingham box: 24,361 of 54,523 start-water cells emptied; 11,864 over 50 km2 hold 1.42 of 1.54 million m3); caveat: area split can't separate lakes on big rivers from rivers. Amendment 1 written first (split by docs/water.json lakes / areas polygons: 29.8 km2 lakes, 2.7 km2 areas in the box on the 20 m grid); readout re-queued. Gauges (repo copy 23:15-23:45Z, USGS provisional): East Pepperell 9.14 ft, 5,000 cfs, highest in 24 h (minor 8.0, NWS peak 9.12); Maynard 5.87 (minor 5.0); Woonsocket 7.94, Northbridge 6.21, Fitchburg 4.69. 18Z dry. Turing running, needs_mo false. No 3 % result changed.
- 03:00Z 31 Dec: 03:00Z hand-off logged. RIVER_BASE1 step 0b: removed start water lakes 6,114 cells / 294,504 m3, river areas 4,250 / 507,444, other channels > 50 km2 5,484 / 663,951, rest 8,513 / 69,486 (lakes 19 %, rivers 76 %); Amendment 2 written (per-road count; (d)-only arm with marks). 00Z forecast dry, 0 segments. USGS provisional 00:45-01:30Z: East Pepperell 9.16 ft (24 h high, just over the 9.12 forecast top; minor 8.0); Maynard 5.87; Woonsocket 7.73, Northbridge 6.09, Fitchburg 4.65. New NWS Flood Warning 02:25Z (Franklin, Medway, Millis, Natick...) [corrected 07Z: it has no end time ('until further notice'); 18Z Thu was the message's expiry, WARN_END1]. WARN_TWO_TIMES1 still shows. Turing running, needs_mo false.
- 03:10Z 31 Dec: 24 Dec READ 1 done (Op note 96): fresh pull ok for all three sources; 0 located official reports in District 3 (4 SeeClickFix crowd rows only), counts only; ROW_MIX1 moved 0; MassDOT poll loss 69/77 printed.
- 04:10Z 31 Dec: 04:00Z hand-off logged. AQUEDUCT1: code checked (channels_grid drops no ftype 428), step0c depths match (8 roads at 0.318 m = start depth at 377 km2); PREREG_AQUEDUCT1 written first; opt-in v2 grid build (CHAN_DROP428, never overwrites channels30) and w9 LF_CHANNELS opt-in added; v2 build dispatched. Gauges (repo copy 02:30-03:15Z, USGS provisional): East Pepperell 9.17 ft near its top (minor 8.0, forecast top 9.12); Maynard 5.82; Woonsocket 7.62, Northbridge 6.04, Fitchburg 4.61. 00Z District run 0/0. Turing running, needs_mo false.
- 05:00Z 31 Dec: 05:00Z hand-off logged. AQUEDUCT1 step b running on Turing; Amendment 1 written (arm d2: v2 grid with start water on; marks fixed). Live: no rain, forecast_d3 00Z 0/0, no storm in 7 days; East Pepperell flat at 5,030 cfs since 02:30Z, the other four falling (repo copy). Turing running, needs_mo false.
- 06:05Z 31 Dec: 06:00Z hand-off logged. AQUEDUCT1 step b PASSES (reproduced: 0 of 20 Framingham roads close, 0 of 7,144 in the box at P >= 0.5, max 0.248). Step c marks written (Clinton box, c1 v2 + start water on vs c0 live grid + setting 0); runs queued. RIVER_EMPTY1 line corrected (Qerror is half the loss rate, per the autopilot). Live: 00Z dry, 0 likely, District 0/0; East Pepperell 9.18 ft flat (minor 8.0); Maynard 5.84 falling. Turing running, needs_mo false.
- 07:05Z 31 Dec: 07:00Z hand-off logged. WARN_END1 in BACKLOG. AQUEDUCT1: v3 grid built (37 lines; named river pieces kept; the 53 off-line cells are water-buffer cells only); gauge files were missing from pin 45adfa29 (why no gauge flow printed); new pin 9f506ce3; d and d2 plans written and queued. Step c running. USGS provisional 05:15-05:45Z: East Pepperell 5,010 cfs just past its top (5,050 at 04:30Z); Maynard 1,590, Woonsocket 4,820, Fitchburg 524 cfs, falling. Turing running, needs_mo false.
- 08:05Z 31 Dec: 08:00Z hand-off logged. AQUEDUCT1 step c FAILS as written (reproduced): Ash Street stays open, but 50340, 45406, 834 and 46146 close in c1 (v3 + start water on) and not in c0 (0 of 4,460); control c2 (live grid + start water on) marks written and queued. Live: radar rain 0; USGS provisional 05:45-06:30Z East Pepperell 9.16 ft past its 9.20 top at 04:30Z (minor 8.0), Maynard 5.82, others falling. Turing running, needs_mo false. Scouting (autopilot): nothing new from MassGIS; advisor folder no file newer than 10 Dec.
- 09:00Z 31 Dec: 09:00Z hand-off logged. AQUEDUCT1 c2 queued (pending); d 14 of 15 runs done, d2 3 done. WARN_END1 cases kept: docs/proto/forecast/warn_end1_cases (status.json 08:31Z and 08:46Z, status and outlook at 09:0xZ); public text change still needs Mo's yes. Rebuild lead noted: flood/data/road_heights.npz (lifted road heights on bridges) on the rebuild branch; mapping its road points to our segments not done yet. Live: no rain, 00Z District 0/0; USGS provisional 07:15-07:45Z East Pepperell 9.14 ft (top 9.20, minor 8.0), Maynard 5.77, others falling. Turing running, needs_mo false.
- 10:05Z 31 Dec: 10:00Z hand-off logged. AQUEDUCT1 c2 reproduced: river start water is the cause of the 4 riverside closures (c0 0, c1 4, c2 27 of 4,460; v3 clears the other 23). Step d 15/15: 3 % rate 11/40 unchanged, red-line 1/40, flags 121, crowd 16.4; modelled river peaks a median 6 % of measured at 16 gauge-storms (closed boxes, rivers start empty). BRIDGE_START1 step 0 marks written. Rivers (08:53Z copy): East Pepperell 4,970 cfs (top 5,050 at 04:30Z), Maynard 1,590, Woonsocket 4,650, Fitchburg 501. Turing running, needs_mo false. WARN_END1 open; public text waits for Mo.
- 10:30Z 31 Dec: WARN_END1 put live on Mo's yes (relayed by the channel, his message 10:04Z): open-ended NWS warnings say 'until further notice'; one VTEC warning = one alert (also mends WARN_TWO_TIMES1); checks 1-5 pass.
- 11:05Z 31 Dec: 11:00Z hand-off logged. ROAD_LINES1 reproduced and mended (network.json: 160,887 pieces for 45,148 roads; road_lines kept only the last piece); marks 1-3 checked; BRIDGE_START1 step 0 and RIVER_BASE1 step 0c per-road results withdrawn, reruns queued. Live: no rain, 0 closures, outlook dry 7 days; status.json shows 'until further notice' (10:48Z); forecast line still shows the 06Z issue's old end until the next issue. Turing running, needs_mo false.
- 12:05Z 31 Dec: 12:00Z hand-off logged. AQUEDUCT1 d2 reproduced: 3 % rate 11/40 unchanged, red-line 1/40, flags 122, crowd 17.6; river peaks median 20 % of measured (d 6 %); no gain, no live start water. Per-road table and BRIDGE_START1 step 0 saved after ROAD_LINES1 (11 of 17 roads beside aqueduct water; Route 117 wet cells mostly away from its bridge); road-height mend marks written. Live: radar 0, outlook dry, 06Z District 0/0, warnings 'until further notice'. Turing running, needs_mo false.
- 12:20Z 31 Dec: DATA_CREDIT1: credit line on the live map (MassDOT as provider per its licence 4.1; NOAA, NWS, USGS; Open-Meteo CC BY 4.0) and on the sources page; SeeClickFix left as it is (asked of Mo in the channel).
- 13:05Z 31 Dec: 13:00Z hand-off logged. AQUEDUCT1 near-line share: base 42.1 %, bw0 21.1 %, d 15.4 %, d2 15.0 % (ring about 5 %): the 9 % mark fails; v3 stays off live. STORM_CLOCK1 noted (rebuild; no live trigger). WARN_END1: status.json correct; outlook (09:52Z) and forecast line (06Z) still show the old ends: check after their next issues.
- 14:05Z 31 Dec: 14:00Z hand-off logged. AQUEDUCT1 control by crossing class (autopilot): expected 11.3 % from the ring's rates vs d 15.4 %; about 11 road-storms unexplained in d (27 in bw0); 9 % mark still fails as written, not moved. Next: unnamed crossings within 20 m of a dropped cell and over 60 m from a kept channel; marks before any run. Took the keeper.yml rule for flood_sources_log.yml (32 min) onto main. WARN_END1: outlook 13:35Z shows 'until further notice'; forecast line recheck after the 12Z issue.
- 15:05Z 31 Dec: 15:00Z hand-off logged. aqueduct1_xing20 was refused by the queue (MODE not listed for site_readout); MODE added to queue_kinds.json and the slurm accepts only 'turing' or 'crossings' (an old request without MODE runs as 'turing'); requeued as aqueduct1_xing20b. Flood sources logger: keeper started it at 14:16Z and 14:52Z (Actions runs, both dispatch), so the 32 min rule works. WARN_END1 settled: the 12Z forecast line shows 'until further notice'.
- 16:05Z 31 Dec: 16:00Z hand-off logged. Step f: 127 crossings within 20 m of a dropped cell, 103 lead (78 unnamed, 25 aqueduct, all USGS list); checked against crossings_near.json. Autopilot's share read: lead-crossing roads 23 of 130 vs 9.0 expected; about 14 of 1,850 top places; no gain expected. Opt-in LF_XING_SKIP and the 103-id list added (Amendment 3, extra mark 4 or fewer of 99); rides with the next practice batch. NWS messages in status.json expire 18:00Z: check renewal or WARN_END1 handling after that. Next: BRIDGE_START1 road-height mend.
- 16:45Z 31 Dec: BRIDGE_START1 mend coded as opt-in PROTO_CHAN_CREST (post-processing only); re-reads bs1_cc_c1 and bs1_cc_b queued (marks: the 4 riverside roads open in Clinton no-rain, Ash St open, Framingham 0 of 20).
- 17:10Z 31 Dec: 17:00Z hand-off logged. bs1_cc_c1 / bs1_cc_b reproduced: Clinton 4 to 0 at P >= 0.5 (314 lowered, none raised), Framingham 0 of 7,144 (could not fail). Mend covers 13-17 % of road points: practice arm re-posts queued (cc_base_v1, cc_bw0_v1, cc_d2_v1) with marks fixed first and chan_crest.json per storm. NWS warnings renewed 16:11Z (autopilot).
- 18:05Z 31 Dec: 18:00Z hand-off logged. The three BRIDGE_START1 re-posts did not run: PROTO_CHAN_CREST was not in inlets_plan.py KEY (check() failed; the job still showed completed). Mended: KEY lists it (selftest ok; all three plans pass, 73 / 15 / 15); repost_plan.slurm stops non-zero on a plan error and fails if any task FAILED; run_inlets.slurm the same; others in BACKLOG PLAN_ENV1. Requeued under new ids with the collects one after another. Flood sources logger: Actions runs every ~36 min (latest 17:51Z); the 6 h sign of life is due after 18:02Z. Nothing read; marks stand.
- 19:15Z 31 Dec: 19:00Z hand-off logged. LABEL_AUDIT1 checked at the source (events_build.py load_lsr) and run with the FROZEN 25 Dec rules (LABELS_OPEN_AUDIT A1-A2, the readers' placements): practice official 11 / 40 at 3 % -> 2 / 14, red-line 1 -> 0 (autopilot's own rule gave 5 / 27; I used the frozen one). Held-out 123: 25 written-record sites come through events_build.py (code and file names only); handled in the 5-7 Jan run as fixed. BRIDGE_START1 arm: 15-storm part 4.0 -> 2.4 (live) and 2.2 (d2); mark fails unless cc_base_v1 gains 1.6.
- 20:05Z 31 Dec: 20:00Z hand-off logged. Corrected LABEL_AUDIT1 and BACKLOG: the held-out check was already done by the rebuild on 31 Dec 11:12Z (both keys; 26.8 % old key, about 36 % clean, as the autopilot reports); nothing re-opened. Both practice keys kept and named; results to be split by reporter (KEY_MIX1). 4 unreviewed rows: rebuild readers' answers to be used. Woonsocket drop 17:00-18:30Z noted as a likely gate or sensor matter (autopilot, inferred): leave those hours out of gauge checks. cc_base_v1 not yet on main.
- 21:05Z 31 Dec: 21:00Z hand-off logged. bs1b base re-post: 62 of 73 done, 11 no_kept_run (old gaps); its collect was blocked by the new non-zero exit. repost_plan.slurm now lists no_kept_run tasks without failing the job (checked locally with one of each). Collect queued again alone (bs1c). OFFICIAL_POOL1 (rebuild, autopilot): show length x cars and the two fair scores beside any 3 % number from now on.
- 22:15Z 31 Dec: 22:00Z hand-off logged. BRIDGE_START1 reproduced and CLOSED: old key 11.0 -> 5.8 of 40, red-line 1 -> 0, flags 121 -> 14; frozen key 1 -> 2 of 7 (a reshuffle, not physics). LABEL_AUDIT1 steps 1-2: the 4 rows take the rebuild readers' answer (all out); frozen key final 7 places, 1 hit; opt-in EVENTS_NWS_FLOOD_ONLY in events_build.py. Shore Drive (Wayland) note in BACKLOG.
- 23:05Z 31 Dec: 23:00Z hand-off logged. Live quiet; Woonsocket hours still left out. Found the Acton warning listed twice among warnings ahead (its EXT update moved the onset; warnings_ahead keyed by event and onset). Fixed: keyed by VTEC like in_force; selftest ok; replay on status.json 22:39Z gives one Acton warning ahead, same 25 towns in force, 16:11Z renewals kept. WATCH_STALE1 proposal in BACKLOG (needs Mo's yes; drops at 00Z under the 6 h hold anyway). STEADY_RES1 noted.
- 00:05Z 1 Jan: 00:00Z hand-off logged. Live quiet; one Acton warning ahead (23:40Z) as intended. Acton Flood Watch still listed at 23:40Z (inside its 6 h hold, ends 00:00Z): confirm on the next status. DRY_DAMS1 by code read: default runs hold no water at the ten flood-control dams above Maynard; Maynard marked 'below flood dams'.
- 00:25Z 1 Jan: KEY_COMPARE1: old model vs length x cars on three keys by reporter (official 11 vs 16 old key, 1 vs 5 frozen, 3 vs 10 open_clean; city app 4 vs 1). The plain list wins on official places on every key.
- 01:05Z 1 Jan: 01:00Z hand-off logged. Acton watch dropped at 00Z as expected (00:40Z status). WARN_AHEAD2 mended (supersede() before any skip in in_force and warnings_ahead; six selftest cases; 48 h replay: only the repeated Acton line goes); live with CHANGELOG. DRY_DAMS1: Maynard stays marked; no roughness tuning on it (autopilot: peaks later than Medway in 38 of 45 storms). Next on LABEL_AUDIT1: the rebuild's two fair scores from traffic_groups.json.
- 01:35Z 1 Jan: LABEL_AUDIT1 fair scores done (no Turing run): old model level with length x cars on official places among similar traffic and by length, behind on all roads; the rebuild's ranking is the one ahead on the fair scores.
- 02:05Z 1 Jan: 02:00Z hand-off logged. Live right at 01:41Z (5 warnings in force, ahead empty). forecast_d3 00Z submitted 01:45Z, still running: check next hour. Watch the 12:00Z and 14:00Z NWS run-outs. TRUNK_RATE1 code read: old model's drain settings stay under the 100-year hour (21.5 and 25 mm/h; inlets by HEC-22 capacity). LABEL_AUDIT1 three-key table with fair scores is done (01:35Z).
- 03:05Z 1 Jan: 03:00Z hand-off logged. KEY_COMPARE1 gained / lost / overlap added (lists share 5.5 % of roads; on clean keys the old model's official finds are nearly all in the plain list too). French River at Webster rising without rain (autopilot, 02:44Z): treat as 'below flood dams' like Maynard; recheck next hour. forecast_d3 00Z: recheck; look at the job if not on main by 05:45Z.
- 04:10Z 1 Jan: 04:00Z hand-off logged. forecast_d3 00Z landed 03:36Z (0 / 0). French River at Webster still rising without rain (autopilot): below flood dams. WACHUSETT1 code read: fault (no cap; ev20180123 rise 3.3 times measured); mend and marks in BACKLOG, not built. Watch 12:00Z and 14:00Z NWS run-outs.
- 05:05Z 1 Jan: 05:00Z hand-off logged. WACHUSETT1 mend corrected (forecasts hold the latest measured Clinton flow, not a flat 13.1 m3/s; autopilot's 76-storm test). forecast_d3 00Z map landed 04:04Z. Live quiet; 12:00Z and 14:00Z NWS run-outs still to check.
- 06:10Z 1 Jan: 06:00Z hand-off logged. BASE_FALL1: old model's gauge check uses a flat 12 h pre-storm stage; added obs_rise_fallbase_m (descriptive; selftest ok). GAUGE_HISTORY1: East Pepperell hourly record rebuilt from 725 copies, 767 hours, no gap. Webster still edging up without rain (below flood dams). Next: WACHUSETT1 mend (opt-in), then the 12:00Z / 14:00Z NWS run-outs.
- 06:15Z 1 Jan: WACHUSETT1 build held back in the old model (reason in BACKLOG: solver change for one reach on a model with no skill over traffic; belongs in the rebuild first).
- 07:10Z 1 Jan: 07:00Z hand-off logged. GAPS1 done: score.py drops the rise of a record cut before its top (obs_top_cut; selftest ok). Ware at Barre Plains marked below flood dams. USGS new-sites scout and groundwater noted in BACKLOG. Advisor file list: nothing new (autopilot). Still: 12:00Z and 14:00Z NWS run-outs.
- 08:05Z 1 Jan: 08:00Z hand-off logged. score.py's gauge table already compares stage rise with rise (pre-storm median base), not tops. Added top_and_rise_ratio() with the selftest case (15 / 20 / 26 -> 1.30 and 2.20) for any flow readout; the 31 Dec AQUEDUCT1 'rivers at 6 % / 20 % of measured' numbers were top over top and are marked so. Still: 06Z forecast cycle, 12:00Z and 14:00Z NWS run-outs.
- 09:15Z 1 Jan: 09:00Z hand-off logged. OPEN_SPAN1 fixed and live (a river Flood Warning alone no longer makes a light-rain day a storm; 60-outlook replay: 3 days change, all river-warning-only under 10 mm). NWS reissued four warnings 08:22Z; Nashua 0045 gone from status at 08:36Z (East Pepperell under minor). Webster levelled at 7.75 ft. Next expiry 18:00Z.
- 10:00Z 1 Jan: 10:00Z hand-off logged. outlook.json still the 07:54Z issue (Thu 7 Jan shown as 'Heavy rain possible'); dispatched forecast.yml at 09:52Z so the outlook reissues with the OPEN_SPAN1 fix: check it. CORPS_HOLD1 in BACKLOG; Ware near Barre and West River marked below flood dams.
- 10:10Z 1 Jan: outlook reissued after the dispatch: 'No storm in District 3 in the next 7 days; NWS Flood Warning in force until further notice'; Thu 7 Jan is alert-only; storms []. OPEN_SPAN1 check (1) passes on live data.
- 11:05Z 1 Jan: 11:00Z hand-off logged. OPEN_SPAN1 confirmed on the 09:56Z outlook. KEY_REACH1 added to BACKLOG (use the rebuild's basin map). Next: the 18:00Z renewal of the two open-ended warnings and the headline after it.
- 12:05Z 1 Jan: 12:00Z hand-off logged. Live quiet, headline right. STORM_SPLIT1 and GATE_CALLS1 in BACKLOG; GATE.md unchanged. After 18:00Z: check the Acton and Charles renewals and the headline.
- 13:15Z 1 Jan: 13:00Z hand-off logged. STORM_SPLIT1 closed. REPEAT_KEY1 run on the practice keys and closed on its marks (checked official places twice as often in hollows, p 0.003; city app p 0.09); MEASURE.md unchanged. Curbs 1 m lead noted (autopilot), no curb piece. After 18:00Z: renewals and headline; 12Z cycle landing.
- 14:05Z 1 Jan: 14:00Z hand-off logged. SPEED_CAP3 went to the rebuild (autopilot): its runs cap speed at 3 m/s (fine) and 5 (town); a 3 m/s cap raises a brook that wants to run faster than about 1.8 m/s. SPEED_CAP_OLD closed by code read: the old model's solver has no speed cap. After 18:00Z: renewals and headline.
- 15:05Z 1 Jan: 15:00Z hand-off logged. Live quiet, headline agrees with the four warnings. STORED_BLIND1 / ORDINARY_GUARD1 pointers in BACKLOG. After 18:00Z: Acton and Charles renewals; Assabet warning ends 00Z Jan 2.
- 16:15Z 1 Jan: 16:00Z hand-off logged. DESIGN_VS_STORM1: the old model's fixed 10-year map beats its own storm runs on every practice key (official 13 vs 11 old key; 6.0 vs 3.4 clean key). Pointers USUAL_WATER1 / STORED_LADDER1 in BACKLOG. After 18:00Z: renewals and headline.
- 17:10Z 1 Jan: 17:00Z hand-off logged. DESIGN_VS_STORM1 ranges added: fixed map minus storm run is ahead on every key but every 95 % range includes 0 (clean key official +17.3, -2.5 to +41.3): can't tell; nothing changes. Rebuild pointers in BACKLOG. After 18:00Z: renewals, Maynard (00Z) and Framingham-Wayland (3 Jan 00Z) ends, headline.
- 17:55Z 1 Jan: 18:00Z hand-off logged. All four NWS messages expire 18:00Z: check the renewals, the Assabet (2 Jan 00Z) and Framingham-Wayland (3 Jan 00Z) ends and the headline on the first status after 18:00Z. Woonsocket rising without rain (regulation suspected); Worcester no-rain street-flood calls kept out of keys. Rebuild pointers in BACKLOG.
- 18:15Z 1 Jan: first status after 18:00Z (18:08Z): no renewal yet; all four warnings still from the 08:22Z messages. Acton and Charles are inside their 6 h hold (shown to 00:00Z Jan 2 unless renewed); Assabet ends 00:00Z Jan 2, Framingham-Wayland 00:00Z Jan 3. As designed; recheck after 00:00Z that the held ones and the Assabet one leave if not renewed, and the headline drops 'until further notice'.
- 19:20Z 1 Jan: 19:15Z hand-off logged. 18:39Z status: the four warnings still the 08:22Z messages, no renewal. After 00:00Z Jan 2: held Acton and Charles and the Assabet one should leave if not renewed; Framingham-Wayland stays to 3 Jan 00Z; headline follows. Woonsocket swings kept out of gauge checks. Rebuild pointers in BACKLOG.
- 20:05Z 1 Jan: 20:00Z hand-off logged; my 18:15Z and 19:20Z notes are out of date: NWS renewed all four at 19:25Z. status.json 19:40Z reads right: Framingham-Wayland to 3 Jan 00Z, Assabet to 2 Jan 03:52Z, Acton to 4 Jan 12Z, Charles open-ended (message to 2 Jan 11Z). The 12Z forecast headline still says Acton 'until further notice': recheck after the 18Z issue (should give Acton's end; only the Charles open-ended). After 03:52Z: Assabet leaves if not extended. OPEN_SPAN1 watch on the Charles.
- 21:10Z 1 Jan: 21:00Z hand-off logged. Forecast headline after the 18Z issue names only the Charles as 'until further notice' (right; autopilot). LABEL_AUDIT1 step 4 done: ranges for every row (plain list ahead on all roads on checked official keys; fair scores level). POND_3M1 pointer in BACKLOG. Next: Assabet leaves after 03:52Z Jan 2 if not extended.
- 22:15Z 1 Jan: 22:00Z hand-off logged. REF_CHECK1 audit: baselines named everywhere; one silent last-folder rule in label_audit1.runs() now stops on a double (none today); 26.8 % not recomputed (held-out stays closed). Woonsocket swing again (out of gauge checks). Rebuild pointers REF_MAP1, ladder with the 500-year map, PASSAGES in BACKLOG.
- 23:10Z 1 Jan: 23:00Z hand-off logged; live quiet (four river warnings as at 19:25Z, headline right). HELPER_AGE1: 12 helpers listed with source and commit; only roads_10yr.csv is older than its newer runs; rebuilt copy differs on 93 of 6,248 roads by >4 cm, red line 692 vs 710. Report only. Rebuild pointers PASSAGES, BESIDE_STALE1, fine-hours in BACKLOG.
- 00:10Z 2 Jan: 00:00Z hand-off logged; live quiet, four warnings as at 19:25Z. DESIGN_VS_STORM2 (report only): storm runs close 121 roads over 62 storms, the 10-year map 5,122; at the map's count length x cars finds as many official places (8 vs 9). Rebuild pointers: stored-map ladder (Worcester meets, Leominster fails), MID_RUNG1, Version C quoted both ways.
- 01:10Z 2 Jan: 01:00Z hand-off logged; live quiet, rivers falling, Woonsocket swing kept out of gauge checks. DESIGN_VS_STORM2 message for the Sunday report noted (quote the old model by its 3 % order, never by its red roads alone). Took the top open BACKLOG item (ROAD_LINES1 sweep) and claimed it in CLAIMS.md: every other road-line reader keeps all pieces; closed. Rebuild pointer MID_RUNG2 in BACKLOG. Next: Assabet warning end 03:52Z; outlook due 02:40Z (look if none by 04:30Z).
- 02:15Z 2 Jan: 02:00Z hand-off logged; live quiet. NOPLACE1 (report only): the 1 Jan shared point is not in main's archive (it ends 23 Oct; the live calls are with the data collection logger); in the archive the written rule catches 7 real repeat addresses and one likely default (Worcester City Hall), so it is not applied. Pointers JUDGE_3M1, TOWN_MEASURE1, Assabet third rule in BACKLOG. Next: refresh the In progress list (dates from 27 Dec); Assabet warning end 03:52Z.
- 03:15Z 2 Jan: 03:00Z hand-off logged; live quiet, outlook of 02:43Z on time. 28 Dec forward test read 1 fixed at 3 Jan 21:00Z and prepared without opening any report (PREREG Op note 80: fresh-pull arguments, ROW_MIX1 for this storm, dry run: 24 Dec read 1 reproduced exactly, storm 28 scored on made-up points). In progress list refreshed in BACKLOG (24 Dec read 1 marked taken). Pointers JUDGE_3M1, TWO_M_GAIN1, FIT_6H1, MID_HALF1. Next: Assabet warning end 03:52Z.
- 04:10Z 2 Jan: 04:00Z hand-off logged; live quiet. Sentinel's last status is still 03:46Z (Assabet warning, end 03:52Z, correctly listed then); the next run after 03:52Z has not landed yet, so the drop is checked next turn. Took the top open item needing no yes, PLAN_ENV1 for the other plan scripts, claimed in CLAIMS.md and done (five Turing scripts stop on a plan error; valid plans unchanged). Pointers JUDGE_3M1 fourth cell, UPPER_HALF1 in BACKLOG.
- 05:20Z 2 Jan: 05:00Z hand-off logged. Assabet warning left the sentinel after 03:52Z (status 04:32Z and 04:48Z: three warnings). The outlook file of 02:43Z still lists it, but the page does not show the outlook's warning list or towns: day labels ('Flood Warning', still true with three in force) and the headline (Charles, open-ended) are right, and warning towns on the map come from status.json. Took KEY_REACH1 (claimed in CLAIMS.md), counts only: 53 of 71 basins with District 3 roads hold no reported place in the practice keys. Pointers LEO_UPPER1, STRIP_N1, HOLD_NEED1. Next: the three 11:00Z message expiries.
- 06:20Z 2 Jan: 06:00Z hand-off logged; live quiet, three river warnings shown. CROSS_AREA1 (claimed): the MA Stream Crossing Project service (CC0) read on Actions: 1,428 crossings statewide, 10 in the District 3 box, so check (a) fails and the comparison stops; the 7 already joined agree (ratio 1.03). Pointers NEAR_PICK1, ONE_MARK1, MOVED10_1, LEO_UPPER1 correction. Next: the 11:00Z message expiries.
- 07:10Z 2 Jan: 07:00Z hand-off logged; live quiet, three river warnings shown, headline right. CROSS_AREA1 closed. Next open item GATE_CALLS1 claimed and handed to the rebuild without running: its rule keeps sealed storms out and their dates are only in the rebuild's sealed file. Remaining open items here wait on a Turing batch (AQUEDUCT1 arm) or are held for the rebuild (WACHUSETT1). Pointers RIM_ALIGN1, OVERLAP_ROADS1. Next: 11:00Z expiries; 28 Dec read 1 at 3 Jan 21:00Z.
- 08:15Z 2 Jan: 08:00Z hand-off logged; live quiet, three river warnings, Charles message expires 11:00Z. Every open item that needs no yes waits on a Turing batch, the rebuild or Mo, so the AQUEDUCT1 arm was prepared as asked: two plans (73 + 15 tasks, LF_XING_SKIP) and a 14-job draft with live-grid no-rain box pairs; marks restated in PREREG_AQUEDUCT1.md; not queued. Pointers JOIN_NUMBA1, FULL_JOIN1, PARTS_60.
- 09:10Z 2 Jan: 09:00Z hand-off logged; live quiet, three river warnings, Charles message expires 11:00Z. GAUGE_BLANK1 traced: the empty lists are runs where all four NOAA tide requests failed (non-JSON); these are coastal tide gauges on the old lab page, not our river gauges. Not mended: carrying old values needs a time label on a public page (Mo's yes); the blank reads as 'not read'. Pointer HOUR_KEEP1; literature lead noted.
- 09:55Z 2 Jan: 10:00Z hand-off logged; live quiet, outlook of 09:36Z with no storm, three river warnings. GAUGE_BLANK1 closed both sides. Pointers PEAK_HOUR1, PAGE_WEIGHT1. Next: the Charles message after 11:00Z (renewed, or dropped after its 6 h hold); 28 Dec read 1 at 3 Jan 21:00Z.
- 11:10Z 2 Jan: 11:00Z hand-off logged. Charles warning renewed 09:57Z (open-ended, message to 18:00Z); status 10:41Z shows the three warnings, headline right. PUBLISH_ONCE1 mended in forecast_d3.slurm (dry weather, no storm running): the complete set publishes once; lock logic rehearsed (8 publishes before, 2 after; a failed publish still hands on). Checks (a)-(d) on the next three cycles. Next: Framingham-Wayland warning ends 3 Jan 00Z; 28 Dec read 1 at 3 Jan 21:00Z.
- 12:20Z 2 Jan: 12:00Z hand-off logged; live quiet, three river warnings, rivers falling; PUBLISH_ONCE1 read by the autopilot, checks start with the 12Z cycle. USGS_SWEEP1 done (claimed): direct calls to the old USGS service listed; the live river-road reader moved to usgs_api.py after a both-ways check on Actions (5 gauges, 0 differ); lf_inflow skips the old site service from 22 Feb; usgs_api.iv() unchanged for the rebuild. Pointers LIVE_LEAD1, LIVE_READY1.
- 12:55Z 2 Jan: Mo's rule (call, relayed by the coordinator): no new ideas, no model improvements, no other resolutions until one working version is proven against the simplest baselines. This thread stops new experiments and tuning on the old model; AQUEDUCT1 arm held; only the live site, loggers, warnings, mends of broken things and the pre-registered 28 Dec read (evaluation only) continue. Written at the top of BACKLOG.
- 13:00Z 2 Jan: coordinator relay: the 28 Dec read 1 is held too. At 3 Jan 21:00Z the reports are pulled and saved unopened; no count or score until Mo has reviewed the one-page test plan (PREREG Op note 81).
- 13:10Z 2 Jan: Mo's research protocol (relayed): old model frozen at b62d81156a73 with a hash list of 48 files (docs/proto/FREEZE_OLD_MODEL.md, tools/freeze_check.py, check passes). No model change, no scoring. Evidence list of the old model's reported results written to project files (mass-flood-watch/protocol/evidence/old_model_results.md), each with commit, files, test set and places; none was scored on the frozen live version; on the 26.8 % test the static H x V x C baseline scored 29.3 %.
