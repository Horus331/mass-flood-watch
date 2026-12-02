# Proposal (draft, nothing run, nothing live): show each forecast as a dry / normal / wet band (2 Dec 2026)

T5 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md` (Mo-delegated). Prof. Tao (1 Dec): use lower and upper ballpark
values instead of exact real-time soil values. Prof. Albano (?) (1 Dec): conditions before the storm (recent rain, frozen ground) should
enter; with wet weeks "a big storm becomes relative".

## What we already know (do not repeat)
- **Ground condition matters most.** Sensitivity study (development storm): frozen ground +174 % closed road length, wet soil +67 %,
  dry soil −40 % (`claude/model_colab/2026-12-01_Sensitivity_Top5.md`).
- **Picking the ground state automatically has not helped so far.** The NRCS 5-day-rain rule (AMC I/II/III) lowered skill on the held-out
  storms (23 Oct, `docs/proto/runoff/AMC.md`: variant A; sep2023 calibration broken). Scaling the curve number by NWM soil saturation
  (variant C) gained 3 held-out sites but with a bootstrap lower bound of 0; not adopted. Five-day rain misses why some storms were wet
  (10-day rain, river baseflow).
- **The calibrated "normal" is not average soil.** CN × 0.88 also stands in for missing storm drains; ARC III over-floods (41 of 47 new
  closures unreported, 15 Nov). So "wet" is an upper bound, not a best guess.
- **The live ground state is already computed** every cycle (`proto/ground_state.py` → `ground.json`): 5-day radar rain class, frozen-ground
  index (CFGI, Molnau & Bissell 1983), NWM soil saturation percentile. Shown as context only.

## Proposal
1. **Keep the headline forecast at the calibrated "normal" ground** (no change to the live rule).
2. **Add two bound runs** for the issue member of each fired cycle: **dry** (ARC I) and **wet** (ARC III); when the frozen-ground index says
   frozen, the upper bound is **frozen** (Knisel 1985 rule, already in the code) instead of wet. Cost: +2 box runs per fired cycle on free
   GitHub runners (80–95 min each for the forecast window, `docs/proto/forecast/LATENCY.md`; in parallel).
3. **Show a band per road:** "closes under normal ground", "closes only if the ground is wet / frozen", "closes even if dry". The
   ground-state card says which side is more likely today (5-day rain class, frozen index, soil percentile), as a label, not a switch.
4. Network consequences (access, delay) reported for normal and for the upper bound.

## What would justify it (pre-registration draft; frozen only with Mo's yes)
- **Coverage test (held-out storms, existing catalogue):** run the dry and wet bounds on the 23 held-out District 3 storms. Measure: share
  of reported sites caught by the band (normal ∪ upper) vs normal alone, and the flags added. Useful if the upper bound adds report sites
  at a lift ≥ the normal rule's lift and flags ≤ 2 × normal. A wide band that catches more only by flagging everything fails.
- **Forward test (reporting):** for each storm, which band the reported sites fell in, and whether the ground-state label pointed the right
  way.
- Frozen ground: no held-out storm is frozen (catalogue June–September); it stays a labelled scenario until a winter storm is scored.

## Not proposed
Switching the headline forecast by the ground state (already tested and not adopted). Exact soil moisture as a model input.
