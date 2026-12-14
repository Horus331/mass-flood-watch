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

