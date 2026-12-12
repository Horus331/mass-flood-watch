# Cold-season ground settings: result

Pre-registration: `PREREG.md` (with its execution notes). Runs: Turing CPU build, `cold<s>v2_<storm>`, results in `docs/proto/turing/`.

## Step 1: the rule, fixed on the 2 development storms (12 Dec 2026 ~20:55Z, before any held-out result was read)

`python proto/coldseason.py rule` on apr2018cold + nov2018cold (5 gauge rises ≥ 0.05 m), numbers in `dev_gauges.json`:

| arm | ground setting | gauges | median abs ln(model / observed rise) | median ratio |
|---|---|---|---|---|
| S0 | today's (AMC II, 2 mm/h) | 5 | 0.968 | 0.38 |
| S1 | wet (AMC III) | 5 | 0.968 | 0.38 |
| S3 | no soaking-in (0 mm/h) | 5 | 0.968 | 0.38 |
| S2 | frozen (CFGI frozen CN, 0 mm/h) | 3 (nov2018 S2 still running) | 1.166 | 0.311 |

**non-frozen arm: S0** (an exact tie on all three; the pre-registered tie rule keeps today's setting).

So rule R = S2 on CFGI-frozen storms, S0 on every other storm. On thawed winter ground nothing changes.

What the tie shows (read on the development storms only):
- The arms do change the flood maps: land wetter than 0.1 m is 0.86 km² (S0), 0.92 (S1), 1.53 (S3), 7.90 (S2) in apr2018cold.
- They barely move the gauges. The rain excess the solver gets is 1.9 mm (S0) and 2.6 mm (S1) of a 43 mm box-mean storm, and the
  gauged rivers drain 75 km² or more, mostly from outside the 20 km box. One gauge (01095434) shows no modelled rise in any arm.
- The model under-predicts every winter gauge rise (median ratio 0.38). The ground settings tested are not the reason for that gap.

## Step 2: held-out checks

Filled in after this section is committed.
