# P4 re-evaluation on the fine-grid base: design DRAFT (not frozen, nothing run)

Draft 6 Dec 2026 (16:00 ET) for review before freezing. Brief: `claude/model_colab/2026-12-04_Prompt_Physics_Round2.md` §P4.
It is frozen (committed as `PREREG_P4.md`) only after (a) the P1 working grid is decided, (b) the P1.3 checks are read and
(c) the P2 Marlborough development check is done, and before any P4 run. Open questions for Mo / the steering tab are in §6.

## 1. Base

The P1 working grid g (10 m by the frozen rule), nested in the 20 m District run as in P1 Amendment 1, deployed settings otherwise.

## 2. Development storms and score (choices only)

- Boxes: L1 and L2 (Leominster, 11 Sep 2023, calibration storm), W1 (Worcester, 19 Aug 2021), M1 (Marlborough, 18 Aug 2023).
- Development score S = labels caught at P >= 0.5 (Leominster storm reports + DPW points in L1/L2 within 30 m, Worcester labels in W1,
  Marlborough M1–M8 in M1) plus depth observations inside a box whose verdict is "inside" or "above"
  (`depth_obs.py compare`), each counted once.
- Flags F = segments closed at P >= 0.5 inside the four boxes.

## 3. Order and keep rule (brief §P4, design 2)

Groups added one at a time, in this order: (1) buildings (P1.3), (2) 1 m impervious / pavement runoff, (3) crossings v2 + D1 and
Marlborough culvert sizes, (4) drainage: inlets → pipes → clogging (P2 settings), (5) CN factor and soak-in retuned on the four boxes
(the recalibration-round-1 grid), (6) antecedent band (reported as a band, not in the headline).
A group is kept only if S rises by at least 1 and F stays <= 1.5x F of the step before; otherwise it is dropped and the next group is
tried on the previous base. Within a group with settings (5), the setting is chosen by the same rule; ties go to the fewest changes.

## 4. Held-out, once, after the winner is frozen

- H1: the 7 held-out District 3 storms, 29 sites; H2: 23 held-out storms, 98 sites, paired recall at 3 % flagged; the Worcester
  Sept 2021 site test (`docs/proto/worcester/PREREG_SEP2021_SITES.md`) when the records arrive. Bars as in `PREREG_RECAL1.md`:
  not worse (H1 sites >= deployed, flags <= 1.5x; H2 one-sided lower bound >= -0.02) and a gain in at least one tier
  (H1 >= deployed + 3 sites; H2 delta >= +0.04 with lower bound > 0).
- Locked storms untouched. Adoption into the live model needs Mo's yes.

## 5. Report

A per-mechanism table: what each group changed in S, F and depth, and why it was kept or dropped.

## 6. Open questions before freezing

1. **Held-out at the fine grid needs production boxes (P1.4).** The held-out sites are spread over District 3; running g around
   each one means fine boxes around 29 + 98 sites (or the District at g, which at 10 m is ~4× the 20 m cells). The compute
   plan and box layout must be fixed before freezing. Estimate from the P1 timings (not measured): the whole District 3 at 20 m
   solves in 4–7 min on an A100 (17.6 M cells); at 10 m (70 M cells, half the time step) roughly 8× that, ~30–60 min per storm,
   so H1 + H2 at 10 m as whole-District runs looks feasible on free A100s. **Measured 6 Dec (probe `probe_d3_10m_sep2023`, whole
   District 3 at 10 m, calibration storm, solve only, no scoring; Turing diag `diag/diag_probe_d3_10m_b.md`):** job 56 min on one
   A100 (snapshots 0–72 of 36 h all written; solve ~50 min), host memory peak ~240 GB (at the 240 GB request, so 10 m District
   jobs need >= 256 GB), run folder 195 GB (184 GB of half-hourly depth, velocity and flux snapshots). For ~30 held-out storms the
   snapshots would need ~6 TB unless velocity/flux snapshots are turned off or each run's folder is cleared after its post step.
2. Whether the Marlborough sites, now development data, may still count in S (yes in this draft).
3. Whether depth observations count in S or are reported only (counted in this draft, one point each).

## 7. Update 9 Dec 2026 (still a draft; nothing run)

- **Base grid:** 1 m (Mo, 7/8 Dec; PREREG Amendment 2). Convergence with buildings + inlets on clean rain: M1 passes 2 m vs 1 m
  (100 % same closures), W1 fails (94.8 %), so 1 m stays (`docs/proto/turing/finegrid/<box>_readout_bi2.json`). §1's "10 m" is
  superseded.
- **Precondition (b) met:** the P1.3 building checks pass in all four boxes under Amendment 3 (flat roofs, 2 m road strips).
- **Precondition (c):** the P2 development check is done but the coupler re-captures the water it returns
  (`docs/proto/drainage/P2_1M_RESULT.md`), so group (4) can enter P4 only as inlets (point sinks, `LF_INLETS`) until a coupler fix
  is amended and checked; pipes, clogging and blocked culverts wait.
- **Measured 1 m cost with buildings + inlets (Turing CPU build, 16 cores; inlet runs cannot use the GPU build, whose mass file
  books no sink):** M1 (6.2 km², 18 h storm) 2.6 h; W1 (5.8 km², 18 h) 14.1 h; L1/L2 (36 h storm) > 14 h, still solving. Without
  inlets on the A100 the same 1 m boxes solved in 0.3–1.0 h (5 Dec).
- **Consequence for open question 1:** a whole-District 1 m run is out of reach (~7 billion cells), so held-out at 1 m means one
  nested box per held-out site cluster. With 29 (H1) + 98 (H2) sites and ~3–15 h per box-storm job (16 cores each), H1 alone is ~100–400
  job-hours; H2 roughly 4× that (Turing allows many such CPU jobs at once). Options to decide before freezing: (i) H1 only at 1 m, H2 at the deployed 20 m as now;
  (ii) both at 1 m with clusters merged into fewer, larger boxes; (iii) inlets on the GPU once a sink-booking build exists.
