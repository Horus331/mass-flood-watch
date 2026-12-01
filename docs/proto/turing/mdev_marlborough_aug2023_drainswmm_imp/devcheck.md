# Drainage development check: marlborough (aug2023)

Development only (SWMM_PLAN.md section 5); nothing here is a test result. ref = one solver call as deployed; chunk = the same 5-min restarts with no pipes; drain = the mapped network (option (a)).

## 1. The seven sites

| Site | P ref | P imp | P imp | depth 40 m ref | depth 40 m imp | depth 40 m imp |
|---|---|---|---|---|---|---|
| M1 Phelps Road culvert over Mowry Brook | 0.02 | 0.04 | 0.02 | 0.14 | 0.22 | 0.16 |
| M2 Royce Road culvert over Mowry Brook | 0.02 | 0.07 | 0.02 | 0.14 | 0.23 | 0.15 |
| M3 Farm Road culvert over Mowry Brook | 0.01 | 0.06 | 0.01 | 0.13 | 0.22 | 0.12 |
| M4 Ripley Road at McGee Avenue (Millham Bro | 0.30 | 0.36 | 0.05 | 0.21 | 0.21 | 0.14 |
| M5 Hildreth Street near Cook Lane (two drai | 0.00 | 0.00 | 0.00 | 0.01 | 0.04 | 0.03 |
| M6 Farm Road at Country Lane (undersized dr | 0.00 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 |
| M7 Maple Street south of Framingham Road (u | 0.01 | 0.02 | 0.02 | 0.03 | 0.05 | 0.01 |

## 2. First overflowing nodes (drain run)

| # | node | type | hour | max surcharge m3/s | lon, lat | nearest site within 300 m |
|---|---|---|---|---|---|---|
| 1 | DMH050-3437 | manhole | 0.083 | 0.0001 | -71.61626, 42.35246 | - |
| 2 | DMH026-4204 | manhole | 0.083 | 0.0 | -71.60424, 42.36214 | - |
| 3 | CB073-2451 | catch_basin | 0.083 | 0.0001 | -71.51147, 42.34762 | - |
| 4 | CB089-49663 | catch_basin | 0.083 | 0.0009 | -71.59008, 42.33592 | - |
| 5 | CB023-6805 | catch_basin | 0.083 | 0.0446 | -71.49253, 42.36601 | - |
| 6 | CB115-7288 | catch_basin | 0.083 | 0.0991 | -71.58495, 42.31630 | - |
| 7 | DMH111-2563 | manhole | 0.083 | 0.0001 | -71.59255, 42.32172 | - |
| 8 | CB054-44461 | catch_basin | 0.083 | 0.0001 | -71.57762, 42.35055 | - |
| 9 | CB082-9275 | catch_basin | 0.083 | 0.0002 | -71.54296, 42.34164 | - |
| 10 | CB116-9206 | catch_basin | 0.083 | 0.0011 | -71.57558, 42.31959 | - |

Nodes that overflowed at least once: 3034. Network: {"nodes": 17584, "pipes": 16006, "inlets": 9793, "inlet_q_m3s": 0.0868, "outlets_mapped": 1353, "outlets_dead_end_near_water": 64, "outlets_box_edge": 0, "dead_ends_surcharging": 722, "network": {"pipes": 16006, "dropped_loop_edges": 144, "outlets": 1417, "dead_ends": 722, "slope_source": {"filled": 12071, "layer": 3881, "floor": 54}, "capacity_m3s_p10_p50_p90": [0.071, 0.132, 0.591]}, "engine": "swmm"}

## 3. Closures in Marlborough (P >= 0.5)

**chunk vs ref: what the restarts alone change:** 0 -> 3; added 3, removed 0

- added: 15361 New Street; 16727 Windsor Street; 27305 Hurley Circle

**drain vs chunk: what the pipes change:** 3 -> 0; added 0, removed 3

- removed: 15361 New Street; 16727 Windsor Street; 27305 Hurley Circle

## 4. Mass balance (drain run)

```
{
 "totals_m3": {
  "planned_m3": 11214335.1,
  "captured_m3": 2414132.6,
  "solver_removed_m3": 2414132.6,
  "surcharge_m3": 1249942.3,
  "outfall_m3": 1156914.1,
  "left_box_m3": 0.0,
  "route_balance_m3": -2051.6
 },
 "pending_return_m3": 13793.0,
 "mass_balance": {
  "removed_minus_routed_m3": -2052.1,
  "rel": 0.00085,
  "pass_rule": "< 0.01 of captured"
 },
 "failed": null
}
```
- mdev_marlborough_aug2023_ref: solver 601 s, peak wet 1.7 km2
- mdev_marlborough_aug2023_chunk_imp: solver 802 s, peak wet 2.2 km2
- mdev_marlborough_aug2023_drainswmm_imp: solver 3199 s, peak wet 1.9 km2
