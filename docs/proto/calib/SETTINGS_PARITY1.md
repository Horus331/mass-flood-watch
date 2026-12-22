# SETTINGS_PARITY1: research runs vs the live settings (written 22 Dec 2026, committed 05:49Z, before any run)

## Finding (from the 22 Dec 05:45Z autopilot hand-off, checked by the thread)
LF_BASEFLOW_WATER=0 (no channel start water on lake and reservoir cells, DEM_CREST3) is live only on the forecast path
(forecast.yml, forecast_d3.slurm). `sim/colab/w9_lisflood.py` still defaults it to 1, and no plan in proto/turing/plans sets it. So VOL1
step 2 (vol1s2r_*), CAL1, the open-storm runs, the held-out scoring and DESIGN1 all run with start water on lake cells.

## Plan
1. VOL1 step 2 keeps the old setting: both arms A and C run with start water on (the w9 default), so the comparison stays fair. The
   default is not flipped while vol1s2r_* runs.
2. From 22 Dec, `proto/turing/inlets_plan.py env` prints LF_BASEFLOW_WATER in every task header (the w9 default 1 unless the plan sets
   it), and every new plan sets it in its 'common' block.
3. Before any held-out judgement against 32 % (VOL1 arm C, CAL1): run the deployed settings with LF_BASEFLOW_WATER=0 on the 23 held-out
   storms and restate the baseline. Check: if the 3 % count differs from 33 of 123 by even one site, the restated baseline (and the 32 %
   bar measured against it, as the same +5.2 points) is published before any arm is judged, and the judged arm uses the same setting as
   the restated baseline. This is a measurement of the model that is live now, not a tuning step: nothing is chosen from it.
4. DESIGN1 is rerun as design_v3 (docs/proto/design/PREREG_DESIGN3.md).

Order (thread's ranking): 24 Dec shadow runs, then the VOL1 step 2 re-run, then design_v3, then the held-out baseline restatement.
