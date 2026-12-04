# D1: culvert sizes into the overtopping layer (pre-registration, 4 Dec 2026)

Data plan item D1 (`docs/proto/DATA_PLAN_R2.md`). **Frozen before any size is joined or any run is read.** Reporting only; nothing live.

## 1. What changes, and what does not
- **Changes:** the sizes (shape, span, rise, fill, barrels, material, inlet) of crossings that the deployed set (`docs/network/crossings_all.json`,
  "v1") already has. 9,393 v1 crossings lie in District 3; 1,120 of them carry a usable size today.
- **Does not change:** crossing positions (v1 stays; v2 failed its no-harm test, `docs/proto/naacc/RESULT_XV2.md`), the flood solver (it does not
  read sizes), `p_depth`, `p_close` and the closure ranking. Only the HDS-5 overtopping layer (`culvert_probability` in `proto/prototype.py`,
  reported as `p_culvert`) and the layers that read sizes (damage, cascade, live capacity check) can move.

## 2. Size sources, in order of precedence (fixed now)
1. **NAACC snapshot 30 Nov 2026** (`data/naacc/2026-11-30/`): for a v1 crossing already linked to a NAACC survey, take the newest survey's
   barrel fields when the v1 row has none or the survey is newer. Link = the existing v1 `naacc` id only (no new position matching).
2. **Marlborough hydraulic vulnerability points** (`data/drainage/marlborough/1048_hydraulic_vulnerability_points.geojson`,
   `docs/proto/marlborough/hvp_match.json`): a city size goes to the v1 crossing nearest within 30 m, only when that crossing has no NAACC size.
   Round pipes "N in" → circular, rise = span = N × 0.0254 m; "W x H" (ft) → box. Bridges and entries without a size are skipped. Material and
   inlet: unknown → the layer's existing defaults (concrete, headwall); fill: unknown → the existing 0.6 m default.
3. Anything else stays as in v1. No size is guessed.

Output: `docs/network/crossings_d1.json` (v1 rows, sizes filled, a `size_src` column), with a count table by source. Built by
`proto/culvert_sizes_d1.py`, committed before any run.

## 3. Checks
**A. No-harm (development storms sep2023, aug2021, whole-District 3 radar runs, deployed settings):**
- A1 `p_depth` and the closed-segment list identical with v1 and with d1 crossings (expected by construction; any difference = a bug, stop).
- A2 Development labels caught at P ≥ 0.5 unchanged (sep2023 33/90, aug2021 5/14, as `docs/proto/recal/CHOICE.md`).
- A3 Overtopping layer readout (reported): crossings with `p_culvert` ≥ 0.5, v1 vs d1.

**B. Held-out readout, once (7 held-out District 3 storms: aug2023, aug2023b, aug2026, jul2021, jul2023, sep2021, sep2022; 29 sites):**
- B1 Crossings that can be scored (have a size and a modelled peak flow), v1 vs d1.
- B2 Held-out report sites with a crossing within 60 m, ranked by that crossing's `p_culvert`: how many sites have a crossing with
  `p_culvert` ≥ 0.5, v1 vs d1; the same at the 3 % top of crossings by `p_culvert`.
- B3 The same without Marlborough sizes (source 2), because Marlborough is development data for blockage and drainage since 1 Dec and its
  city reply has been read (it touches the Marlborough sites of the Aug 2023 storms).

No pass/fail: the overtopping layer is not in `p_close`, and a size is a data correction, not a tuning choice. Moving sizes into the live
crossings file is a live change and needs Mo's yes; making `p_culvert` part of `p_close` would need its own pre-registration.

## 4. How it is run
Turing, CPU post only where the solve output of the existing `dm_<storm>_ref` runs is still on disk; otherwise a fresh solve with the same
settings (deterministic; A1 then also checks it). Full post (`proto/prototype.py --crossings <file>`, not the SEGDUMP light post) twice per
storm: v1 and d1. Readout `proto/culvert_sizes_d1.py readout`. Locked storms untouched.

## 5. Known limits (stated before any number)
- 9 storms only; few held-out sites lie near a crossing (number reported in B2).
- The Marlborough sizes come from a city layer edited in 2026; fills are unknown (0.6 m default).
- The held-out sites were already inspected (30 Nov miss diagnosis); this is a readout, not an independent test.

## Execution note (4 Dec 2026, after the first readout, before any number)
The readout job (`culv_d1_readout`) ran on all 9 District runs and found **no crossing flows**: the GPU run folders on Turing keep
`xings.json` but contain no `.Qx/.Qy` flux files (Turing diag `diag_xings_d1.md`), so `q_peak_m3s` was never filled. No overtopping
number exists for v1 or d1, so nothing was read. Fresh solves (§4) only help if the GPU solver writes the flux files; that is not yet
confirmed. D1 is paused here; the sizes file stays committed. Next step, if taken: one short GPU test run that checks for flux files
before any District rerun.

## Execution note 2 (4 Dec 2026, 06:00 UTC, before any number)
Cause found: the nine `dm_<storm>_ref` runs were post-processed twice (the 28 Nov duration re-post). The first post read the flux files
and deleted them (by design); the re-post rewrote `xings.json` without flows (10,736 crossings, none with `q_peak_m3s`). A 3-hour GPU probe
(`qout_probe`, Leominster box, development storm) confirmed the GPU solver writes `.Qx/.Qy` when `LF_QOUT=1`. So, per §4, the nine
storms are solved again with identical settings under new names `dm_<storm>_d1q` (solve on GPU, light post on CPU, then the readout);
the published `_ref` runs are not touched. A1 is then checked directly: `p_depth` of `_d1q` vs `_ref`.
