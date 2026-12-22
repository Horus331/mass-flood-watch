# DEM_CREST3 result (21 Dec 2026): all three checks pass; LF_BASEFLOW_WATER=0 is live

Runs: docs/proto/depth/dem_crest3_v1 (a = deployed, e = LF_BASEFLOW_WATER=0: no channel start water on 11,770 lake/reservoir cells).

## Check 3 (sep2023, written records): passes

| | a (deployed) | e (no lake start water) |
|---|---|---|
| 3 % site hits, written records | 33 of 86 | 33 of 86 |
| closures (P >= 0.5) | 69 | 70 |
| closures changed | - | +1: Oakmont Avenue, Westminster (48225), outside the Wachusett area |

## Gauges (descriptive)

Mean rise error 0.10 -> 0.18 m and bias -0.04 -> +0.18 m look worse, but the peak water levels barely move (Fitchburg 120.55 -> 120.53 m,
Leominster 82.64 -> 82.59 m). The model's pre-storm level is lower because the lakes no longer start with extra water (Fitchburg
119.49 -> 119.27 m, Leominster 79.86 -> 79.56 m), so the rise is measured from a lower start. It is not more water. WSE error 1.71 -> 1.75 m.

## Checks 1-2 (District, 21 Dec 12Z member, docs/proto/forecast/spinup/dc3e3_2026122112_kofn.json): pass

e3 (live settings + no lake start water) closes 0 segments: Ash Street stays open (check 1), and nothing else changes against a3, which
closed only Ash Street (check 2).

| arm (21 Dec 12Z member, rain on) | segments closed |
|---|---|
| a3 live | Ash Street 25330, 25331 |
| b3 no channel start water anywhere | 0 |
| c3 dams hold pools | 3 elsewhere (Pepperell, Groton, Ayer) |
| d3 no channel burn enforcement | Ash Street 25330 + MLK Jr Boulevard, Worcester (2) |
| **e3 no start water on lake cells only** | **0** |

## Live

LF_BASEFLOW_WATER=0 is set in the forecast flood job (.github/workflows/forecast.yml) and the District shadow runs
(proto/turing/forecast_d3.slurm) from 21 Dec ~22:10Z, before the 22 Dec 12Z shadow runs. Not part of the 3 % baseline (26.8 %), which
is unchanged: on sep2023 the 3 % count is the same (33 of 86).

## First live check (22 Dec 2026 00Z shadow cycle; written 21 Dec 22:45Z, before the cycle ran)

Passes. All 8 members finished (status published 04:59Z); every member's settings line shows LF_BASEFLOW_WATER=0 (code 85eab2b579,
561049010b, e0e49f7df3); Ash Street, Clinton (segments 25330-25331) closed in 0 of 8; the cycle has 0 likely and 0 possible closures.
The 21 Dec 18Z cycle (submitted 19:49Z, before the fix) still listed Ash Street in 2 of 8 members; that cycle and earlier ones keep the
"known artifact" note. DEM_CREST3 is closed.

Open for later (not adopted): DAMS=1 adds Pepperell, Groton and Ayer closures; CHAN_ENFORCE=0 adds MLK Jr Boulevard, Worcester.
Not yet carried to the research runs (plans, held-out scoring, design storms): see docs/proto/calib/SETTINGS_PARITY1.md.
