# Recalibration round 1: choice on the development storms (3 Dec 2026)

Pre-registration `PREREG_RECAL1.md` (3afb15e8b6), §4 rule applied by `proto/recal_eval.py dev` (full table `dev_table.json` / `.csv`).
All 72 combinations × 2 development storms complete (144 runs on Turing, none failed). **No held-out storm has been run or read.**

## Check
The deployed combination, rerun in this round, reproduces the 30 Nov reference exactly: Sept 2023 33 of 90 labels, Aug 2021 5 of 14.

## Result
| Combination | Settings changed | Sep 2023 labels caught | Aug 2021 labels caught | H (pooled) | F (segments flagged) |
|---|---|---|---|---|---|
| **Winner `x1_cn96_i38_c`** | 3 | 35 / 90 | 6 / 14 | **41** | **421** (165 + 256) |
| Deployed `x1_cn88_i20_n` | 0 | 33 / 90 | 5 / 14 | 38 | 301 (135 + 166) |

- Winner settings: crossing positions **v1** (unchanged), curve-number factor **0.96** (was 0.88), constant soak-in **3.8 mm/h**
  (was 2.0), impervious map **C-CAP 2016 1 m → 20 m** (was NLCD 2021).
- Flag cap 1.5 × 301 = 451.5; 49 of 72 combinations eligible. Winner's flags are 1.40 × deployed.
- The highest H overall (47, `x1_cn100_i13_c`) flags 741 segments and is not eligible.
- Next four eligible (all H = 39): `x1_cn88_i13_n`, `x1_cn92_i20_n`, `x1_cn92_i38_n`, `x1_cn92_i20_c`.
- No eligible combination uses crossing set v2 in the top five.

## What happens next (as pre-registered, §5)
The winner is not the deployed combination, so the round continues to the held-out test, run once, in order H1 → H2 → H3; a tier that
fails "not worse" ends the round. Nothing live changes; adoption needs Mo's yes after the result.

Caveat (development only): the gain is +3 labels on two storms (+2 Sept 2023, +1 Aug 2021) with 40 % more flagged segments; whether it
holds is the held-out test's question.
