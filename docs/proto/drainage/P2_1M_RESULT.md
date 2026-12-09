# P2 drainage at 1 m, Marlborough M1 box, 18 Aug 2023: readout (development only)

Rules: `SWMM_PLAN.md` §8 (Amendment 2) and §9 (Amendment 3, 1 m, buildings). Runs on the Turing CPU build, 300 s coupling chunks,
SWMM dynamic wave. Rain check (`docs/proto/turing/finegrid/M1_raincheck_p2.json`): all runs 54.4 mm box-mean except `p2c0`, which
misses one 1.6 mm hour (hour 9; the shared-scratch fault of 9 Dec; its effective rain matches the others to 0.001 mm, so the solver
input is the same). The first clog-1.0 run used wrong rain and was rerun (`p2c10b`). `devcheck.py` wrote no report for these runs;
the numbers below are from `marl_sites.json` and `drainnet.json` (`M1_p2_*`).

| Run | M1 | M2 | M3 | M5 | M6 | M7 | closed segs | captured m³ | surcharge m³ | outfall m³ | mass bal. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ref (one call) | 0.67 | 0.40 | 0.46 | 0.14 | 0.00 | 0.12 | 2 | – | – | – | – |
| restarts only | 0.67 | 0.39 | 0.46 | 0.06 | 0.00 | 0.12 | 1 | 0 | 0 | 0 | – |
| clog 0 | 0.69 | 0.72 | 0.66 | 0.29 | 0.01 | 1.56 | 4 | 601,021 | 332,519 | 267,283 | 0.031 % |
| clog 0.5 | 6.50 | 17.71 | 3.93 | 0.31 | 1.28 | 0.20 | 5 | 281,159 | 127,643 | 152,366 | 0.028 % |
| clog 1.0 | 0.67 | 0.39 | 0.46 | 0.06 | 0.00 | 0.12 | 1 | 0 | 0 | 0 | – |
| clog 0.5 + 2 culverts blocked | 0.67 | 0.96 | 7.53 | 0.30 | 2.85 | 0.20 | 1 | 526,465 | 246,810 | 278,649 | 0.024 % |

Site values: highest water depth within 40 m (m). M4 and M8 lie outside the box.

## §8 rule at clog 0.5
- M5, M6, M7 each ≥ 0.10 m: 0.31, 1.28, 0.20 → met.
- One of the first 10 overflowing nodes within 300 m of M5/M6/M7: CB084-5148 (240 m), CB084-5098 (234 m), CB084-5147 (232 m), all at 7.08 h → met.
- Mass balance < 1 %: 0.028 % → met.

## Why the test is NOT spent (physical check)
The rule is met only through behaviour that cannot be real:
1. **Water recirculates through the pipes.** All water entering the 6.2 km² box is about 33,000 m³ of effective rain plus the five
   small river inflows (peaks 0.10–0.58 m³/s). The coupler captured 281,000–601,000 m³ (8–18 times that), because surcharge and
   outfall water returned to the surface is captured again by the inlets, chunk after chunk.
2. **Impossible depths.** Clog 0.5 puts a pool 15 m above the Royce Rd crest (M2, 17.7 m deep) and 6.5 m at Phelps Rd; with two
   culverts blocked, Farm Rd reaches 7.5 m. No observation or earlier run is near this.
3. **No order between clogging levels.** Clog 0 (most capture) raises M7 to 1.56 m; clog 0.5 raises M1–M3 by metres; clog 1.0 is
   identical to the restarts-only run. Pipes made the sites wetter, not drier, in a way that tracks where returned water lands.
4. Restarts alone lower M5 from 0.14 to 0.06 m (chunking effect, reported).

So `PREREG_TEST.md` stays unspent. A fix (no re-capture of water the network just returned, capture limited to the water a cell
holds from rain and runoff, and dead-end handling) needs its own amendment written before any further drainage run.
