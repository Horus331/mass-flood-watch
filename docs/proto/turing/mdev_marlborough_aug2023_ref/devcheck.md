# Drainage development check: marlborough (aug2023)

Development only (SWMM_PLAN.md section 5); nothing here is a test result. ref = one solver call as deployed; chunk = the same 5-min restarts with no pipes; drain = the mapped network (option (a)).

## 1. The seven sites

| Site | P ref | P chunk | P drain | depth 40 m ref | depth 40 m chunk | depth 40 m drain |
|---|---|---|---|---|---|---|
| M1 Phelps Road culvert over Mowry Brook | 0.02 | 0.02 | 0.00 | 0.14 | 0.16 | 0.12 |
| M2 Royce Road culvert over Mowry Brook | 0.02 | 0.02 | 0.00 | 0.14 | 0.15 | 0.10 |
| M3 Farm Road culvert over Mowry Brook | 0.01 | 0.01 | 0.00 | 0.13 | 0.13 | 0.08 |
| M4 Ripley Road at McGee Avenue (Millham Bro | 0.30 | 0.32 | 0.05 | 0.21 | 0.21 | 0.14 |
| M5 Hildreth Street near Cook Lane (two drai | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.01 |
| M6 Farm Road at Country Lane (undersized dr | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| M7 Maple Street south of Framingham Road (u | 0.01 | 0.01 | 0.02 | 0.03 | 0.03 | 0.03 |

## 2. First overflowing nodes (drain run)

| # | node | type | hour | max surcharge m3/s | lon, lat | nearest site within 300 m |
|---|---|---|---|---|---|---|
| 1 | CB029-8762 | catch_basin | 0.083 | 0.0413 | -71.56793, 42.36445 | - |
| 2 | CB082-9267 | catch_basin | 0.083 | 0.0216 | -71.54357, 42.34173 | - |
| 3 | CB082-9268 | catch_basin | 0.083 | 0.026 | -71.54366, 42.34163 | - |
| 4 | CB059-5634 | catch_basin | 0.083 | 0.026 | -71.51703, 42.34998 | - |
| 5 | DMH115-3792 | manhole | 0.083 | 0.0695 | -71.59152, 42.32118 | - |
| 6 | CB115-7370 | catch_basin | 0.083 | 0.0212 | -71.59071, 42.32020 | - |
| 7 | DMH082-3270 | manhole | 0.083 | 0.0724 | -71.54299, 42.34148 | - |
| 8 | J660 | junction | 0.083 | 0.0241 | -71.51667, 42.34999 | - |
| 9 | DMH054-2682 | manhole | 0.083 | 0.1984 | -71.57985, 42.35380 | - |
| 10 | CB072-1405 | catch_basin | 0.083 | 0.0502 | -71.52460, 42.34574 | M1 (4 m) |

Nodes that overflowed at least once: 1199. Network: {"nodes": 17584, "pipes": 16006, "inlets": 9793, "inlet_q_m3s": 0.0868, "outlets_mapped": 1353, "outlets_dead_end_near_water": 64, "outlets_box_edge": 0, "dead_ends_surcharging": 721, "network": {"pipes": 16006, "dropped_loop_edges": 144, "outlets": 1417, "dead_ends": 721, "slope_source": {"filled": 12071, "layer": 3881, "floor": 54}, "capacity_m3s_p10_p50_p90": [0.071, 0.132, 0.591]}}

## 3. Closures in Marlborough (P >= 0.5)

**chunk vs ref: what the restarts alone change:** 0 -> 0; added 0, removed 0


**drain vs chunk: what the pipes change:** 0 -> 0; added 0, removed 0


## 4. Mass balance (drain run)

```
{
 "totals_m3": {
  "planned_m3": 8346137.9,
  "captured_m3": 2100653.1,
  "solver_removed_m3": 2100653.1,
  "surcharge_m3": 916265.8,
  "outfall_m3": 1184387.3,
  "left_box_m3": 0.0,
  "route_balance_m3": 0.0
 },
 "pending_return_m3": 12569.9,
 "mass_balance": {
  "removed_minus_routed_m3": -0.0,
  "rel": 0.0,
  "pass_rule": "< 0.01 of captured"
 },
 "failed": null
}
```
- mdev_marlborough_aug2023_ref: solver 601 s, peak wet 1.7 km2
- mdev_marlborough_aug2023_chunk: solver 3474 s, peak wet 1.8 km2
- mdev_marlborough_aug2023_drain: solver 3382 s, peak wet 2.0 km2
