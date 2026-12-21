# Case study: the 11 Sep 2023 storm (Leominster)

Made by proto/case/case_sep2023.py from the deployed run inf1_sep2023_leominster_20m_base (no new runs). Figure: SEP2023_LEOMINSTER.png.

**33 of 86 reported sites caught at the 3 % road budget** (top 136 of 4542 road segments; published + written records). Leominster alone: 32 of 76.

This is a development storm: the 0.30 m closure rule was tuned on it, so the result shows how the model behaves, not how well it would forecast a new storm.

Rain in the run: up to 198 mm, 101 mm on average over the box. The run started dry at 2023-09-11T16:00Z (before the start-up-water change of 20 Dec, which so far applies only to forecasts).

## Why the misses were missed

| reason | all sites | Leominster |
|---|---|---|
| caught in the top 3 % | 33 | 32 |
| the model had water on the road, but other roads ranked higher (just outside the 3 % budget) | 14 | 13 |
| the model had water within 60 m but not on the road itself | 3 | 3 |
| dry in the model; a small stream or culvert is next to the site (the 20 m grid barely raises small streams, see DEPTH1) | 18 | 16 |
| dry in the model; a larger stream is next to the site, but the model kept it in its banks | 1 | 0 |
| dry in the model; no stream or culvert nearby, so street drainage (pipes, catch basins) is the likely cause, and the model has no pipes | 17 | 12 |

Rules (fixed before reading the result): on-road water >= 0.10 m = "ranked"; water >= 0.30 m within 60 m = "beside"; otherwise a stream line within 150 m draining < 10 km2, a NAACC culvert within 100 m, or a washout/culvert-failure report = "small stream"; a larger stream within 150 m = "stream stayed in banks"; anything else = "street drainage". These are likely reasons from location, not proof.

The 'ranked' sites sit at ranks 153-247 of 4542 (the cut is 136), so a 5.5 % budget would catch them; their water on the road was 0.12-0.18 m.

The stream lines (docs/drain/streams.json) hold only channels draining about 5 km2 or more, so some "street drainage" sites may sit on a small unmapped brook (L072 is a bridge, for example). The street group is an upper bound for pipes.

Not checked here: rain at each site (MRMS hour by hour), and whether a wet start would have changed the run. Both are on the queue.

## Missed sites

