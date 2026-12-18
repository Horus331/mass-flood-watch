# Green-Ampt soak-in, third step (GA3): pre-registration, 18 Dec 2026

Written after GA2 (`ga2_eval.md`) and before any GA3 number is computed. Mo agreed on 18 Dec to keep soak-in and tune it rather than drop it.

**Where GA2 stands.** Green-Ampt (`LF_LOSS=ga`, GA1 settings) ranks roads better on the 23 held-out storms: 3 % rate 29.6 % (29/98)
against 23.5 % deployed, 34.1 % (42/123) against 26.8 % with written records. GA2 set the closure cut-off on the 2 practice storms so their
red-line flags matched the deployed model (118 vs 120) and failed one check: 269 held-out red-line flags against a cap of 256 (1.05 x 244).

**Honest limit.** GA3 is designed after GA1 and GA2 held-out results were seen. Its held-out numbers are a second look, not an independent
test. The decision rests on the open storms (G5), which no soak-in run has touched.

**The change.** `LF_LOSS=ga` exactly as GA1 (`LF_GA_KFACTOR=0.5`, `LF_GA_SE0=0.5`, `LF_GA_IA=2`, `LF_INFIL_MMH=0`). Only the closure
cut-off on p_close moves. It is set on the practice storms alone (sep2023, aug2021, the same per-segment p as GA2, `segp.json`): the
cut-off at which the pooled practice-storm flags come closest to **108 = round(0.90 x 120)**, ties to the higher cut-off. The 0.90 margin
uses one held-out number from GA2 (its held-out flags ran 10 % above deployed when the practice flags matched); that is why the held-out
checks below are not the decision.

**Held-out second look (23 storms, no new runs; `proto/runoff/ga2_cutoff.py` with `GA_STEP=ga3`).** Same checks as GA2:
1. 3 % rate (unchanged by construction; reported on published and written records).
2. Red-line flags <= 256 and rule lift >= 10.1.
3. Red-line hits >= 6 of 98.
4. No held-out storm loses more than one site at 3 %.

**Decision: open storms (G5 of PREREG_GA1, rule of PREREG_OPEN1 section 2).** One Green-Ampt run per open storm that has a finished
baseline (`open_base_v1`: 62 storms; `open_a2_v1`: the Amendment 2 reruns that finish), same boxes and windows, plan
`proto/turing/plans/open_ga3_v1.json`, cut-off as above (`SCORE_RULE_P`). The Green-Ampt arm runs at a newer pin than the baseline; every
model change between the two pins is opt-in (curbs, Green-Ampt), so the baseline path is the same code. Adopted only if:
- official labels: red-line hits gained − lost >= 0, pooled;
- red-line flagged segments rise by no more than 10 % pooled;
- held-out checks 2-4 hold.
Reported beside, not deciding: the 3 % rate on the open storms (official and crowd apart), and storms where one arm failed.
Amendment 2 storms are reported apart. Nothing is tuned on the open storms; a fail there is reported and not retuned on them.

**If adopted.** A shadow run on the live forecast first, then live with a CHANGELOG entry, as for every change.

**Not part of GA3.**
- The drainage-area culvert scaling that went live on 18 Dec changes only the live culvert feed (NWM reach flow against culvert
  capacity), not the storm runs, so it cannot move these flag counts.
- Starting wetness by storm and place (GA4: the starting soil fill `Se0` per cell from NWM topsoil saturation or the 5-day radar rain,
  in place of 0.5 everywhere). Soils are already per place (SSURGO per map unit); the starting wetness is the part that is one number.
  GA4 gets its own pre-registration before any of its runs.
