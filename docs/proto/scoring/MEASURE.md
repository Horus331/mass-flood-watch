# The headline measure (adopted 14 Dec 2026)

Every model change, test and report from now on is judged first by one number.

**Prediction rate at a 3 % road budget, on held-out storms.**
Rank all road segments in the box by the model's flood score for the storm, keep the top 3 % (the "budget"), and count the share of
reported flood sites (held-out storms only) that fall inside that 3 %. This is the success/prediction-rate curve of Chung & Fabbri (2003),
read at one fixed budget, and is the same quantity as `site recall @3 %` in `proto/score_v2.py` and `proto/inlets_eval.py`.

| item | value (13 Dec 2026, pin c062fd6) |
|---|---|
| held-out pool | 23 storms, 98 report sites (`heldout23`) |
| baseline prediction rate @3 % | **23.5 %** (23 / 98) |
| next target | 30-35 % |
| long-term aim | about 70 % at a 10 % budget (today 46 %) |

Always reported beside it:
- **Red-line rate**: share of the same sites on roads the live rule paints red (p_close >= 0.5). Baseline 6.1 % (6 / 98).
- **Share of roads flagged** by the rule, so a higher red-line rate can't come from painting more roads.
- Storm count and site count, and the 90 % cluster-bootstrap interval where the run computes it.

Reading a change:
- A change smaller than about **5 points** (about 5 of 98 sites) may be noise and is reported as "no clear change".
- Dev storms (sep2023, aug2021) are shown but never pooled into the headline. Locked and FROZEN_FINAL storms are never run or scored
  until the end.
- Pre-registered pass rules (PROTOCOL v2 §5a and each PREREG) still decide adoption; this file fixes how results are stated, not those rules.

Reference: Chung, C.-J. F. and Fabbri, A. G. (2003). Validation of spatial prediction models for landslide hazard mapping. Natural Hazards 30, 451-472.
