# Green-Ampt soak-in on unpaved ground (GA1): pre-registration (13 Dec 2026, ~11:40 UTC, before any GA1 run)

Frozen before any run in `ga_v1` exists. Changes go in dated amendments written before the numbers they could affect. The model code
(`sim/colab/lf_greenampt.py` and the delimited `LF_LOSS=ga` block in `w9_lisflood.py`), the plan (`proto/runoff/ga_plan.py`) and the
scoring code (`proto/runoff/ga_eval.py`, with its selftest) are frozen with this file.

## 1. Question

This is the second of the three known gaps in District 3 (culverts, then soak-in, then storm drains). The deployed loss is the NRCS curve
number, which is cumulative over the storm, plus a flat 2 mm/h. The curve number does not see how hard it rains: a 60 mm burst in one hour
and 60 mm over six hours lose the same water. Green-Ampt soak-in falls as the ground fills, so intense bursts make runoff on tight soils and
sandy ground keeps taking water. Does a rate-based soak-in from the actual mapped soils catch more flooded roads on storms the model was not
tuned on, without more false alarms?

Earlier work on the loss, for context (not re-run here): T4 (`AMC.md`, 23 Oct) tested NEH-4 wetness classes, flat soak-in 1 and 0 mm/h and an
NWM wetness-scaled curve number on 9 storms; none passed (best +3 sites, lower bound 0). DCIA was rejected. None of them changed the
**shape** of the loss in time, which is what this test changes.

## 2. The change (fixed now, nothing fitted on labels or gauges)

`LF_LOSS=ga`, with `LF_INFIL_MMH=0` (Green-Ampt replaces the flat rate) and everything else as deployed. Per 20 m cell and hour:

- **Paved share** (NLCD impervious, as deployed) sheds rain after a 2 mm surface store (`LF_GA_IA=2`, the depression storage used by the
  DCIA option).
- **Unpaved share** loses water by Green-Ampt, `f = K (1 + ψ Δθ / F)`, F = cumulative soak-in, 6 steps per hour, rain steady inside the hour,
  each step solved exactly once the surface ponds (Mein & Larson 1973). No recovery between bursts (storms here are 24–48 h).
- **K** = SSURGO `ksat_r` of the shallowest mineral horizon of the dominant component × **0.5** (effective conductivity about half of
  saturated: entrapped air; Bouwer 1966, Rawls et al. 1993). Map units with no Ksat take the NEH-630 minimum rate for their hydrologic group
  (A 10, B 5.7, C 2.5, D 0.6 mm/h; unknown → C).
- **ψ** and effective porosity: Rawls, Brakensiek & Miller (1983) by USDA texture class; no texture → loam.
- **Δθ** = effective porosity × (1 − 0.5): ground half full at the start, the middle of the range, chosen without looking at any result.
  Where the water table is shallower than 25 cm (`soils30` wtd), the start is 0.9 full.
- **Open water** passes all rain, as deployed.

The soils are the data-only SSURGO pull already in the repository (`sim/soils_ga.py`, HF `data/soils_ga/`, fetched 6 Dec 2026).

## 3. Runs

- The 25 non-locked storms (development sep2023 and aug2021, plus the held-out 23), boxes and hours exactly as `proto/turing/plans/inflow_v1.json`.
  Deployed arm = the river-inflow test's base runs (`docs/proto/inflow/inflow_v1/inf1_<cat>_base`, pin c062fd6), the same arm LOSO1 uses.
- GA arm: `proto/turing/plans/ga_v1.json` (`python proto/runoff/ga_plan.py make`), 25 runs, CPU on Turing (`run_inlets`, partition `long`),
  pinned to the commit that adds this file.
- Locked storms (`PROTOCOL.md`) and the 38 frozen final-test storms of the event database are not run, read or used.

## 4. Decision (held-out 23; development storms reported only)

Adopted only if all of G1–G5 hold:

- **G1.** Site hits at 3 % flagged, pooled over the held-out 23: Green-Ampt **at least 1 more** than deployed (Mo, 13 Dec: small gains count).
- **G2.** **No held-out storm loses a site** at 3 %.
- **G3.** No extra false alarms: pooled rule-flagged segments (`p_close ≥ 0.5`) ≤ **1.05 ×** deployed, and pooled rule lift ≥ deployed.
- **G4.** River gauges not worse: storm-mean |rise error| over the held-out storms with gauges ≤ deployed + 0.05 m.
- **G5.** Confirmation on the open storms of the event database (`docs/proto/events_open/PREREG_OPEN1.md` rule: official-report hits gained −
  lost ≥ 0, flagged segments +≤ 10 %), run against `open_base_v1` at one pin, only after G1–G4 pass.

If all pass, `LF_LOSS=ga` goes into the District 3 shadow run and the replays with a changelog entry. If any fails, it stays opt-in and the
result is written up as it is.

## 5. Parity check (before any verdict)

The GA runs are at a newer pin than the deployed arm. The deployed settings are rerun at the GA pin on 3 storms (sep2023, jul2021, sep2018:
the first three tasks of the plan). Parity holds if each rerun has the same site hits at 3 % and rule-flagged segments within max(2, 2 %).
If parity fails, all 25 deployed runs are rerun at the GA pin and become the deployed arm, before any G is read.

## 6. Expectation (written before any run)

SSURGO Ksat in District 3 is high on the sandy tills and outwash, so Green-Ampt will likely soak in **more** water than the curve number on
most ground, which would lower gauge rises (already biased low, −0.42 m in T4). The gain, if any, should come on storms with short intense
bursts over silt loams and wet ground (flash storms such as aug2023b and jul2023c). A likely outcome is a mix of gains and losses that fails
G2 or G4; the value is in seeing where soak-in shape matters.

## 7. Limits

- One soak-in parameter set, no calibration; a later round could fit the K factor leave-one-storm-out on gauges, as T4 did for the curve number.
- Run-on from roofs and pavement onto lawns is not soaked in (the solver has no spatial soak-in).
- No recovery between bursts; starting wetness is fixed. SMAP L4 wetness (`docs/proto/obs/smap`) covers 9 storms only and is not used here.

## 8. Process

- Pin `677202dbe9e3f60682c9c38ed7bba013ac5bceb7`. Queue (`turing-queue`): `ga1_runs` (array 0-27, after the culvert runs `cv1b_runs`; the first culvert submission `cv1_runs` failed on a plan path, fixed in `run_inlets.slurm`, main cd47764), `ga1_collect`, `ga1_diag1`.
- Smoke test before queuing (Actions `parity_test.yml`, run 49103491489, `docs/proto/runoff/ga_smoke/`): sep2023 (development), 8 km box,
  12 h. The option loads and runs end to end: unpaved K mean 33.5 mm/h (median 18.0, 3 % from the HSG fallback), suction mean 104 mm,
  Δθ mean 0.138, shallow water table on 42 % of cells; 26 % of the rain kept as excess (the deployed loss keeps 24 % on the full
  sep2023 box). Not scored: development storm, sub-box.
- Verdict by `python proto/runoff/ga_eval.py` into `RESULT_GA1.md`, whatever it is.
