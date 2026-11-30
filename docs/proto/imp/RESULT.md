# 1 m impervious surface in place of NLCD: result (scored once, 30 Nov 2026)

Pre-registration: `PREREG.md`. Scoring: `python proto/imp_eval.py score imp` → `result_imp.json`.

| Condition | Reference (NLCD) | 1 m impervious | Rule | Result |
|---|---|---|---|---|
| Held-out site recall | 3 of 29 | 3 of 29 | ≥ 6 | **fail** |
| Flagged segments, 7 held-out storms | 478 | 498 (ratio 1.04) | ≤ 1.5 | pass |
| Lift | 68.3 | 65.6 | ≥ 0.8 × reference | pass |
| Development labels caught | 38 | 34 | ≥ reference | **fail** |

**Verdict: fail. Not adopted.**
- **No held-out site gained.** On every held-out storm, the 1 m map gave road cells their real pavement (0 % → 50–100 % at the missed sites),
  and the model still caught the same 3 of 29 sites. Flags rose 4 %.
- **Sep2023 (calibration storm):** 4 Leominster labels lost (L023, L058, L060, L061), with 9 more flags. The calibration (CN × 0.88) was
  fitted with NLCD.
- **What it says:** more runoff from the road cell itself does not make water stand on these roads. Most of the missed sites are not
  low spots (`docs/proto/district/MISSES.md`), so the extra water runs off downhill in the 2D model. This agrees with the November
  pavement test (DCIA, ≤ 6 cm).
- **What is left:** the water people report on these streets comes out of the drainage system: undersized pipes, junction surcharge,
  clogged inlets. So the storm-drain coupling with SWMM (`docs/proto/drainage/`) is the remaining physical change for this group of
  misses. It is under development (Marlborough check running).
