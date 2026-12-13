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
