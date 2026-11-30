# 1 m impervious surface in place of NLCD: pre-registration (30 Nov 2026, written before the grid exists and before any run)

Why: the district miss diagnosis (`docs/proto/district/MISSES.md`) found the rain excess at reported road sites near zero although the
radar had 18–107 mm. The site-cell readout (`docs/proto/turing/miss_cells/site_cells.json`) shows why at most sites: 11 of the 18 cells
read have **0 % impervious** in NLCD (30 m), although they are roads. The deployed loss is CN = IMP × 98 + (1 − IMP) × CN_pervious, × 0.88.

## Candidate (one change, nothing tuned)
- `LF_IMP_FILE=data/imp/ccap2016_d3_20m.npz`: impervious share per 20 m cell = share of 1 m pixels of class 2 "Impervious" in the
  Massachusetts C-CAP High-Resolution Land Cover 2016 (`proto/ccap_imp.py`), in place of NLCD. It enters the model exactly where NLCD
  impervious does (CN mix and Manning n).
- Everything else as the live District settings (`proto/district_map_eval.py` LIVE): CN × 0.88 **kept** (not re-calibrated), AMC II,
  LF_PARITY=1, 2 mm/h, T2 terrain, 20 m, radar (MRMS) rain.
- The grid is built once; its mean and the share of road cells it changes are reported, not used to choose anything.

## Runs
Whole District 3 radar runs `dm_<storm>_imp` for the 7 held-out storms (jul2021, sep2021, sep2022, jul2023, aug2023, aug2023b, aug2026)
and the 2 development storms (sep2023, aug2021), compared with the existing `dm_<storm>_ref` runs (same settings, NLCD).

## Measures (as DISTRICT_MAP_PREREG.md)
- **Recall:** held-out site recall: the 29 sites, strict match, caught at P ≥ 0.5. The reference catches 3.
- **Flags:** flagged segments (P ≥ 0.5) pooled over the 7 held-out storms: ratio = candidate / reference.
- **Lift:** recall / share of District 3 segments flagged.
- **Development storms:** strict labels caught on sep2023 and aug2021 (all their labels), candidate vs reference.

## Pass rule (all four)
1. **Recall:** at least 6 of 29 (+3 over the reference).
2. **Flags:** ratio ≤ 1.5.
3. **Lift:** not below 0.8 × the reference lift.
4. **Development storms:** caught labels not fewer than the reference.

**Honest caveat, stated before any run:** the 29 held-out sites were inspected (descriptively) in MISSES.md, and the reason for this
candidate came from that inspection. So a pass here is weaker than a clean out-of-sample pass. The candidate must also hold on new
labels: the forward-test storms and the town/DPW records as they arrive.

## After
- Pass: proposed to Mo with screenshots, as an input change for the live District and box runs (also the forecast). Nothing changes
  live before his yes.
- Fail: recorded in PROJECT_LOG §6; no variant without a new pre-registration.
