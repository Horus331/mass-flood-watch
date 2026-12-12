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

## Step 2: held-out checks (scored 12 Dec ~21:00Z; `python proto/coldseason.py heldout` -> `heldout_gauges.json`)

4 held-out storms (mar2014cold and oct2014cold have no radar rain, PREREG note 20:00Z), 6 gauge rises.

| check | rule | result | |
|---|---|---|---|
| 1 gauges | median abs ln improves by ≥ 0.25 and bootstrap 2.5th pct > 0 | +0.274, 2.5th pct 0.000 | **fail** |
| 2 gauges | R median ratio 0.67–1.5 | 0.125 | **fail** |
| 3 road sites | top-3 % share no lower | not run: R = S0 on 3 of 4 storms and checks 1-2 already fail | — |
| 4 quiet storms | R flags ≤ 1.5× S0 | passes by construction: none of the 5 is frozen, so R = S0 there | pass |
| 5 summer | bit-identical | passes by construction: R only differs on CFGI-frozen storms | pass |

**Verdict: not adopted. Nothing changes in the live model.** Thawed winter ground keeps today's setting, and the frozen setting
cannot be judged with one frozen held-out storm (the pre-registered minimum is 3).

Per storm (observed rise / today's model / rule R, metres):
- oct2017cold: 01109730 0.93 / 0.21 / 0.21
- oct2017bcold: 01103280 0.41 / 0.01 / 0.01 (no modelled rise)
- jan2018cold (frozen, R = S2): 01098500 0.23 / 0.03 / 0.06; 01098530 1.10 / 0.49 / 0.85
- dec2020cold: 01124000 0.80 / 0.01 / 0.01; 01125000 0.47 / 0.01 / 0.01 (no modelled rise)

## What this means for the next step

- The frozen-ground setting moved the one frozen storm the right way (Stillwater 01098530: 0.49 -> 0.85 m against 1.10 observed),
  and in apr2018 it was the only arm that moved a gauge. It stays opt-in until 3 frozen storms with radar rain and gauges exist.
- The bigger winter gap is not the soil setting. The model gets about 2 mm of rain excess from a 40-50 mm storm and its 20 km boxes
  take no river inflow from upstream (`inputs.inflows: none`), so the gauged rivers barely rise (median ratio 0.13-0.38; 3 of 6
  held-out gauges show no modelled rise at all). Upstream river inflow at the box edge (IMPROVE_20 item 9, `LF_INFLOW`, tried only
  in Vermont) is the next test, with its own pre-registration. It also matters for summer storms on the same rivers.
