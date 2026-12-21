# DEM_CREST3 result (21 Dec 2026): check 3 passes on sep2023; checks 1-2 (District 12Z member) pending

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

## Checks 1-2

Pending: arm e3 on the 21 Dec 12Z District member (Ash Street must not close; no other segment may change against a3, which closes only
Ash Street). If e3 passes, LF_BASEFLOW_WATER=0 goes live for the forecast and the shadow runs with a CHANGELOG line; if not, or if it is
not read before the 22 Dec 12Z shadow runs, the known-artifact fallback stands.
