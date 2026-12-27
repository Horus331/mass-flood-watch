# The headline measure (adopted 14 Dec 2026)

Every model change, test and report from now on is judged first by one number.

**Prediction rate at a 3 % road budget, on held-out storms.**
Rank all road segments in the box by the model's flood score for the storm, keep the top 3 % (the "budget"), and count the share of
reported flood sites (held-out storms only) that fall inside that 3 %. This is the success/prediction-rate curve of Chung & Fabbri (2003),
read at one fixed budget, and is the same quantity as `site recall @3 %` in `proto/score_v2.py` and `proto/inlets_eval.py`.

| item | value (13 Dec 2026, pin c062fd6) |
|---|---|
| held-out pool | 23 storms, 98 report sites (`heldout23`) |
| baseline prediction rate @3 % | **23.5 %** (23 / 98); **26.8 %** (33 / 123) with written records, from 15 Dec |
| next target | 30-35 % |
| long-term aim | about 70 % at a 10 % budget (today 46 %) |

Always reported beside it:
- **Red-line rate**: share of the same sites on roads the live rule paints red (p_close >= 0.5). Baseline 6.1 % (6 / 98).
- **Share of roads flagged** by the rule, so a higher red-line rate can't come from painting more roads.
- Storm count and site count, and the 90 % cluster-bootstrap interval where the run computes it.
- **Comparisons on the same sites** (added 15 Dec, `STATIC_COMPARE.md`): chance 6.6 % (7.2 % with written records); the static
  flood-zone x low-ground x road-type x traffic score (H x V x C) **31.6 %** (31 / 98), or 29.3 % (36 / 123) with written records,
  against the model's 23.5 % and 26.8 %. In District 3 the static score matches or beats the model at 3 % (difference not significant
  with written records), because District 3 reports lean to busy roads (reported segments are 25 % arterials vs 4 % of all roads, BENCHMARK_v3): traffic
  finds where floods get *reported*. The model's added value shows where reports are more varied: Districts 4-6, model 20.6 % vs static
  9.6 % (HYBRID_v3, Test 2). At the red line the model holds level (6/98 each; 10/123 vs 7/123). The 30-35 % target is about where the
  static score already sits in District 3, so a District 3 gain is only claimed with this comparison beside it.

Reading a change:
- A change smaller than about **5 points** (about 5 of 98 sites) may be noise and is reported as "no clear change".
- Dev storms (sep2023, aug2021) are shown but never pooled into the headline. Locked and FROZEN_FINAL storms are never run or scored
  until the end.
- Pre-registered pass rules (PROTOCOL v2 §5a and each PREREG) still decide adoption; this file fixes how results are stated, not those rules.

Reference: Chung, C.-J. F. and Fabbri, A. G. (2003). Validation of spatial prediction models for landslide hazard mapping. Natural Hazards 30, 451-472.

## Adoption rule for new model parts (changed 20 Dec 2026, Mo's call)

Why it changed: GA3 soak-in raised the 3 % rate on the 23 held-out storms (34.1 % vs 26.8 %) and on the official labels of the open
storms (33.3 % vs 28.2 %), but was rejected because it lost 2 of 2 official red-line hits on the open storms. A count of 2 is too small to
decide on alone. Also, every new part so far was tried with hand-set values on top of a model tuned mostly on Sep 2023. This change was
written after GA3's results were seen, so GA3 judged under it is recorded as such.

From now on:
1. Decider: the 3 % prediction rate on storms not used for tuning (held-out, then open storms), with a paired bootstrap interval over
   storms. A gain under 5 points, or an interval that includes 0, is noise.
2. Red-line rate and the share of roads flagged are always reported beside it. They veto only when the loss is clearly large: red-line
   hits drop by at least 3 sites and by at least a third, or the share of roads flagged at the red line more than doubles.
3. Calibrate, then test: a new part gets its free settings tuned together with the existing ones (curve number scale, infiltration,
   red-line cut-off) on the tuning storms only (the 2 practice storms plus leave-one-storm-out over the held-out set), then is scored
   once on storms it was not tuned on. The 38 locked final-test storms stay untouched.
4. A part that passes goes first to a shadow run beside the live forecast, then live with a changelog entry.

5. Target (Mo agreed 20 Dec 2026): a 3 % rate of 32 % or more on held-out storms is the first real gain over 26.8 %; 30 % could be noise.

Note (27 Dec 13:55Z, autopilot read of docs/proto/events/storms.csv; held-out results not opened): the 23 held-out storm entries are 20 separate
weather storms (sep2018, sep2018w and sep2018m are all ev20180917; jun2020 and jun2020b are ev20200628), all May to September. Any bootstrap
or interval for the held-out 3 % rate (26.8 %) should resample the 20 weather storms, with the entries of one storm kept together, not 23.
