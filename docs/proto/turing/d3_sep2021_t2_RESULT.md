# District 3 run of the September 2021 storm (Ida remnants) on the T2 terrain: result (18 Nov 2026)

Plan fixed before the run: `d3_sep2021_t2_PLAN.md`. Turing queue `d3t2_sep2021_solve` (Slurm 2535698, 30 min on GPU) and
`d3t2_sep2021_post` (2535699, CPU). Output `docs/proto/turing/d3_sep2021_t2/` (`cascade.json`, `summary.json`, `REPORT.md`). Settings
identical to `d3_sep2023_t2`. Reporting only; no setting changed.

| Plan item | Sept 2021 (held-out) | Sept 2023 (calibration storm, for comparison) |
|---|---|---|
| 1. Segments closed at some time (half-hourly series / own peak) | 372 / 371 | 127 / 134 |
| 1. Closed at the peak, and when | 252 at 14.5 h | 70 at 8.0 h |
| 2. Delay at the peak (vehicle-hours per hour) | 35,708 | 7,379 |
| 2. Delay over 48 h (vehicle-hours; detours / slowed) | 383,477 (128,648 / 254,830) | 119,739 (63,160 / 56,579) |
| 3. Residents losing timely access at the peak (any service) | 355,938 | 76,450 |
| 3. … hospital / fire station / police | 69,971 / 233,689 / 221,041 | 26,518 / 45,686 / 38,617 |
| 3. Residents cut off from every service at the peak | 27,216 | 7,886 |
| 3. Of those losing access, on roads that stay dry | 347,181 (97.5 %) | 75,700 (99.0 %) |
| 3. Share of lost-access person-hours on dry roads | 97.4 % | 97.7 % |
| 4. Segments closed before the rain starts | 0 (first closure at 2.0 h) | 1 (at 0.5 h) |
| 5. Storm labels (Worcester catalogue list, 8 matched): hit by the rule / in the top 3 % | 5 / 5 (rule flags 0.82 % of segments) | — |

**Reading (rule fixed in the plan):** the dry-road share is 97.5 % (≥ 80 %), so the claim that consequences fall mostly on people whose own
road stays dry **holds on a second, held-out storm**. Both storms are reported.

**Caveats.** The Sept 2021 storm is less intense than Sept 2023 (heaviest hour in the run report 24.5 mm vs 102 mm) but closes 3× as many
segments and cuts off 4.7× as many residents, so its rain fell over much more of the District's road network. As for Sept 2023: no storm drains (long
closures are an upper bound), single shortest-path detours, flat daily traffic, night-time population, nothing to validate the
consequences against. The model under-predicts this storm at the gauges (e.g. Quinapoxet River rise 0.72 m vs 1.55 m observed; Gates Brook
0 vs 0.77 m), consistent with the known light-storm bias. Labels for this storm cover only the Worcester catalogue box (8 matched), so
item 5 is indicative only.

**Update 24 Nov 2026 (police standard 10 → 4 min, Chung et al. 2024; Mo approved):** `cascade.json` recomputed with `proto/cascade.py outdir`
on the current District graph (45,099 segments; 44,338 in the 18 Nov run). Peak: 351,939 residents lose timely access (police 109,990,
was 221,041; hospital 70,788; fire 234,286); 27,904 cut off from every service; 342,301 (97.3 %) on roads that stay dry (rule ≥ 80 %: still
holds); 97 % of lost-access person-hours on dry roads. Closures and delay unchanged.

**Update 3 Dec 2026 (access step: closed segments split at their flooded stretch; Mo's yes, TAB_BOARD Round 3 R1):** `cascade.json`
recomputed with `proto/cascade.py` (peak-depth grid `hmax_cm.npz`). Peak: 333,451 residents lose timely access (hospital
57,311, fire 215,187, police 108,034); 12,209 cut off from every service;
330,269 (99.0 %) are not on a flooded stretch; 98.7 % of lost-access person-hours off the
flooded stretches. Closures and delay unchanged.

**Update 12 Dec 2026 (segment split v2 live, Mo's yes; computed on Turing):** `cascade.json` replaced by the Turing v2 run
(`docs/proto/turing/cascadev2_v2/d3_sep2021_t2/`; pre-registered checks c1–c4 all pass, `docs/proto/turing/segsplit2_v2/d3_sep2021_t2.json`).
Peak: 329,458 residents lose timely access (hospital 54,590, fire 211,813, police 107,862); 10,068 cut off from every service; 327,667
(99.5 %) are not on a flooded stretch; 99.6 % of lost-access person-hours off the flooded stretches. Closed road length at the peak
3.4 km of flooded stretches (whole segments 176.6 km). The 3 Dec figures were computed off Turing, whose projection places road points
~21 cm differently (`docs/proto/network/SPLIT_ACCESS_DIFF.md`), so the change mixes the machine and v2. Closures and delay unchanged.

