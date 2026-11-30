# Drainage development check: marlborough (aug2023)

Development only (SWMM_PLAN.md section 5); nothing here is a test result. ref = one solver call as deployed; chunk = the same 5-min restarts with no pipes; drain = the mapped network (option (a)).

## 1. The seven sites

| Site | P ref | P chunk | P drainswmm | depth 40 m ref | depth 40 m chunk | depth 40 m drainswmm |
|---|---|---|---|---|---|---|
| M1 Phelps Road culvert over Mowry Brook | 0.02 | 0.02 | 0.00 | 0.14 | 0.16 | 0.08 |
| M2 Royce Road culvert over Mowry Brook | 0.02 | 0.02 | 0.00 | 0.14 | 0.15 | 0.07 |
| M3 Farm Road culvert over Mowry Brook | 0.01 | 0.01 | 0.00 | 0.13 | 0.13 | 0.05 |
| M4 Ripley Road at McGee Avenue (Millham Bro | 0.30 | 0.32 | 0.04 | 0.21 | 0.21 | 0.14 |
| M5 Hildreth Street near Cook Lane (two drai | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.03 |
| M6 Farm Road at Country Lane (undersized dr | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| M7 Maple Street south of Framingham Road (u | 0.01 | 0.01 | 0.01 | 0.03 | 0.03 | 0.01 |

## 2. First overflowing nodes (drain run)

| # | node | type | hour | max surcharge m3/s | lon, lat | nearest site within 300 m |
|---|---|---|---|---|---|---|
| 1 | DMH050-3437 | manhole | 0.083 | 0.0001 | -71.61626, 42.35246 | - |
| 2 | CB115-7433 | catch_basin | 0.083 | 0.0016 | -71.58381, 42.31780 | - |
| 3 | DMH111-2563 | manhole | 0.083 | 0.0002 | -71.59255, 42.32172 | - |
| 4 | DMH116-3212 | manhole | 0.083 | 0.0003 | -71.57552, 42.31960 | - |
| 5 | CB026-10090 | catch_basin | 0.083 | 0.0893 | -71.60482, 42.36210 | - |
| 6 | DMH115-3823 | manhole | 0.083 | 0.0001 | -71.58387, 42.31778 | - |
| 7 | DMH117-3691 | manhole | 0.083 | 0.0001 | -71.58485, 42.31577 | - |
| 8 | CB093-5079 | catch_basin | 0.083 | 0.0704 | -71.54162, 42.33671 | M7 (176 m) |
| 9 | CB115-9682 | catch_basin | 0.083 | 0.0891 | -71.58728, 42.31740 | - |
| 10 | CB050-9390 | catch_basin | 0.083 | 0.0053 | -71.61670, 42.35212 | - |

Nodes that overflowed at least once: 2535. Network: {"nodes": 17584, "pipes": 16006, "inlets": 9793, "inlet_q_m3s": 0.0868, "outlets_mapped": 1353, "outlets_dead_end_near_water": 64, "outlets_box_edge": 0, "dead_ends_surcharging": 722, "network": {"pipes": 16006, "dropped_loop_edges": 144, "outlets": 1417, "dead_ends": 722, "slope_source": {"filled": 12071, "layer": 3881, "floor": 54}, "capacity_m3s_p10_p50_p90": [0.071, 0.132, 0.591]}, "engine": "swmm"}

## 3. Closures in Marlborough (P >= 0.5)

**chunk vs ref: what the restarts alone change:** 0 -> 0; added 0, removed 0


**drain vs chunk: what the pipes change:** 0 -> 0; added 0, removed 0


## 4. Mass balance (drain run)

```
{
 "totals_m3": {
  "planned_m3": 9538707.4,
  "captured_m3": 2228502.8,
  "solver_removed_m3": 2228502.8,
  "surcharge_m3": 1157321.4,
  "outfall_m3": 1065168.0,
  "left_box_m3": 0.0,
  "route_balance_m3": -2302.1
 },
 "pending_return_m3": 12965.8,
 "mass_balance": {
  "removed_minus_routed_m3": -2302.659,
  "rel": 0.001033,
  "pass_rule": "< 0.01 of captured"
 },
 "failed": null
}
```
- mdev_marlborough_aug2023_ref: solver 601 s, peak wet 1.7 km2
- mdev_marlborough_aug2023_chunk: solver 3474 s, peak wet 1.8 km2
- mdev_marlborough_aug2023_drainswmm: solver 5772 s, peak wet 1.9 km2
