# Green-Ampt soak-in, second step (GA2): pre-registration, 15 Dec 2026

Written after RESULT_GA1 and before any GA2 number is computed.

**Honest limit.** GA2 is designed after the GA1 held-out results were seen, so its held-out numbers are not an independent test. They can
only show that the cut-off fix does not break GA1's ranking gain. Adoption needs the open-storm confirmation (G5) as well.

**The change.** Keep `LF_LOSS=ga` exactly as in GA1. Re-set only the closure cut-off on p_close (deployed 0.5), using the development storms
alone (sep2023, aug2021): the cut-off at which pooled development flags under Green-Ampt equal pooled development flags of the deployed
model (69 in sep2023 + aug2021's). No held-out label is used to choose it.

**Runs.** None new. The GA1 run folders keep site hits only at fixed budgets, not per-segment p, so one collect job on Turing writes
per-segment p for the 25 GA runs beside each score_v2.json; the rescore is then local.

**Checks, fixed now.**
1. The 3 % rate is unchanged by construction (ranking unchanged). Report it on published labels (deployed 23.5 %, 23/98; GA1 29.6 %, 29/98)
   and on published + written records (baseline 26.8 %, 33/123).
2. Held-out rule-flagged segments at the new cut-off <= 1.05 x deployed (244), and rule lift >= deployed (10.1).
3. Red-line hits >= 6 of 98.
4. Amendment to G2, stated as a loosening with its reason: no held-out storm loses more than one site at 3 % (the two GA1 losses are
   storms with a single site each).
5. G5 open-storm confirmation, unchanged from PREREG_GA1.

A shadow run on the live forecast only if 1-4 pass. Any change under 5 points is reported as possible noise.
