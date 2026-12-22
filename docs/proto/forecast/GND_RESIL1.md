# GND_RESIL1: keep the frozen-ground reading through a failed fetch

Written 22 Dec 2026 ~00:55Z, before the change ran in the forecast workflow.

## Problem
`docs/site/data/ground.json` frost went "unknown" at 19:55Z on 21 Dec: one try at the Iowa Environmental Mesonet KORH climate report
failed with "Network is unreachable" (`proto/ground_state.py`, no retry). Until 14:42Z it read thawed, CFGI 2.5 (frozen at 83). Frozen
ground is one of the pre-storm conditions the advisors asked to track, and Thursday 24 Dec is the first big rain of the cold season.

## Change (`proto/ground_state.py` only)
- The climate fetch tries 3 times (waits 10 s, 30 s).
- If it still fails, the frost block is the last good one from the previous `ground.json`, marked `carried: true` with `read_at` (the
  time of the reading) and `age_h`, when that reading is under 48 h old. Older or none: "unknown", as before.
- A good reading now records `read_at`. Wetness and soil blocks unchanged.

## Checks (written before running)
1. Selftest: a forced fetch failure gives the last good state with its time, never "unknown" when a reading under 48 h old exists;
   carried twice it keeps the original time; past 48 h it is "unknown".
2. No change to the wetness or soil blocks (code untouched; compare the next file's blocks).
3. The next forecast.yml publish (22 Dec 02:40Z slot) shows the frost state known.

## Result
- Check 1: selftest passes (22 Dec ~00:55Z).
- Check 3: passes. ground.json made 22 Dec 02:52Z (forecast slot) reads frost thawed, CFGI 0.0, a fresh reading (read_at 02:52Z, not carried).
- Check 2: passes. Wetness (normal, 5-day 18.1 mm) and soil (normal) blocks are present and written as before.
