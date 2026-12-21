# DEM_CREST2: Ash Street, Clinton on the District shadow-run path (written 21 Dec 2026 ~18:00Z, before any run)

DEM_CREST1 did not reproduce the artifact on the benchmark path (DEM_CREST1_RESULT.md). These runs use forecast_d3.slurm itself on the
21 Dec 12Z cycle (the one with 1.27 m), one member (2026-12-21T12Z), 48 h, PUBLISH=0, RAIN_SCALE=0 (no rain in the forecast hours).
New test-only switches in forecast_d3.slurm: BASEFLOW, DAMS, CHAN_ENFORCE (0 or 1), each passed on as LF_<name>.

Arms:
- a:  SPINUP=0 (no observed spin-up rain), defaults otherwise.
- a2: SPINUP=12 (the live setting), RAIN_SCALE=0.
- b:  as a, BASEFLOW=0 (no channel start water).
- c:  as a, DAMS=1 (dam and lake pools held; breaching cannot cut them).
- d:  as a, CHAN_ENFORCE=0 (no channel burn enforcement).

Checks (fixed now):
1. a or a2 lists Ash Street (25330 or 25331) as closed (P >= 0.5, i.e. about 0.30 m or more): the artifact is reproduced without rain.
   If only a2 does, it needs the spin-up rain, and the cause arms (b-d) are read against a2 in a second round.
2. The arm (b, c or d) in which neither segment is closed names the cause.
3. Any fix is rerun on sep2023 before it goes live: 3 % hits stay at 33 of 86 or better (written records) and closures outside the
   Wachusett area change by 1 segment or fewer.
Readout: the k-of-n file of each arm (docs/proto/forecast/spinup/dc2<arm>_2026122112_kofn.json). If not done before the 22 Dec 12Z shadow
runs, Ash Street is reported as a known artifact in the 24 Dec score (24 Dec PREREG Amendment 1).

## Amendment 1 (21 Dec ~19:00Z, after a, b and d read 0 likely / 0 possible; before the a2 and c readouts)

1. Code fact (autopilot hand-off 18:45Z, checked): LF_RAIN_SCALE multiplied the whole rain stack, the 12 observed MRMS spin-up hours
   included. So a2 (SPINUP=12, RAIN_SCALE=0, running with the old code) is arm a with 12 more dry hours: a run-length check only.
   Fixed now in w9_lisflood.py: on the HRRR path LF_RAIN_SCALE scales only the forecast hours and keeps the observed spin-up; the log says
   which. MRMS (historical) runs are unchanged.
2. Arm a fails check 1: with no rain on the District path Ash Street stays dry, so the live 1.27 m needs rain.
3. New arms, all SPINUP=12 with rain on (new code):
   - a3: the live settings exactly. Check 1': a3 lists 25330 or 25331 closed (reproduces the artifact with rain).
   - b3: a3 + BASEFLOW=0; c3: a3 + DAMS=1; d3: a3 + CHAN_ENFORCE=0. Check 2 unchanged: the arm where neither segment closes names the cause.
   - a4: SPINUP=12, RAIN_SCALE=0 under the new code = observed spin-up rain only, HRRR zeroed (descriptive).
4. Check 3 unchanged. If not done before the 22 Dec 12Z shadow runs, the known-artifact fallback (24 Dec PREREG Amendment 1) stands.

## Amendment 2 (21 Dec ~19:55Z, before any a3-d3 readout)

1. Member check (autopilot 19:45Z): in the live 21 Dec 12Z run Ash Street closed in 5 of 8 members; the closing members include
   2026-12-21T12Z (forecast_d3_status.json), the member used in a3-d3, so check 1' is a fair test.
2. Live depth curve (roads.json, read by the autopilot): water appears about 11.75 h into the forecast with almost no rain, rises about
   7-8 cm an hour for about 17 h, then flattens (1.27 m; 0.94 m on 25331), "1.06 m above its crest". This fits a slowly filling store
   spilling over a crest that is too low in the 20 m terrain. Expectation written now: c3 (DAMS=1) keeps both segments open; a3, b3 and
   d3 close them. If c3 does, the fix is a terrain one (dike or berm crest from the 1 m lidar or the dam line), gated by check 3.
3. The store-level-versus-crest readout needs the runs' depth frames, which PUBLISH=0 does not keep; it is done afterwards on the
   arm that names the cause, not as part of this check.
