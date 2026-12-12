# Split-at-flooded-stretch access: what would change (branch `split-access`, not merged, 2 Dec 2026)

> **Correction, 12 Dec 2026 (Mo: fix it).** The numbers below were computed off Turing. The same code on the same inputs gives about 1 %
> fewer people on Turing, where the model runs: the two machines' projection libraries put road points ~21 cm apart (same PROJ 9.8.1,
> pyproj 3.7.2 on Turing vs 3.8.0 elsewhere; a different lon/lat → Mass State Plane operation), which moves some Census blocks to another
> nearest road (`proto/envcheck.py`; `docs/proto/turing/envcheck_gap/turing.json` vs `docs/proto/network/envcheck/local.json`; road depths
> identical, `docs/proto/turing/segdiff_trace/`). Sept 2023 on Turing: whole segment 83,497; split v1 **80,024** (hospital 23,576, fire
> 42,345, police 27,677), cut off **4,159**. Segment split v2 is live since 12 Dec: **77,335** lose timely access (hospital 22,108, fire
> 39,874, police 26,846), **2,645** cut off; `docs/proto/turing/d3_sep2023_t2/cascade.json` now holds that v2 run (Turing). Sept 2021 on Turing
> with v2: **329,458** lose timely access (hospital 54,590, fire 211,813, police 107,862), **10,068** cut off;
> `docs/proto/turing/d3_sep2021_t2/cascade.json` now holds that run. Access figures are computed on Turing from now on.

TAB_BOARD round 2, N2 (Mo-delegated). Mo (2 Dec 11:56): agrees in principle to switch once he has seen this list. **Nothing is merged and
nothing live or published changes until Mo says yes.**

## Method
`proto/cascade_split.py`: the published cascade (`proto/cascade.py`) recomputed over the whole storm, every 30-min frame, with each closed
segment replaced by its two dry end pieces and the removed flooded stretch (definition frozen in `SEGSPLIT_PREREG.md` + amendment 1:
stretch = first to last road point with peak depth ≥ 30 cm; side streets attach to the piece on their side). Same residents, facilities,
limits (hospital 30 / fire 8 / police 4 min) and isolation rule. **Check:** the whole-segment variant computed by the same script equals the
published peak numbers exactly on both storms. Delay (vehicle-hours) does not change: through traffic still cannot cross the flooded
stretch, and the delay step routes through traffic only.

## New numbers (residents, District 3)

| | Sept 2023 published → split | Sept 2021 published → split |
|---|---|---|
| Losing timely access at the peak, any service | 84,354 → **80,901** (−4.1 %) | 351,939 → **333,451** (−5.3 %) |
| … hospital / fire / police | 26,824 / 46,222 / 28,242 → **23,917 / 42,661 / 27,777** | 70,788 / 234,286 / 109,990 → **57,311 / 215,187 / 108,034** |
| Cut off from every service at the peak | 8,290 → **4,159** (−50 %) | 27,904 → **12,209** (−56 %) |
| Person-hours of lost access, any service (48 h) | 1,108,868 → **1,068,975** (−3.6 %) | 3,485,457 → **3,276,702** (−6.0 %) |
| Peak hour | unchanged (9.0 h; isolation 6.5 h) | unchanged |
| Residents living on a flooded stretch itself (peak) | 940 | 3,343 |

Reading: the headline "most people who lose access live on dry roads" holds; the count of people **cut off from everything** halves,
because most of them lived on the dry ends of closed segments.

## Every place a number would change
1. **Paper 1 (private repo)** `papers/paper1/MANUSCRIPT.md` l. 253 (84,354), l. 262 ("352,000 … 28,000"), **Table 7** l. 553–555 (all
   access and isolation rows, both storms); same lines in `MANUSCRIPT_NHESS.md`; §3.7 method text (closure removes the whole segment).
2. **Repo result files:** `docs/proto/turing/d3_sep2021_t2_RESULT.md` l. 32–33; `docs/proto/turing/d3_sep2023_t2/cascade.json` and
   `d3_sep2021_t2/cascade.json` (rerun `proto/cascade.py` with the split); `docs/proto/network/RDI_RESULT.md` l. 21/24 ("no route" equals the
   published isolated count) and the RDI values (recompute with the split network).
3. **Live map** (`docs/site/viewer-next.js` l. 1561, consequences panel "… lose at least one"): reads `cascade.json` of each replay pack and the
   District pack on the data site; every pack's `cascade.json` would be regenerated (Turing, CPU only).
4. **How it works, step 6** (Leominster, 11 Sep 2023, 6:50 PM): road-km within reach per service (e.g. fire reach lost on 131 of 249 km) uses
   whole-segment closure (`proto/howit_sketch_data.py` l. 54–62); not recomputed here (needs the replay's peak grid); the step 5 wording
   "the whole segment … is closed and taken out of the road network" would change.
5. **Model tree** (`proto/model_tree.py` node `access`, and the closure node): method text only (no numbers).
6. **Research page / About:** no access number on them (rule: no results on the site); only method wording if any mentions whole-segment removal.
7. **Results files in the Project:** `2026-11-24_Parametric_Clean_Results.md` (residents losing access per scenario, cut off from all services),
   `2026-12-01_Sensitivity_Top5.md` (access column), `2026-12-02_Resilience_Index_Draft.md`; slides built from them.
8. **Dec 15 figure** `road_grid.png` text ("the whole segment … is closed and taken out of the road network").

## What switching would not change
Which roads close, when, the closure rule (30 cm, second-deepest dot), the forecast, delay and vehicle-hours, skill scores.

## Caveat
The flooded stretch uses the storm's peak-depth grid and total depth (as frozen), so stretches are if anything too long and the gain a lower bound.
