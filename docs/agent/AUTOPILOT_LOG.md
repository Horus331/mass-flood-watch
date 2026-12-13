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
