# Recalibration round 1: pre-registration (2 Dec 2026, committed before any run)

Brief: `claude/model_colab/2026-12-02_Prompt_Full_Recalibration.md` (Mo's go 2 Dec 10:42 ET). One recalibration round: four settings tuned
**together on the development storms only**, the best combination chosen by the rule in §4, then scored **once** on held-out storms
against the bars in §5. Nothing live changes; adoption needs Mo's yes after the result.

Why one round and not a search over test storms: since November each improvement was tested alone against the deployed settings, and
some (corrected crossing positions) failed partly because the deployed fit relies on the old data (`docs/proto/naacc/RESULT_XV2.md`).
A joint retune is fair to them; doing it on test storms would destroy the out-of-sample claim.

## 1. Candidates (tuned together, full grid)

| Setting | Deployed | Values | Env | Why in |
|---|---|---|---|---|
| Crossing positions | v1 | v1, v2 | `LF_CROSSINGS=docs/network/crossings_all_v2.json` for v2 | v2 is correct data (rounding bug fixed 30 Nov); failed only as a swap without recalibration |
| Curve-number factor (ARC II ×) | 0.88 | 0.80, 0.84, 0.88, 0.92, 0.96, 1.00 | `LF_CN_SCALE` | the main calibrated knob; soil wetness is rank 2 in `docs/proto/phase1/SENS_TOP5_PREREG.md` |
| Constant soak-in | 2.0 mm/h | 1.3, 2.0, 3.8 | `LF_INFIL_MMH` | rank 5 in the sensitivity study; NRCS HSG C range |
| Impervious map | NLCD 2021 30 m | NLCD, C-CAP 2016 1 m → 20 m | `LF_IMP_FILE=data/imp/ccap2016_d3_20m.npz` | better data; earlier tested alone only (`docs/proto/imp/RESULT.md`) |

2 × 6 × 3 × 2 = **72 combinations**, including the deployed one (rerun in this round so every combination uses the same code).
Value lists as in the brief, not trimmed: the runs are on WPI's Turing cluster (free), about 10–15 min GPU solve plus 25–40 min CPU
post-processing per run (measured on `dm_*_imp`, 30 Nov).

## 2. Fixed, not tuned
- **Grid 20 m** (sensitivity rank 4; 10 m adds artifacts, `docs/proto/res10m/FINDINGS.md`; 40 m not a candidate for street scale).
- **Closure depth 0.30 m and spread 0.10 m** (physical, sourced: Pregnolato et al. 2017; Shand et al. 2011), second-deepest rule.
- **Manning's n** (channel and ground: little or minor effect in the sensitivity study).
- **Forecast rules** (2 of 8, nowcast blend, rain/snow split), **start-up rule** (`PROTO_RES_CONSISTENT=1 PROTO_RC_START_H=rain`),
  T2 terrain (`LF_NOTCH_FIX=1 LF_CHAN_ENFORCE=1`), AMC II, access thresholds 30 / 8 / 4 min.
- **Storm-drain pipes: out of this round** (networks for three towns only; drainage line paused, log §6).
- Everything else as in `proto/district_map_eval.py` `LIVE`.

## 3. Storms
- **Development (tuning):** Leominster 11 Sep 2023 (`sep2023`, 36 h) and Worcester Aug 2021 (`aug2021`, 18 h), whole District 3 radar runs
  as `proto/district_map_eval.py` (`DEV`), labels = their strict label matches in `seg.json` (reference 2026-11-30: 33 of 90 and 5 of 14).
- **Held-out:** the 7 District 3 storms of the District runs (`OOS`: jul2021, sep2021, sep2022, jul2023, aug2023, aug2023b, aug2026;
  29 sites), the 23 held-out District 3 catalogue storms (98 sites), the 81 District 4–6 transfer storms (498 sites).
- **Locked, not run, not read:** aug2015, aug2018, aug2020, jul2018, oct2016.
- **No held-out storm is run or read in §4.** Held-out runs are queued only after the choice is committed.

## 4. Choice on the development storms (written now)
Runs `rc_<storm>_<id>`, id = `x{1|2}_cn{80..100}_i{13|20|38}_{n|c}` (e.g. deployed = `x1_cn88_i20_n`). For each combination, pooled over the
two development storms: **H** = labels caught (strict label site has a matched segment at P ≥ 0.5), **F** = segments flagged (P ≥ 0.5).
1. Eligible: F ≤ 1.5 × F of the deployed combination in this round.
2. Winner: the eligible combination with the largest H.
3. Ties: fewest settings changed from deployed; then smallest |CN factor − 0.88|; then smallest F.
4. **If the winner is the deployed combination,** the round ends: "deployed settings remain best on the development storms"; no held-out run.
5. Also reported (not used for the choice): H and F per storm, the full 72-row table, gauge rise where available.

## 5. Held-out test of the winner (run once; bars fixed now)
The winner (W) and the deployed settings (D) are run on each tier with the same code. All three tiers must pass "not worse", and at least
one must show the stated gain.

| Tier | Runs | Not worse (all required) | Gain (at least one required) |
|---|---|---|---|
| H1 District 3 whole-District runs, 7 held-out storms, 29 sites | `rc_<storm>_W` vs `rc_<storm>_D` (as `proto/imp_eval.py`) | sites caught W ≥ D; pooled flags W / D ≤ 1.5 | sites caught W ≥ D + 3 |
| H2 23 held-out District 3 catalogue storms, 20 × 20 km boxes, 98 sites | Turing `run_plan_gpu` plan, W and D, scored with `score_v2.py` paired (v2 §5a) | site recall at 3 % flagged: paired Δ ≥ −0.02 | Δ ≥ +0.04 with the paired 95 % CI lower bound > 0 |
| H3 81 District 4–6 transfer storms, 498 sites | `transfer_test.yml` (OSM roads), W and D | site recall at 3 % flagged: paired Δ ≥ −0.02 | Δ ≥ +0.04 with the paired 95 % CI lower bound > 0 |

- **Adopt:** all "not worse" hold **and** at least one "gain" holds. **Not adopt:** otherwise. Either way, reported in full.
- **H3 scope:** the crossing set v2 and the 1 m impervious grid exist only for District 3, so in H3 those two settings stay as deployed
  and only the CN factor and soak-in rate of W are applied. Stated in the result.
- **Order:** H1 first, then H2, then H3; a tier that fails "not worse" ends the round (later tiers are not run), to save compute.
- **Caveat (stated now):** the 29 H1 sites were inspected in the 30 Nov miss diagnosis (`docs/proto/district/MISSES.md`), so H1 is not
  fully blind; H2 is also reported without any H2 site within 150 m of those 29; H3 sites were not inspected.

## 6. Run plan and failures
- Development: 72 × 2 = 144 solve + 144 post requests on the Turing queue, submitted in waves of at most 40 requests (queue limit 100).
- If any single run fails 3 times, stop and tell Mo. A failure is not retried with changed settings.
- Code: `proto/recal_eval.py` (jobs, development table and choice, held-out scoring), written after this file is committed.
- Outputs: `docs/proto/recal/dev_table.json/.csv`, `CHOICE.md` (committed before any held-out run), `RESULT_RECAL1.md`;
  Project doc `claude/model_colab/2026-12-02_Recalibration_Results.md`.

## Amendment 1 (3 Dec 2026, 02:10 ET; after H1 was scored, before any H2 run)
H2 setup, written before any H2 run or score:
- **Run setup:** the parity catalogue setup of the earlier held-out-23 tests (`proto/turing/plans/c2_roads_v1.json` common: 20 m, AMC II,
  T2 terrain, `LF_QOUT`, `LF_VOUT`), the same for both arms. D = CN factor 0.88, soak-in 2 mm/h, NLCD. W = CN factor 0.96,
  soak-in 3.8 mm/h, 1 m C-CAP impervious. Crossings v1 in both. Boxes and hours from `docs/proto/parity/catalog/<storm>_<area>_20m/config.json`.
- **Impervious grid extent:** four of the 23 boxes (aug2023 MetroWest, jun2020 Northbridge, sep2018m Milford, sep2022 Webster) reach past
  the District 3 grid `data/imp/ccap2016_d3_20m.npz`, so W cannot run there. W uses `data/imp/ccap2016_h2_20m.npz`, built by the same code
  and source (`proto/ccap_imp.py --box 128000,852000,216000,948000`; same 20 m cell alignment, so cells inside the District 3 box are
  the same values). No other change to W.
- **Scoring:** `score_v2.compare` (v2 §5a, share 3 %, one-sided 5 % bootstrap lower bound, 2000 draws) on the storms run in both arms.
  "Not worse" = Δ ≥ −0.02; "gain" = Δ ≥ +0.04 with the lower bound > 0, as in §5. The other v2 checks (FSS, lift, per-storm loss) are reported, not used.
- **Also reported:** the same comparison without sites within 150 m of the 29 H1 sites (§5 caveat).

### Amendment 1, execution note (3 Dec 2026, 03:40 ET; no H2 run had started)
The H2 request as first queued used the retired `run_plan_gpu` kind and was rejected by the queue (nothing ran). H2 now runs the same plan
(`proto/turing/plans/recal1_h2.json`, same settings and storms) as `run_plan_display` STAGE=solve on the GPU, then STAGE=post on CPU, then
the same scoring chain on CPU (`proto/turing/score_plan.slurm`, the scoring steps of `run_plan_gpu`, new queue kind `score_plan`), then
`collect_scores`. Nothing in §5 or amendment 1 changes.

## Amendment 2 (3 Dec 2026, 06:57 ET; after H2 was scored "not worse", before any H3 run)
H2 result (`docs/proto/recal/h2_result.json`): not worse, no gain, so H3 runs (§5 order). H3 setup, written before any H3 run or score:
- **Run setup:** `transfer_test.yml` as in the 25 Oct transfer test (OSM roads, clean parity baseline, 20 m, CPU on free GitHub runners),
  the 81 District 4–6 storms of `docs/proto/obs/catalog_d456.json` (no District 3 control storms). Two runs from the same commit:
  `rc1h3_d` = CN factor 0.88, soak-in 2 mm/h (deployed); `rc1h3_w` = CN factor 0.96, soak-in 3.8 mm/h. Impervious source and crossings
  stay as deployed in both (§5 "H3 scope"). The workflow gains two inputs, `cn_scale` and `infil_mmh`, whose defaults (0.88, 2) leave
  every earlier run unchanged; nothing else in the workflow changes. The 25 Oct run `r1` is not reused as D (code has moved since).
- **Scoring:** both runs scored by `transfer_d456.py score` (`score_v2.d456`, unchanged). Paired comparison on the primary storms with
  sites present in both arms: site recall at 3 % flagged, same paired two-stage bootstrap as `score_v2.compare` (2000 draws, seed 0,
  one-sided 5 % lower bound), written as `recal_eval.py h3` because `compare` refuses District 4–6 storms by design.
  "Not worse" = Δ ≥ −0.02; "gain" = Δ ≥ +0.04 with the lower bound > 0, as in §5. Rule-level recall, lift and FSS are reported, not used.
- **Missing runs:** a storm that fails in either arm is re-dispatched alone (same commit and settings); a storm failing 3 times is left out
  of both arms and listed. If more than 8 of 81 storms are left out, H3 is reported as incomplete and Mo is told.

### Amendment 2, execution note (3 Dec 2026, 14:50 ET; scoring mechanics only, no rule changes)
Seven storms failed on their first attempt because the public OSM road servers (Overpass) were down (W: apr2018f, oct2018e, jul2020e,
sep2026e; D: sep2019g, jul2021g, aug2023g); all were re-dispatched alone with the same settings and all completed (jul2020e W on its
third attempt). The re-dispatch collect could not rescore the run folder, because the first collect deletes each storm's road graph after
scoring (`score_v2.load_run` then fails on the older folders), so the retried storms were missing from `score_d456.json`. A first
`recal_eval.py h3` call made before this was found therefore scored 74 storms with the 7 retried storms missing (not committed; recorded
here): Δ +0.018, lower bound −0.002, not worse, no gain. Fix: the retried storms are scored in their own folders `rc1h3_d_retry` and
`rc1h3_w_retry` from the retry runs' artifacts (`transfer_rescore.yml`, same `transfer_d456.py score`), and `recal_eval.py h3` fills a
storm from the retry folder only when the main run has no score for it. Bars, bootstrap and storm set unchanged; the committed H3 result
is the run with all storms present.
