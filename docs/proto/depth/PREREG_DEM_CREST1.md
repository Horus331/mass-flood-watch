# DEM_CREST1: does Ash Street, Clinton flood with no rain? (written 21 Dec 2026 ~16:00Z, before any run)

From the autopilot hand-off of 21 Dec 15:45Z, checked by the thread. In the District shadow runs Ash Street, Clinton (segments 25330,
25331; HAND 0.05 and 0.38 m) reaches 0.78 m (06Z, 8 mm of rain) and 1.27 m (12Z, under 2 mm District rain); the depth grows with run
time (30 cm at 27 h, peak at 52 h), not with rain. Suspected source: start water. LF_BASEFLOW=1 starts every channel cell a third full,
and the channel mask may include the Wachusett Reservoir water cells; with LF_DAMS off, depression breaching (up to 4 m) can also cut
through the 20 m dike or dam cells and let that water drain to Clinton.

## Runs (CPU, run_inlets, deployed settings, rain x 0 with LF_ALLOW_DRY=1, 48 h, box 175000,898000,195000,918000)

- a: default.
- b: LF_BASEFLOW=0 (no channel start water anywhere).
- d: LF_DAMS=1 (dams, mill ponds and lake outlets hold their pool; breaching cannot cut them).
- e: both b and d.
A narrower fix (water-body cells out of the channel start depth only) is not built yet; it is built only if b removes the flooding.

## Checks (fixed now)

1. a: if Ash Street (25330 or 25331) peaks at 0.30 m or more with no rain, the artifact is confirmed.
2. The arm that keeps both segments under 0.10 m names the cause (b: channel start water; d: breached dike or dam; e only: both).
3. Before any fix goes live, it is rerun on sep2023 (Leominster): 3 % hits stay at 33 of 86 or better (written records), and closures
   outside the Wachusett area change by 1 segment or fewer.
Report: Ash Street depth through time, arms a, b, d, e. If not done before the 22 Dec 12Z shadow runs, Ash Street is reported as a
known artifact in the 24 Dec score (Amendment 1 of the 24 Dec PREREG).
