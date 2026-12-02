# Responder-delay index: definition (draft, fixed 2 Dec 2026 before any number was computed)

T3 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md` (Mo-delegated). Prof. Tao (1 Dec): define our own resilience index for
this problem, e.g. the extra time first responders need. Reporting only; nothing live changes.

## From the literature (used as is)
- Travel-time delay as the network performance loss: Ganin et al. (2017), Science Advances 3(12), e1701079 (delay relative to the
  undisrupted network).
- Response-time standards: hospital (emergency department) 30 min, Carr et al. (2009); fire 8 min travel, NFPA 1710 (2020); police 4 min,
  Chung et al. (2024). Same limits as the deployed access step.
- Network, travel times and residents: `proto/resilience.py` as deployed (node = segment, free-flow speed by class, Pregnolato depth–speed
  slowdown, 2020 Census blocks to the nearest road point, a resident on a closed segment has no route).

## This work's proposal
For service s (fire, hospital/ambulance, police), resident i, at one moment of the storm:
- dry time T0_i,s and wet time T_i,s = shortest travel time from the nearest open facility of s (minutes); a facility on a closed segment is
  not a source.
- **extra minutes** D_i,s = T_i,s − T0_i,s; **no route** when T_i,s is infinite (or beyond 3 × the limit, the search horizon).
- **Responder-delay index** RDI_s = population-weighted mean of min(D_i,s, 3 L_s) / L_s over all residents of the District, where L_s is the
  service limit and residents with no route count as 3 L_s. 0 = no delay anywhere; 1 = on average a full limit added per resident.
- Reported with it: residents with any delay (D > 0.5 min), median and 90th percentile of D among them, residents pushed over the limit
  (T0 ≤ L, T > L), residents with no route.

## Where it is computed
The storm peak (frame with the most closed segments) of the two whole-District runs `docs/proto/turing/d3_sep2023_t2/` (calibration storm)
and `d3_sep2021_t2/` (held-out storm), whole-segment closure as deployed. One figure: distribution of extra minutes per service, both storms.

## Addendum 1 (2 Dec 2026, TAB_BOARD round 2 N4; fixed before any number): duration over the storm
Prof. Tao's "5 minutes vs 3 hours" is about how long the delay lasts, which the peak-frame index misses. Same definitions, same runs, same
whole-segment closure as deployed, computed at **every 30-min frame** of the 48 h window (trapezoid weights as `proto/cascade.py`):
- **RDI_s(t)** per frame; reported: its peak, the hours with RDI_s(t) ≥ 0.01, and its mean over the hours with at least one closed segment.
- **Delayed coverage, person-hours** H_s = ∫ (residents with D > 0.5 min or no route) dt.
- **Extra-travel exposure, person-minute-hours** X_s = ∫ Σ_i w_i · min(D_i,s, 3 L_s) dt (no route = 3 L_s), with X_s / H_s = the average extra
  minutes of a delayed resident over the storm.
No pass bar; reporting only. Figure: RDI_s(t) per service, both storms.
