# Recalibration round 1: result (3 Dec 2026)

Pre-registration `PREREG_RECAL1.md` (3afb15e8b6) with amendments 1 and 2 and their execution notes, all written before the runs they
cover. Development choice `CHOICE.md` (cb075e6072). **Verdict: not adopted. The deployed settings stay.** The adoption rule needed
"not worse" on every held-out tier and a "gain" on at least one; every tier was not worse and none showed a gain.

## The candidate
Winner on the two development storms (Sept 2023 Leominster, Aug 2021 Worcester), out of 72 combinations: curve-number factor 0.96
(deployed 0.88), soak-in 3.8 mm/h (deployed 2.0), 1 m C-CAP impervious map (deployed NLCD), crossing positions as deployed. Development
labels caught 41 vs 38, segments flagged 1.40 × (cap 1.5 ×).

## Held-out tiers (each scored once)

| Tier | Storms / sites | Deployed | Winner | Paired Δ recall (one-sided 95 % lower bound) | Not worse | Gain |
|---|---|---|---|---|---|---|
| H1 District 3, whole-District runs (`h1_result.json`) | 7 / 29 | 3 | 4 | gain bar = +3 sites; flags 0.97 × | yes | no |
| H2 held-out catalogue storms, 3 % flagged (`h2_result.json`) | 23 / 98 | 21 | 22 | +0.010 (−0.023) | yes | no |
| H3 Districts 4–6 transfer storms, 3 % flagged (`h3_result.json`) | 81 / 498 | 106.0 | 116.6 | +0.021 (+0.002) | yes | no (bar +0.04) |

H3 used the CN factor and soak-in only (impervious source and crossings as deployed, §5). Seven H3 storms failed on their first attempt
because the public road servers were down and were re-run alone (execution note); none was left out. On H3, 18 of 81 storms changed:
the winner gains up to 2.6 sites on a storm and loses up to 1. Reported, not used: rule-level site hits 18 vs 18; lift at the rule
6.9 (deployed) vs 5.8 (winner), so the winner reaches its extra sites by flagging more.

## In plain words (for the Dec 15 deck)
The main runoff settings (how much rain becomes runoff, how fast water soaks in, which impervious map is used) were tuned within published
ranges on two storms and then tested once on 111 storms never used for tuning, in three groups. The tuned settings did as well as the
deployed ones everywhere and slightly better on average, but never by the margin fixed in advance as a real improvement. Skill held; these
settings are not what limits the model. The deployed settings stay, and the next step comes from better data (drainage, culvert sizes,
town flood records), not more tuning.

## Next (TAB_BOARD Round 3)
N5 band coverage test with the deployed settings as "normal" (`docs/proto/forecast/PREREG_BAND_COVERAGE.md`); R5 Round 2 data plan.
