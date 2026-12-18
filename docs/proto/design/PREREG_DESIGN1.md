# DESIGN1: which District 3 roads flood in a 10-year and a 100-year storm? (written 18 Dec 2026, before any run)

**Why.** Mo asked (18 Dec 2026) to do what the Texas State group did with a design storm: put a NOAA Atlas 14 storm over the roads and
rank them by risk, which is what Prof. Tao asked for (prioritisation). Mass Flood Watch's storm runs answer "what flooded in this storm";
DESIGN1 answers "where would a storm of a given rarity flood roads". It ranks roads and decides nothing; the 3 % headline is unchanged.

**Rain.** NOAA Atlas 14 Volume 10 partial-duration depths already in the repo (`data/atlas14/na14_d3_pds.npz`, 1 to 24 h), cell by cell.
24-hour storm, hyetograph by the alternating block method (Chow, Maidment and Mays 1988): cumulative depths at every hour interpolated
log-log between the Atlas 14 durations, largest hourly increment at hour 12, the rest alternating right and left. Point depths with no areal
reduction (so totals are upper-end for a district-wide storm; said beside every result). Then 12 dry hours to drain (run 36 h).
Return periods: 10 and 100 years. Code: `sim/colab/lf_design.py` (selftest), hooked into `w9_lisflood.py` as STORM `design<T>yr24h`.

**Model.** The deployed settings (open-storm common block: CN ×0.88, AMC II, soak-in 2 mm/h, live switches), LF_PHASE off (no
temperatures for a design storm). 20 m, CPU, one pinned commit. District 3 box cut into 20 km tiles overlapping by 4 km or more
(`proto/design_plan.py`; 26 tiles touch District 3 towns), each segment taken from the tile where it sits farthest from the edge.

**Outputs.** `docs/proto/design/roads_10yr.csv`, `roads_100yr.csv` (every District 3 segment that is wet or at risk, ranked by closure
probability then peak depth), `DESIGN1.md` (counts at the red line p_close ≥ 0.5, deeper than 30 cm, by town; top 25). One smoke tile
first. Known limits, stated with the results: the model under-predicts river rise (DEPTH1: 0.38 m modelled vs 0.70 m observed on average),
so depths here are likely low on rivers; AMC II is an average wetness, not a wet spring.
