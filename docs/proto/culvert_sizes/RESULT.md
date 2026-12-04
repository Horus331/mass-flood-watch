# D1 culvert sizes: overtopping-layer readout (reporting only)

Rules `PREREG_D1.md` (frozen first). Flow-based crossings only.

| Storm | scored v1 / d1 | sites with a crossing within 60 m | sites P ≥ 0.5 v1 / d1 / d1 without city | sites in top 3 % v1 / d1 / d1 without city |
|---|---|---|---|---|
| jul2021 | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| sep2021 | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| sep2022 | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| jul2023 | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| aug2023 | 942 / 987 | 0 / 1 | 0 / 1 / 0 | 0 / 1 / 0 |
| aug2023b | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| aug2026 | 942 / 987 | 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| **total** | | 0 / 1 | 0 / 1 / 0 | 0 / 1 / 0 |

Development storms (A3, crossings with p_culvert ≥ 0.5, v1 / d1): sep2023 73 / 74; aug2021 100 / 101.

No pass/fail (PREREG_D1 §3). The overtopping layer is not part of p_close; p_depth and closures are not touched by this readout.

## Reading
- New sizes make 45 more crossings scoreable in District 3 (942 → 987 with a modelled flow and a size); the development storms gain one
  overtopped crossing each (sep2023 73 → 74, aug2021 100 → 101).
- On the 7 held-out storms the 29 report sites almost never sit within 60 m of a sized crossing: 0 sites with v1 sizes, 1 with D1 sizes
  (Aug 2023, MetroWest), and that one comes from a Marlborough city size, so it disappears without the city sizes (B3). Marlborough is
  development data since 1 Dec, so this single site is not evidence for the layer.
- Conclusion: the size data is a correct data fill but changes almost nothing the held-out reports can check. Moving `crossings_d1.json`
  into the live crossings file would be a live change (Mo's call); it would not change `p_close`.

## Rerun note (A1)
v1 and d1 are read from the same fresh runs, so `p_depth` and closures are identical between them by construction. The fresh runs
`dm_<storm>_d1q` were also compared with the published `dm_<storm>_ref` runs (same settings): 6 of 9 storms are identical (max |ΔP| = 0);
jul2021 (max |ΔP| 0.02), jul2023 (0.35) and sep2021 (0.14; closed segments 354 → 335, peak wet area 176 → 168 km²) are not. No solver
code changed between the runs (all solver commits after 28 Nov are opt-in paths not used here) and the rain inputs are the same
(MRMS Pass2, same totals and rain excess). Cause not yet found; candidates: run-to-run variation on the GPU, or the 28 Nov re-post of the
published runs. A smaller version of this was already visible on 3 Dec (H1 deployed rerun: 486 flags vs 478 in the 30 Nov reference).

### Rerun note, follow-up (4 Dec 2026, 11:00 UTC)
A second identical rerun of Sept 2021 (`dm_sep2021_rep2`) matches the published run exactly (max |ΔP| = 0; 354 closed segments; peak
wet area 176.0 km²), while the first rerun (`dm_sep2021_d1q`) gave 335 and 168.1 km². Same code, same settings, same rain: the solver on
Turing gives one of (at least) two outcomes for the same input. Most likely cause (not yet confirmed): the GPU jobs may run on A100, H100
or H200 cards (`constraint: A100|H100|H200`), and floating-point results differ between card types. The D1 comparison is not affected
(v1 and d1 are read from the same run). For pre-registered comparisons between runs, pinning one GPU type would remove this.

Nodes (Turing `sacct`, diag `diag_gpu_types.md`): reruns that differed from the published runs ran on gpu-5-31 (jul2023, sep2021 d1q) and
gpu-4-15 (jul2021); reruns that matched ran on gpu-4-11 (sep2023), gpu-4-12 (sep2021 rep2) and gpu-5-31 (aug2023b, a light storm). The
nodes of the original runs are not recorded here. So the evidence fits node-to-node variation but does not prove it. For run-to-run
comparisons from now on, the Model tab will pin one GPU type (`constraint: A100`) on its own test runs (not on the live forecast).
