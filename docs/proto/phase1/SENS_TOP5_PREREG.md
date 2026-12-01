# Which input parameters matter most: one-at-a-time sweep, pre-registration (1 Dec 2026)

Request: Dec 1 advisor meeting (Prof. Tao: "the 5 most important input parameters"; lower and upper ballpark per parameter, sweep, drop
those that barely move the output). Brief: Project doc `claude/model_colab/2026-12-01_Prompt_Sensitivity_Top5.md` (Mo's go, 1 Dec 15:53 ET).
Committed before any new run. **Development storm (Leominster, 11 Sep 2023, the calibration storm): reporting only; nothing becomes a
default, nothing is tuned, nothing live changes.**

## Base and runs
Base = run `B` of `PARAMETRIC_CLEAN_PREREG.md` (deployed physics and closure rule, workflow `parity_test.yml`, storm `sep2023`, box
162000,908000,182000,928000, 36 h, 20 m). Each new run = the base env plus one change, written to `docs/proto/phase1/parametric_clean/<id>`.
Runs already done are reused, not rerun.

| parameter | deployed | low run | high run | range source |
|---|---|---|---|---|
| Rain amount (radar error) | MRMS as observed | `RAIN_LO`: `LF_RAIN_SCALE=0.8` | `RAIN_HI`: `LF_RAIN_SCALE=1.2` | Cocks et al. 2017 (J. Hydrometeor. 18:761–775): MRMS bias ratios 0.81–0.97 against gauges for heavy 24-h totals east of the Rockies; ±20 % rounds that range |
| Channel Manning's n | 0.035 (`LF_N_CHAN`) | `NCH_LO`: 0.025 | `NCH_HI`: 0.040 | Savage et al. 2016 (WRR 52:9146), LISFLOOD-FP sensitivity range 0.025–0.04 |
| Overland (floodplain) Manning's n | 0.08 (`LF_N_FP`; 0.10 dense urban unchanged) | `NFP_LO`: 0.04 | `NFP_HI`: 0.12 | Chow 1959 (Open-Channel Hydraulics, Table 5-6, floodplains: light brush and trees up to 0.08, heavy stand of timber 0.08–0.12); Savage et al. 2016 sampled 0.025–0.05 on an agricultural floodplain, below the deployed value |
| Soak-in rate after the curve-number loss | 2 mm/h (`LF_INFIL_MMH`) | `INF_LO`: 1.3 | `INF_HI`: 3.8 | NRCS NEH 630 Ch 7 hydrologic soil group C minimum infiltration 0.05–0.15 in/h (1.3–3.8 mm/h) |
| Grid cell size | 20 m (`RES`) | — | `RES40`: 40 m | Savage et al. 2016 tested 10–50 m; 10 m is not run here (about 8× the run time, beyond the free runner limit); reported as not measured |
| Antecedent soil (curve number) | ARC II × 0.88 | `ARC1` (reused) | `ARC3` (reused) | NRCS NEH 630 Ch 10 Table 10-1 |
| Frozen ground | off | — | `FZ` (reused) | Knisel 1985; SWAT theory |
| Culvert blockage | 0 % | — | `C100` (reused; `C50` reported beside it) | ARR 2016 Book 6 Ch 6 |

The 1 m impervious map was tested on the District runs (`docs/proto/imp/RESULT.md`); it is listed with that result, not rerun here.
The 30 cm closure depth is a rule, not an input; its effect is stated separately from the existing readout (ranked results depend only on
depth order).

## Outputs (per run, from `proto/sens_top5_eval.py`, which reuses the `parametric_clean_eval.py` readout unchanged)
closed road length at any time (km), closed segments at any time, residents losing timely access at the peak (30 / 8 / 4 min), storm
reports (of 89) and DPW points (of 54) on closed segments (internal check only).

## Ranking (fixed now)
For each parameter: swing = largest absolute % change from `B` in closed road length over its low and high runs (one-sided parameters
use their one run). Rank by swing; ties broken by the swing in residents losing access. **Top 5 = the five largest swings.** A parameter
whose swing is under 10 % in both closed length and residents is "little effect within its published range". The tornado chart shows
closed road length (low and high bars per parameter), sorted by swing.

A technical failure is rerun unchanged; 3 failures of the same run stop the study and Mo is told.
