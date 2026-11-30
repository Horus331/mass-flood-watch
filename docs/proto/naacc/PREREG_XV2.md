# Corrected NAACC crossing positions (crossings v2): pre-registration (30 Nov 2026, before any run)

## The bug (found 30 Nov, `NAACC_FULL_PULL.md` section 4b)
`proto/naacc_merge.py` rounded NAACC latitudes to 0.001° (`num()`), so every NAACC survey sat up to 68 m off (median 16 m). Two things
followed in the live crossing set (`docs/network/crossings_all.json`):
- surveys were joined to the wrong inventory crossing, or not joined at all, within the 40 m radius;
- unjoined surveys were appended as extra crossings.

The join was also greedy in file order. Inside the District 3 box the live set has 1,343 such appended NAACC crossings; each one is a
culvert the solver opens.

## The fix (nothing tuned)
- Exact coordinates.
- Nearest pairs joined first.
- Rebuilt from the pre-NAACC inventory (git 917e48a7ac^) and the 30 Nov NAACC pull (`data/naacc/2026-11-30/`, the 8 District 3
  watersheds).
- Result in the District 3 box: appended crossings 1,343 → 884, crossings with a NAACC link 3,144 → 3,242. File
  `docs/network/crossings_all_v2.json`, used through `LF_CROSSINGS` (opt-in).

## Test: a bug fix, so the rule is "no harm" (as `proto/imp_eval.py`, tag `xv2`)
Whole District 3 radar runs `dm_<storm>_xv2` for the 7 held-out and 2 development storms, live settings, against `dm_<storm>_ref`.
Pass rule (all three):
1. **Recall:** held-out site recall not lower than the reference (≥ 3 of 29).
2. **Flags:** pooled flagged segments, candidate / reference, between 0.8 and 1.2.
3. **Development storms:** caught labels not more than 1 below the reference.

- **Pass:** proposed to Mo as the live crossing set (screenshots first). The culvert inspection list is then re-issued from it.
- **Fail:** the bug stays documented. The flagged change is read as a sign that the misplaced culverts were doing work in the
  calibration. Nothing is tuned to absorb it.
