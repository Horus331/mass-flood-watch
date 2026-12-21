# CAL1: tune the soak-in and water settings together, then test once (written 20 Dec 2026, before any run)

Mo agreed on 20 Dec (call) to automatic joint tuning, judged under the adoption rule of docs/proto/scoring/MEASURE.md (20 Dec).

## Tool

Ax (ax-platform, open source, Meta): Bayesian optimisation that proposes a few settings at a time, fits a model of the score, and picks
the next settings. It suits this model: each trial is a batch of storm runs on Turing (expensive, few trials), and the score is a hit
count, which has no smooth gradient. PEST++ GLM needs a gradient (number of settings + 1 runs per step) and is a poor fit for a hit
count; PEST++ iES would fit but needs much more setup. Ax runs only on our side (proposes settings, reads scores); the runs use the
existing Turing queue kinds.

## Settings tuned together (ranges fixed now)

| setting | env | deployed / GA3 | range |
|---|---|---|---|
| soak-in conductivity factor | LF_GA_KFACTOR | 0.5 | 0.1 - 1.5 |
| starting soil saturation | LF_GA_SE0 | 0.5 | 0.2 - 0.9 |
| initial loss on paved cells, mm | LF_GA_IA | 2 | 0 - 5 |
| channel roughness (Manning n) | LF_N_CHAN | 0.035 | 0.025 - 0.070 |
| floodplain roughness | LF_N_FP | 0.08 | 0.04 - 0.15 |
| red-line cut-off (scoring only, no rerun) | RULE_P | 0.5 | 0.5 - 0.99 |

Everything else as deployed, with LF_LOSS=ga. Roughness is included because the model is short of water at gauges and 2010 marks
(DEPTH1, HWM2010), and higher roughness raises water levels.

## Storms

- Tuning: the open storms (docs/proto/events_open), which no earlier choice was tuned on: the 15 with official reports, plus the 15 with
  the most crowd reports (30 storms). Score per trial: 3 % site rate with official sites weighted 1 and crowd sites 0.25.
  Tracked beside, not optimised: red-line hits and flags, and the gauge stage-rise bias (DEPTH1 tier B pairs in those storms).
  Constraint: red-line flags at most 2x deployed on the same storms.
- Test, once, with the chosen settings: the 23 held-out storms (written records, 123 sites), under MEASURE.md: adopt only if the 3 %
  rate gains 5 points or more over deployed (26.8 %) with a paired bootstrap interval above 0, and no clear red-line loss
  (3 or more sites and a third or more). Also reported: 2010 marks (HWM2010) and gauges, as depth checks.
- The 38 locked final-test storms are not run.

## Budget

6 space-filling trials, then up to 12 Ax trials in batches of 2; stop early if 4 trials in a row improve the tuning score by less than
1 site. About 30 storm runs per trial on the long partition.

## Order

After the two Thursday-critical items (SPINUP_D3, the 24 Dec test). Shadow runs keep priority over CAL1 jobs from 22 Dec 12Z.

## Amendment 1 (21 Dec 2026, before any CAL1 run): the loss family follows VOL1; corrected storm windows

1. If VOL1 adopts arm C (CN, Ia 0.05, no 2 mm/h), CAL1 tunes the CN family instead of Green-Ampt: LF_CN_SCALE 0.85 - 1.00 (fitted
   at 0.88 on one storm under the old loss chain, docs/proto/parity/BASELINE.md), LF_N_CHAN, LF_N_FP and RULE_P as above; LF_LOSS=cn,
   LF_CN_IA=0.05, LF_INFIL_MMH=0. If VOL1 adopts nothing, CAL1 runs as written (Green-Ampt).
2. Tuning storms use the corrected windows: the open runs of MISS1 view (c) (rain-OK first runs, PREREG_OPEN1 Amendment 2 and 3 reruns
   that pass the rain check). Storms whose rain fell as snow, or whose rerun is still rain-short, are left out of tuning.
3. The rest stands: ranges for roughness and RULE_P, the 2x red-line constraint, one test on the 23 held-out storms under MEASURE.md.
