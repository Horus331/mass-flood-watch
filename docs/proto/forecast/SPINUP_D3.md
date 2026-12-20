# SPINUP_D3: the whole-District shadow runs start dry (written 20 Dec 2026, before any test run)

## Fault

forecast.yml's flood job sets `LF_SPINUP_H=12` (12 h of observed MRMS rain before the cycle, live since 8 Nov 2026) and `LF_PHASE=1`
(frozen precipitation kept out of the water, live since 13 Nov 2026). `proto/turing/forecast_d3.slurm` claims the same settings but sets
neither, and `sim/colab/w9_lisflood.py` defaults both to off. So every District shadow member starts on dry ground at the cycle time,
and water that fell before the cycle shows up as fresh flooding in the first hours.

Evidence: the 15 Dec 00Z District run (commit 651af1ef7) has 7 "likely" segments that reach 30 cm within the first 3 h of the run:
Route 117 Lancaster 50340 (k 5), Route 9 Framingham 52428 and 52497 (k 4), Salem End Road Framingham 46437 (k 4), Little Tree Lane
Framingham 20776 (k 2), Knight Road Framingham 27813 (k 2), Route 62 Berlin 52057 (k 2).

## Change under test

`SPINUP=12 PHASE=1` in forecast_d3.slurm (sets LF_SPINUP_H=12 and LF_PHASE=1, as forecast.yml). Default stays off until the checks pass.
Test: the 15 Dec 00Z cycle, same 8 members, `PUBLISH=0` (only the k-of-n readout goes to docs/proto/forecast/spinup/; no site files).

## Checks (fixed now)

1. At least 5 of the 7 start-up segments above fall to k <= 1.
2. Ash Street Clinton (25330, 25331; k 8) and East Park Terrace Worcester (24147; k 4) keep k within 1 of the old run.
3. The solve logs show MRMS spin-up hours read for the run (not a dry spin-up). If not, report it and do not adopt.
4. Solve time per member rises by 30 % at most.

If all pass by Mon 21 Dec 18Z: set the defaults to SPINUP=12 PHASE=1, add a CHANGELOG line, and note in
docs/proto/prospective/dec2026_24/PREREG.md (Operations) that District runs start 12 h early, before any HRRR cycle covers 24 Dec.
If not: leave the slurm as it is and amend the PREREG before 22 Dec 00Z to say District runs start dry, with list (a) also reporting the
onset frame of each segment.
