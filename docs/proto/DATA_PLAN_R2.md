# Round 2 data plan: next model steps from data, not tuning (DRAFT, 3 Dec 2026)

TAB_BOARD Round 3, item R5 (Mo-delegated). **Draft only: nothing here is run, frozen or live.** Each item becomes a pre-registration
before any run. Development storms: Leominster 11 Sep 2023 (sep2023), Worcester Aug 2021 (aug2021). Locked storms untouched.

Why data now: recalibration round 1 (`docs/proto/recal/RESULT_RECAL1.md`) tuned the main runoff settings within published ranges and
found no real gain on 111 held-out storms. The earlier misses (`docs/proto/district/MISSES.md`) point to missing inputs (drainage,
culvert state, local low points), not to the runoff settings.

## What each data set changes, and how it would be tested

| # | Data (received) | What it feeds | Test, held-out | Condition / blocker |
|---|---|---|---|---|
| D1 | **Culvert sizes**: Marlborough hydraulic vulnerability points (sizes for 48 of the 71 unsized crossings within 30 m of ours); NAACC snapshot 30 Nov (District 3 towns: +12 crossings, 42 newer surveys, 41 new condition scores) | culvert-capacity (HDS-5) overtopping layer, damage and cascade layers. **Not** the flood solver, so closures and the ranking are unchanged | Pre-registered no-harm check on the development storms (overtopping layer readout only), then once on the 23 held-out District 3 storms: report sites within 60 m of a crossing, ranked by the overtopping layer, with sizes vs without | Crossing **positions** stay v1: swapping positions (v2) failed its no-harm test (`docs/proto/naacc/RESULT_XV2.md`) and needs a whole recalibration. Sizes are joined to the existing v1 crossings only |
| D2 | **Marlborough city reply (1 Dec)**: 18 Aug 2023 the worse storm, every listed site closed in both Aug 2023 storms, Glen St added, debris clogged Royce Rd and Farm Rd culverts | site labels; first real-world case for the blockage scenario | Amendment to the frozen Marlborough site rules before any new scoring (18 Aug primary; Glen St added; Hosmer St lot listed, not scored); rescore the deployed model (held-out for it, reporting only). Then a **development-only** blocked-culvert run (Royce Rd, Farm Rd) | Marlborough is development data for any blockage or drainage version from then on |
| D3 | **MassDOT District 3 recurring sites** (29 Oct): Route 20 / Grafton St, Route 20 near Walnut St (Shrewsbury culverts), Route 9 / Route 126, Route 2 (Sept 2023) | agency recurring-site label set | Rules frozen first (segments, storms that count); report how often the deployed model ranks each site among its top segments over the 23 held-out storms. Route 2 Sept 2023 = development storm, report only. Route 9 / 126 fixed by detention basins: listed, not scored after the fix | none |
| D4 | **Worcester records request W099082-113026** (311, DPW work orders, closed streets, Aug and Sept 2021) | second town test case | Already frozen before arrival: `docs/proto/worcester/PREREG_SEP2021_SITES.md`. Sept 2021 = held-out; Aug 2021 = development only | due ~14 Dec |
| D5 | **Lunenburg damage list** (41 rows, 11 Sep 2023) and 47 photos | road-edge washout labels (Paper 2 index) | Already used once (frozen Paper 2 test, "confirmed out of sample"). Same storm as the flood model's calibration, so **not** a test of the closure model. Photos could type each washout | photos need Mo (file placed where the Model tab can read it) |
| D6 | **Storm-drain networks** (Leominster, Marlborough, Fitchburg, Westborough) | drainage coupling (simple, EPA SWMM) | Pre-registered drainage test exists and is **unspent** (`docs/proto/drainage/SWMM_PLAN.md` §7) | paused: three development checks lowered water at the reported sites. Retest only after a town confirms the network at the sites (Worcester GIS, Fitchburg, CMRSWC via Prof. Mathisen) |
| D7 | **Soil moisture before the storm** (SMAP via NASA Earthdata; NWM soil saturation already in the feeds) | antecedent condition, #2 input in the sensitivity study | Depends on the N5 band test (running): if the wet bound adds sites, a pre-registered SMAP-based choice of band on the held-out storms | Earthdata account needs Mo. NWM saturation as a model input was tested 9 Nov and not adopted |
| D8 | **MassDOT Work Zones production key, GoTime** | network before the storm (frozen reporting-only plan `PLAN_WORKZONES.md`) | as frozen | Mo checks the production portal and his Gmail; switching the feed is a live change |

## Proposed order (to 15 Dec)
1. D2 amendment and rescore, D3 rules and readout (reporting only; one results file `claude/model_colab/2026-12-03_Received_Data_Results.md`).
2. D1 pre-registration, then the no-harm and held-out readout (overtopping layer only).
3. D4 when the Worcester records arrive (~14 Dec): run the frozen test once.
4. D7 after the N5 result; D6 and D8 wait on outside people or Mo.

Nothing here changes the live model. Adopting any result needs Mo's yes.
