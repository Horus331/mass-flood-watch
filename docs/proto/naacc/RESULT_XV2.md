# Crossings v2 (corrected NAACC positions): result of the no-harm test (scored once, 30 Nov 2026)

Pre-registration: `PREREG_XV2.md`. Scoring: `python proto/imp_eval.py score xv2` → `docs/proto/imp/result_xv2.json`.

| Condition | Reference (live) | Corrected positions | Rule | Result |
|---|---|---|---|---|
| Held-out site recall | 3 of 29 | 3 of 29 | ≥ reference | pass |
| Flagged segments, 7 held-out storms | 478 | 477 (ratio 1.00) | 0.8–1.2 | pass |
| Development labels caught | 38 | 33 | ≥ reference − 1 | **fail** |

**Verdict: fail.** The corrected crossing set does not go live.

- **Held-out storms:** nothing changes on the 7 held-out storms (same sites, ±5 flags per storm).
- **Calibration storm:** the whole loss is on sep2023. Five Leominster storm reports are no longer caught: L038, L044, L045, L081 and L088.
  That is the storm the model was calibrated on (CN × 0.88), with the misplaced culverts in place. Aug2021 is unchanged.
- **What this says, as the pre-registration expected:** some of the misplaced or duplicate culverts were doing work in the calibration.
  The deployed model's fit to Leominster depends in part on that bug. Nothing is tuned to absorb this.
- **The bug stays documented:**
  - `proto/naacc_merge.py` is fixed in the code, so any future rebuild is correct.
  - The live model keeps `crossings_all.json` until a recalibration is done as a whole, with its own pre-registration. That is a
    decision for Mo and the advisors, not taken here.
- **The culvert inspection list (`INSPECTION_V2.md`) is not affected.** It is a readout of the existing runs with the NAACC records
  linked correctly.
