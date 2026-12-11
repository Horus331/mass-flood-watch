# P2 at 1 m in Marlborough (M1) under SWMM_PLAN Amendment 4: result (development only)

11 Dec 2026, 07:00 ET. Runs `fg_M1_1m_p2*_a4` (18 Aug 2023, buildings, MassDOT + city inlets, SWMM routing, `LF_DRAINNET_A4=1`).
Rain check: all finished runs 54.42 mm (`docs/proto/turing/finegrid/M1_raincheck_a4b.json`). Site readout `M1_p2_<run>_marl_sites.json`.

## Recirculation check (added by Amendment 4)

| Run | Captured (m³) | Unaccounted in routing | Balance check (< 1 %) |
|---|---|---|---|
| clog 0 (`p2c0_a4`) | 1,599 | 22.3 m³ (1.39 %) | **fails**, run stopped before writing depths |
| clog 0.5 (`p2c05_a4`) | 1,588 | 22.3 m³ (1.40 %) | **fails**, run stopped before writing depths |
| clog 1.0 (`p2c10_a4`) | 0 | 0 | passes (nothing captured) |
| clog 0.5 + Royce Rd and Farm Rd culverts blocked (`p2c05blk_a4`) | 3,778 | 23.4 m³ (0.62 %) | passes |

Captured volume was 281,000–601,000 m³ before Amendment 4 (`P2_1M_RESULT.md`) against ~33,000 m³ of rain excess; it is now 1,600–3,800 m³,
so the network no longer recirculates and "captured ≤ rain excess + inflow" holds in every run. The unaccounted routing volume (~22 m³) is about
the same in absolute terms as before; it crosses the 1 % bar only because capture is ~200 times smaller.

## Section 8 rule

Read on the clog 0.5 run. That run fails the mass-balance condition, so **the rule is not met and `PREREG_TEST.md` stays unspent**. No rule or
bar is changed after seeing this.

## Reported only (finished runs; peak water within 40 m of each site, pool level vs road crest)

| Site | Reference (no pipes) | Restarts only | Clog 1.0 | Clog 0.5 + blocked culverts |
|---|---|---|---|---|
| M1 (Phelps Rd culvert) | 0.67 m, pool 5.8 m below crest | 0.67 m, 5.2 m below | 0.67 m, 5.2 m below | 0.66 m, 5.2 m below |
| M2 (Royce Rd culvert) | 0.40 m, 0.81 m below | 0.39 m, 0.81 m below | 0.39 m, 0.81 m below | 0.66 m, 0.14 m below |
| M3 (Farm Rd culvert) | 0.46 m, 1.81 m below | 0.46 m, 1.44 m below | 0.46 m, 1.44 m below | 7.3 m, **4.8 m above** |
| M5 | 0.14 m | 0.06 m | 0.06 m | 0.06 m |
| M6 (Farm Rd at Country Ln, drain) | dry | dry | dry | 2.85 m, **0.6 m above** |
| M7 | 0.12 m | 0.12 m | 0.12 m | 0.12 m |

With the two culverts blocked, the Farm Rd culvert (M3) overtops by 4.8 m and water reaches 2.85 m at Farm Rd / Country Ln (M6); Royce Rd (M2)
rises to 0.14 m under its crest. The city reports Royce Rd and Farm Rd overtopped on 18 Aug 2023 because debris clogged the culverts, so Farm Rd
matches in direction and Royce Rd still falls just short. A pool 4.8 m above the Farm Rd crest is high for a road overtopping and is not checked
against an observation. M5 and M7 stay under 0.15 m in every finished run. Pipes have little effect on the surface water at these sites.
Development only; nothing live; no tuning on these numbers.

## Under Amendment 5 (11 Dec 2026, 18:15 ET): section 8 rule applied once — not met

Amendment 5 (`SWMM_PLAN.md` §11, written after the failed balance check above, Mo's option b) judges the coupler balance against all
water entering the box. Reruns `fg_M1_1m_p2c0_a5`, `fg_M1_1m_p2c05_a5`; rain check: all six runs 54.42 mm (`M1_raincheck_a5.json`).

| Run | Captured | Unaccounted | Water entering (rain + inflow) | Balance (Amendment 5) |
|---|---|---|---|---|
| clog 0 | 1,595 m³ | 22.3 m³ | 51,500 m³ | 0.04 %, passes |
| clog 0.5 | 1,590 m³ | 22.4 m³ | 51,482 m³ (34,462 + 17,021) | 0.04 %, passes |

Section 8 rule on the clog 0.5 run (M1 box: all of M5, M6, M7 need ≥ 0.10 m of water on the road): **M5 0.06 m, M6 0.00 m, M7 0.12 m —
1 of 3, not met.** The rule is not met, so `PREREG_TEST.md` stays unspent. The pipes do not change the water at M5–M7 compared with the
reference run without pipes (M5 0.14 → 0.06 m, M6 dry in both, M7 0.12 m in both). First nodes to overflow: 8.7–10 h into the run.
Development only; nothing live; no tuning on these numbers.
