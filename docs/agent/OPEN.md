# Open work (Mass Flood Watch agent notes)

Updated 12 Dec 2026 15:00 UTC. Newest first. Remove an item once it is done.

## Segment split v2 live (Mo's yes, 12 Dec): finish the rollout
- Live now: Sept 2023 District replay (`docs/site/data/d3_sep2023/stretches.json`, Turing) and every new forecast cycle (forecast.yml,
  forecast_d3.slurm write `stretches.json`).
- Queued on Turing (turing-queue 7138dfd): `stretches_<storm>` jobs, results at `docs/proto/turing/stretches_v2/<SITE>/stretches.json`
  (+ `log.txt`). For each SITE that lands: check the log (closed segment-snapshots > 0; few drawn whole), copy the file to
  `docs/site/data/<SITE>/stretches.json`, commit to main. A pack without the file keeps the old 30 cm pieces, so nothing breaks meanwhile.
- Queued: `segsplit2_v2_sep2021` then `cascadev2_sep2021` -> `docs/proto/turing/cascadev2_v2/d3_sep2021_t2/cascade.json`. Then copy it to
  `docs/proto/turing/d3_sep2021_t2/cascade.json`, update the Sept 2021 column of `docs/proto/network/SPLIT_ACCESS_DIFF.md` (correction note)
  and `docs/proto/turing/d3_sep2021_t2_RESULT.md` (add an update paragraph), and a CHANGELOG line.
- Still to word: `docs/proto/network/RDI_RESULT.md` isolated counts; How it works step 5 ("the whole segment ... is closed and taken
  out of the road network"); model tree access node text. Never Paper 1 (private repo, out of scope).
- Access figures are computed on Turing only (the projection differs ~21 cm elsewhere; `docs/proto/turing/envcheck_gap/`).
