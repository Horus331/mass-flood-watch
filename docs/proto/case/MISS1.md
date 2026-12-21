# MISS1: why the model misses reported sites (dev + open storms; held-out and locked storms excluded)

Pre-registration: PREREG_MISS1.md. 2 storm runs, 141 sites, 44 caught at 3 %, 97 missed.

**Biggest cause: street** (47 of 97 misses; share across storms 32%-68%).

| cause | misses | share (95 % over storms) | static H x V x C catches |
|---|---|---|---|
| the model had water on the road, but other roads ranked higher (just outside the 3 % budget) | 20 | 21% (14%-26%) | 4 |
| the model had water within 60 m but not on the road itself | 3 | 3% (0%-6%) | 1 |
| dry in the model; a small stream or culvert is next to the site (the 20 m grid barely raises small streams, see DEPTH1) | 18 | 19% (0%-34%) | 0 |
| dry in the model; a larger stream is next to the site, but the model kept it in its banks | 9 | 9% (2%-18%) | 4 |
| dry in the model; no stream or culvert nearby, so street drainage (pipes, catch basins) is the likely cause, and the model has no pipes | 47 | 48% (32%-68%) | 8 |

| storm | sites | caught | ranked | beside | small_stream | stream_low | street |
|---|---|---|---|---|---|---|---|
| sep2023 | 86 | 33 | 14 | 3 | 18 | 1 | 17 |
| aug2021 | 55 | 11 | 6 | 0 | 0 | 8 | 30 |