| site | town | road | type | rank | water on road m | water within 60 m | stream m (km2) | culvert m | reason |
|---|---|---|---|---|---|---|---|---|---|
| L014 | Leominster | Spruce Street | flooded | 404 | 0.07 | 1.29 | 144 (34.5) | 51.0 | beside |
| L042 | Leominster | Marguerite Avenue | closed | 561 | 0.05 | 0.53 | 710 (14.6) | 78.0 | beside |
| D077 | Leominster | plS | other_damage | 583 | 0.05 | 0.38 | 526 (14.6) | 50.0 | beside |
| L086 | Leominster | Tisdale Street | culvert_failure | 153 | 0.18 | 0.18 | 635 (4.4) | 133.0 | ranked |
| L007 | Leominster | Sack Boulevard | flooded | 161 | 0.18 | 0.18 | 159 (34.5) | 606.0 | ranked |
| D035 | Leominster | will | washout | 162 | 0.18 | 0.18 | 1358 (283.2) | 15.0 | ranked |
| L008 | Leominster | West Street | impassable | 164 | 0.17 | 0.17 | 184 (28.3) | 355.0 | ranked |
| AUDIT-sep2023-016 | Leominster | Rte 2 WB MM 106 / Exit 101 off-ramp / Le | washout | 165 | 0.17 | 0.3 | 505 (263.5) | 506.0 | ranked |
| L003 | Leominster | Merriam Avenue | flooded | 183 | 0.16 | 0.16 | 348 (28.3) | 518.0 | ranked |
| L047 | Leominster | Chestnut Street | washout | 198 | 0.15 | 0.15 | 836 (4.4) | 501.0 | ranked |
| D141+D142+D143 | Leominster | wa | washout | 201 | 0.15 | 0.15 | 1047 (14.6) | 413.0 | ranked |
| L078 | Leominster | North Street | culvert_failure | 212 | 0.14 | 0.14 | 1291 (46.0) | 336.0 | ranked |
| D071 | Leominster | northS | washout | 212 | 0.14 | 0.14 | 1630 (46.0) | 8.0 | ranked |
| L068 | Leominster | Hamilton Street | other_damage | 221 | 0.13 | 0.13 | 153 (223.0) | 175.0 | ranked |
| D022+L017+L030+L031+L032+L033 | Leominster | Hamilton Street, Nashua Street, Route 13 | closed, impassable, sinkhole, washout | 228 | 0.13 | 0.18 | 9 (223.0) | 37.0 | ranked |
| AUDIT-sep2023-015 | Leominster | Route 13 (Main St) Mead St to Hamilton S | road damage | 228 | 0.13 | 0.13 | 155 (223.0) | 207.0 | ranked |
| AUDIT-sep2023-012 | Sterling | Redemption Rock Trail near Burpee Rd | road closure | 247 | 0.12 | 0.12 | 182 (21.7) | 268.0 | ranked |
| L084 | Leominster | Slack Brook Road | culvert_failure | 311 | 0.09 | 0.09 | 628 (6.6) | 167.0 | small_stream |
| L071 | Leominster | Judy Drive | culvert_failure | 338 | 0.09 | 0.09 | 956 (6.3) | 192.0 | small_stream |
| L050 | Leominster | Arlington Street | culvert_failure | 350 | 0.08 | 0.08 | 902 (28.3) | 230.0 | small_stream |
| L083 | Leominster | Scenic Drive | culvert_failure | 352 | 0.08 | 0.08 | 1008 (223.0) | 458.0 | small_stream |
| L051 | Leominster | Ash Street | culvert_failure | 389 | 0.07 | 0.07 | 139 (14.6) | 184.0 | small_stream |
| L085 | Leominster | Sylvan Avenue | culvert_failure | 429 | 0.07 | 0.07 | 769 (4.4) | 118.0 | small_stream |
| L049 | Leominster | Anthony Road | culvert_failure | 532 | 0.05 | 0.05 | 715 (14.6) | 394.0 | small_stream |
| L080 | Leominster | Pleasant Street | culvert_failure | 583 | 0.05 | 0.21 | 900 (14.6) | 530.0 | small_stream |
| D116+D117+D118+D119+D121+D122+D123+D124+D125+D126+D127+D128+D129+D130 | Leominster | wa | washout | 595 | 0.05 | 0.05 | 668 (5.2) | 545.0 | small_stream |
| L054 | Leominster | Birchcroft Road | culvert_failure | 598 | 0.05 | 0.05 | 647 (14.6) | 384.0 | small_stream |
| L072 | Leominster | Lawrence Street | bridge_damage | 1014 | 0.03 | 0.03 | 675 (223.0) | 560.0 | small_stream |
| D013 | Leominster | wa | washout | 1057 | 0.02 | 0.02 | 407 (5.2) | 357.0 | small_stream |
| D112+D113+D114+D115 | Leominster | wa | washout | 1057 | 0.02 | 0.02 | 437 (5.2) | 324.0 | small_stream |
| D009+L063+L064+L065 | Leominster | Granite Street, grani | culvert_failure, washout | 1215 | 0.02 | 0.02 | 9 (20.0) | 3.0 | small_stream |
| L006 | Fitchburg | River Street | flooded | 1402 | 0.02 | 0.02 | 13 (165.7) | 49.0 | small_stream |
| L067 | Leominster | Grant Street | culvert_failure | 1445 | 0.01 | 0.01 | 25 (14.6) | 5.0 | small_stream |
| L093 | Leominster | Union Street | culvert_failure | 1696 | 0.01 | 0.01 | 449 (14.6) | 391.0 | small_stream |
| L022+L024 | Princeton | East Princeton Road, Route 31 | washout | 2223 | 0.01 | 0.01 | 1378 (13.0) | 3903.0 | small_stream |
| L010 | Fitchburg | River Street | flooded | 889 | 0.03 | 0.03 | 36 (165.7) | 184.0 | stream_low |
| L035 | Leominster | Arlington Street | other_damage | 350 | 0.08 | 0.08 | 1096 (20.0) | 106.0 | street |
| L052+L055 | Leominster | Colburn Street | other_damage | 363 | 0.08 | 0.08 | 413 (4.4) | 233.0 | street |
| L092 | Leominster | Whitney Street | other_damage | 373 | 0.08 | 0.08 | 205 (34.5) | 270.0 | street |
| L026 | Princeton | Beaman Road | flooded | 399 | 0.07 | 0.07 | 1190 (12.5) | 2649.0 | street |
| L039 | Leominster | Route 12 (North Main Street) | closed | 403 | 0.07 | 0.07 | 920 (34.5) | 380.0 | street |
| L020 | Leominster | Brooks Pond Road | other_damage | 441 | 0.07 | 0.07 | 955 (14.6) | 206.0 | street |
| L082 | Leominster | Prospect Street | other_damage | 552 | 0.05 | 0.05 | 1052 (223.0) | 704.0 | street |
| D025 | Leominster | mai | other_damage | 657 | 0.04 | 0.13 | 350 (223.0) | 407.0 | street |
| AUDIT-sep2023-018 | Lunenburg | Electric Ave | flooding (closure) | 888 | 0.03 | 0.03 | 424 (10.7) | 1796.0 | street |
| L048 | Leominster | Main Street | other_damage | 1058 | 0.02 | 0.02 | 1494 (46.0) | 473.0 | street |
| L070 | Leominster | Imperial Drive | other_damage | 1165 | 0.02 | 0.02 | 155 (14.6) | 304.0 | street |
| AUDIT-sep2023-010 | Sterling | Justice Hill Rd between Hastings Rd and  | edge washout | 1254 | 0.02 | 0.02 | 233 (13.1) | 292.0 | street |
| L077 | Leominster | Nelson Street | other_damage | 1384 | 0.02 | 0.02 | 938 (223.0) | 601.0 | street |
| L025 | Sterling | Elliott Road | flooded | 1442 | 0.01 | 0.01 | 1200 (13.1) | 719.0 | street |
| L079 | Leominster | Old Farm Road | other_damage | 1983 | 0.01 | 0.01 | 403 (20.0) | 368.0 | street |
| L005 | Fitchburg | Route 2 | flooded | 2642 | 0.01 | 0.01 | 682 (20.0) | 158.0 | street |
| L073 | Leominster | Liberty Street | other_damage | 4194 | 0.0 | 0.0 | 456 (223.0) | 781.0 | street |
