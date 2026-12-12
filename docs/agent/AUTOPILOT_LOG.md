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
