# Drainage coupling (option a): the test, fixed before any drainage run (30 Nov 2026)

Plan: `SWMM_PLAN.md` section 6. Written before the development check (`drainnet_dev`) has produced anything and before any test
storm has been run with drainage. Changing anything below after a drainage result exists needs a new dated version, kept beside this
one.

## Label set (counted from the label files only; no model value was read)
Storms with storm-report labels in towns whose public pipe network has sizes and connectivity (Fitchburg, Marlborough, Westborough),
excluding the calibration storm (sep2023), the development storms (aug2021, and aug2023 used for the Marlborough check) and the
five locked storms (aug2015, aug2018, aug2020, jul2018, oct2016):

| Storm | Town | Sites (exact / approx) |
|---|---|---|
| aug2026 | Fitchburg | 0 / 2 |
| jul2023c | Fitchburg | 0 / 4 |
| jun2020b | Fitchburg | 0 / 1 |
| sep2018 | Fitchburg | 1 / 1 |
| sep2018w | Marlborough | 1 / 0 |
| sep2019 | Marlborough | 1 / 0 |

11 sites, 3 with exact locations. **This is a small set**: the test can show a gain of a few sites, not a rate. Records from the
Fitchburg DPW request (sent 30 Nov) are added to the set **only if they arrive before the first test run**, with their own count
recorded here first.

## Runs
For each storm, one box per town (network extent plus 1 km, as the Marlborough box), live settings (`proto/district_map_eval.py`
LIVE, `LF_VOUT=0`), CPU, two runs: `chunk` (`LF_DRAINNET=none`) and `drain` (`LF_DRAINNET=<town>`). The comparison is drain vs chunk,
so the restarts cancel out.

## Matching and scoring (as the district runs)
Strict match: segments within 30 m of a site (`proto/forecast_ens.py proto --dump`, as DISTRICT_MAP_PREREG.md). A site is caught when
any matched segment has P ≥ 0.5.

## Pass rule (all three)
1. **Sites:** caught sites, drain minus chunk, **≥ +2** over the 11, and no site lost.
2. **Flags:** segments with P ≥ 0.5 inside the drained town, summed over the storms, **no more than 10 % above** chunk.
3. **Mass balance:** every drain run reports `removed_minus_routed` < 1 % of captured (`drainnet.json`); a run that fails is reported
   as failed and the test cannot pass.

Reported besides, not scored: closures added and removed (listed), the first overflowing nodes, the share of dead ends treated as
outlets, run time.

## After the test
- Pass: proposed to Mo with screenshots; drainage stays off in the live model until his yes, and then only in towns with a mapped
  network (the map shows where pipes are modelled).
- Fail: recorded in PROJECT_LOG section 6; option (b), SWMM, is tested on the same set only under a new dated version of this file.
