# DRAIN_EST1 result (25 Dec 2026): does not pass its own bar

Rules: `DRAIN_EST1_PREREG.md` (committed before the fit, 901ad6408). Script: `proto/drains/drain_est1.py`. Numbers: `DRAIN_EST1.json`.

- Chosen model: shallow boosted trees (mean leave-one-town-out AUC 0.821; logistic 0.760).
- Bar 1, mean AUC at least 0.75: met (0.821). No town below 0.65: **not met**, Sturbridge 0.609.
- Bar 2, predicted piped share within 15 points in at least 10 of 13 towns: met (12 of 13; Framingham 81 % against 95 %).
- Side check, Worcester catch basins (never in any fit): AUC 0.896.
- Verdict by the rule written first: **does not pass, does not go into LEARN1.**

What the numbers also show: under this target ("any point of the segment within 30 m of a pipe") 59-95 % of road in the 13
towns counts as piped, because segments are long (median 192 m, one in ten over 1 km). So the target mostly separates rural
roads from town roads, which the impervious inputs already know. The estimate predicts 82 % piped in towns that hold data and
72 % in towns without, a gap that follows how built-up the towns are, not the data flag (no town or data input is used).

Update: DRAIN_EST2 was run and also fails (mean AUC 0.749, Sturbridge 0.590, 9 of 13 towns); see `DRAIN_EST2.md`.

A second, stricter attempt was written as `DRAIN_EST2_PREREG.md` before it is run. It is the last one under this name: if it
also fails its bar, the drainage layer stays out until more town maps arrive.
