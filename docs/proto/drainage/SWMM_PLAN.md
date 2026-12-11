# Storm-drain networks with EPA SWMM: feasibility memo (Phase 0), network schema (Phase 1) and the Marlborough plan (30 Nov 2026)

Briefs:
- `claude/model_colab/2026-11-30_Prompt_Marlborough_Drainage_Change.md` (routing and surcharge; replaces `RESULTS.md` §5 v1)
- `claude/model_colab/2026-11-30_Prompt_Drainage_Networks_SWMM.md` (SWMM preferred; collect all networks)

Nothing in this memo has been run. Nothing changes in the live model.

## In plain words (for Mo)
- **What the first drainage plan got wrong.** It could only take water *off* the street. The city describes the opposite: pipes filled
  with water from upstream and pushed water *out* at undersized pipes and junctions.
- **What the new plan does.** It sends water into the pipes at the catch basins, moves it down the real pipe network to the outfalls,
  and pushes it back up onto the street wherever a pipe is too small for what arrives. That is what "surcharge" means.
- **Why EPA SWMM.** It is the standard free pipe model and does this properly.
- **How it works with our model.** Our flood model and SWMM take turns every few minutes and hand water back and forth.
- **What it can reproduce:** water at the four Marlborough drain sites if the pipes there are undersized, and where the network
  overflows first.
- **What it cannot reproduce:**
  - the three Mowry Brook culverts, which are a stream-crossing question
  - blocked catch basins
  - towns without a public pipe map, which keep today's behaviour
- **Cost.** Feasible on Turing for a town and later the District, but it makes each run slower, so the live forecast would need it only
  where pipes are mapped.

## 1. Why this is not the fourth generic drain attempt (§6)
The earlier variants all failed for the same reason:
- C2: a 25 mm/h sink on built-up roads
- `LF_INLETS`: HEC-22 inlets with a pipe-network cap
- `LF_DRAINS` / design drains: one design-storm sink

They removed water with **rates that did not depend on where the pipes go or how full they are**. None of them could put water back on
the surface. The new version uses the **mapped network** (diameter, slope, connectivity, outfalls) and **routes** the water, so a node
overflows when the pipes downstream are full.

## 2. Coupling options (Phase 0)
| | (a) Simplified routing in our code | (b) EPA SWMM 5 through PySWMM |
|---|---|---|
| Pipe physics | capacity-limited graph: each pipe carries at most its Manning full-flow capacity; travel time = length / full-flow velocity | full dynamic wave: surcharge, backwater, storage, pressurised flow |
| Surcharge | excess at a node returns to the surface at that node's cell | SWMM node flooding (`node.flooding`) returns to the surface |
| Backwater and tailwater from streams | no | yes (outfall stage can follow the 2D water level) |
| Code | about 300 lines of Python, NumPy only | PySWMM 2.2.0 (BSD-2-Clause, Oct 2026) with the SWMM 5.2.4 engine (US EPA, public domain); writing a `.inp` from the network |
| Run time, town scale (Marlborough, 16 k links) | seconds per coupling step | about 0.1–1 s per coupling step (SWMM engine, CPU) |
| Risk | too simple at junctions (the Hildreth/Cook case) | `.inp` building and stability (short pipes, missing inverts) |

**Exchange with LISFLOOD-FP 8.2 (both options).** The solver already runs our patched per-cell sink (`infilfile`, GPU kernel
`mfw_drain_sink_ACC`, `sim/colab/w9_lisflood.py`) and restarts from a depth file (`startfile`). Each coupling step Δt:
1. Run LISFLOOD-FP for Δt with a per-cell rate raster, where a positive rate takes water out at catch-basin cells (capture) and a
   negative rate puts water in at overflowing node cells (surcharge).
   - This is a two-line patch: drop the clamp to ≥ 0 and the never-below-zero guard stays for removal only.
2. Read the depth at the inlet cells. Inlet capture is the smaller of:
   - the inlet capacity (a fixed rate per catch basin, from the source named in the pre-registration: FHWA HEC-22 grate inlet in sag
     with a stated clogging factor)
   - the available volume
3. Step SWMM for Δt with those inflows (`node.generated_inflow`). Read node flooding and outfall flows.
4. Build the next rate raster: capture at the inlets, minus node flooding at the overflow cells; outfall flow is added at the outfall
   cell.

**Δt = 5 min**, the solver's output interval. That is short relative to the 30–60 min rise of these storms and keeps the number of
restarts reasonable. Stated now; not tuned.

**Mass balance, checked every run:**
- surface water removed = SWMM inflow
- SWMM inflow = outfall volume + flooding returned + storage change + SWMM continuity error (reported by SWMM)
- total error < 1 % of the captured volume, or the run is reported as failed

## 3. Cost
- **Restart overhead.** Each restart re-reads the grids. A town box (Marlborough, about 8 × 6 km at 20 m = 120 k cells) restarts in
  under a second, so 48 h at Δt = 5 min is 576 restarts, a few minutes. The full District (17.6 M cells) would take about 576 × (load
  + run). That is too slow by restarts.
- **District scale therefore needs one of:**
  - drainage only in boxes around mapped towns
  - a solver patch that reads a new rate raster in place without restarting (a file the kernel re-reads each Δt)

  The second is feasible because we already patch the source.
- **Live forecast.** Drainage stays off until a test passes. Then it would run only in towns with a network, so it adds no latency
  elsewhere (`docs/proto/forecast/LATENCY.md`).

**Recommendation.**
1. Build (a) first, about 1.5 days, to get the network graph, the inlet coupling and the mass balance working on Marlborough.
2. Then (b) SWMM on the same coupling, about 2–3 more days, because it handles junction surcharge and backwater, which (a) cannot.
3. Decide (a) vs (b) on the development check below, not on the seven sites.

**Total effort:** about 5 days for the Marlborough pilot, plus about 2 days for the Fitchburg network and the test.

## 4. Phase 1: one network schema for every town
- **Pipes:**
  - `id`, `from_node`, `to_node`
  - `diameter_m` and `shape` (circular / box H×W)
  - `material`, `length_m`
  - `inv_up_m`, `inv_dn_m`, `slope`
  - `source`, `filled` (a list of fields filled and how)
- **Nodes:**
  - `id`
  - `type` (catch basin / manhole / outfall / junction / headwall)
  - `x`, `y` (EPSG:26986)
  - `rim_m` (from 1 m lidar), `invert_m`
  - `source`, `filled`
- **Filling, every filled value flagged:**
  - diameter: the median of connected pipes, else 12 in (300 mm), the common minimum for municipal storm drains
  - inverts: rim minus cover (1.2 m), with slope from lidar and a floor of 0.5 %
  - connectivity: endpoint snapping within 1 m where node ids are missing
  - **no invented pipes**
- **Checks:**
  - orphan pipes and nodes
  - loops
  - flow direction from inverts, else lidar
  - share of filled values per field

**Coverage so far** (`docs/proto/audit/TOWN_DATA_INVENTORY.md`):
- Marlborough: downloaded, with ids and inverts on 26 %.
- **Fitchburg:** public, with inverts, structure ids and catchments; download started 30 Nov.
- MassDOT: inlets and manholes only.
- CMRSWC towns: on request.

## 5. Marlborough pilot: development check (pre-registered here, before any run)
Run 8 Aug 2023 with the deployed settings plus drainage (opt-in `LF_DRAINNET=marlborough`), (a) and later (b). **Development only**; the
seven city sites are not a test. Reported, not scored:
1. Do M4–M7 get water on the road? Report depth and P with and without drainage.
2. Where does the network overflow first? List the first 10 overflowing nodes by time.
   - Are they at Hildreth/Cook (junction), Farm/Country and Maple St (undersized), and on the Millham Brook line at Ripley/McGee?
3. Citywide: closures added and closures removed (P ≥ 0.5), each listed.
4. Mass balance as in §2.
5. M1–M3 (Mowry Brook culverts): unchanged by design.
   - The inputs that could change them are reported only: the city Culvert layer's real sizes against the statewide crossing record,
     blockage, and rain.

## 6. The real test (Phase 3; written before any drainage run, its pass rule fixed before the test storm is opened)
- **Labels the development has not seen:**
  - **Fitchburg** (public network) with its storm reports on storms held out from calibration: **Aug 2026** (held out; includes
    Wanoosnoc Rd, AUG2026-04) and **Sept 2018** (the Fitchburg replay)
  - Sept 2023 is excluded: it is the deployed model's calibration storm (Leominster).
  - The Fitchburg DPW records are added if they arrive.
  - or a second Marlborough storm with city records
- **Pass rule (to be frozen in `PREREG_TEST.md`):**
  - site recall at P ≥ 0.5 goes up
  - flagged segments in the drained town do not go up
  - the mass balance holds

  All compared with the deployed model on the same storm.
- **Live:** only after a pass, screenshots and Mo's yes. The map then shows where pipes are modelled.

## 7. Build log (30 Nov)
- **Networks built** (`proto/drainage/network.py`; QA in `NETWORK_<town>.md`):
  - Marlborough: 16,006 pipes, 367 km, 95 % of pipe ends by structure id.
  - Fitchburg: 7,763 pipes, 194 km.
- **Routing module (a)** `proto/drainage/route.py` (selftest passes):
  - Manning capacities by material (HEC-22 n)
  - loops broken
  - surcharge where inflow exceeds capacity
  - balance exact
- **Before any run (fixed now, not tuned):**
  - **Slopes:** 76 % (Marlborough) and 99 % (Fitchburg) of pipes have no slope in the layer. They are filled from the run's own lidar
    ground at the two pipe ends (rim − 1.2 m cover), floor 0.5 %, in the coupling step.
  - **Dead ends:** 785 (Marlborough) and 827 (Fitchburg) pipe ends lead nowhere in the layer. A dead end counts as an outlet when it lies
    within 10 m of the city's open-drainage lines, a culvert, or a mapped channel cell of the run. Otherwise it is a surcharge point, as
    in the layer. The counts of each are reported.
- **Coupler (a) built** (`proto/drainage/couple.py`, opt-in `LF_DRAINNET=<town>` in `sim/colab/w9_lisflood.py`, CPU only; selftest with a
  stand-in solver passes, balance exact). Fixed before the first run:
  - capture: catch basins only, HEC-22 grate in sag at 0.15 m, 50 % clogged (the `lf_inlets.py` constants), through the patched sink;
    what the solver actually removed is read from each chunk's `.mass` file and shared over the inlets in proportion to plan
  - surcharge and outfall flow return as rain on the node's cell in the next 5-min chunk; outlets outside the box leave it
  - restarts carry depth only. **The development check therefore has three runs**, same storm, same box, live settings, `LF_VOUT=0`:
    `ref` (one solver call), `chunk` (`LF_DRAINNET=none`: the restarts with no pipes) and `drain`. The drainage effect is read as
    drain vs chunk; chunk vs ref shows what the restarts alone change, and is reported first.
  - Marlborough box: EPSG:26986 188000, 894000, 203000, 905000 (network extent plus 1 km). Job `proto/turing/drainnet_dev.slurm`,
    readout `proto/drainage/devcheck.py`.
- **Westborough** network built (4,320 pipes, 106 km, 79 % of pipes in systems with an outfall; `NETWORK_westborough.md`).
- **Development check, option (a), Marlborough 8 Aug 2023 (30 Nov, `docs/proto/turing/mdev_marlborough_aug2023_ref/devcheck.md`;
  development only, not a test):**
  - **Restarts alone change nothing:** 0 closures in all three runs, and the site depths are within 2 cm. So the chunked coupling
    works.
  - **Mass balance is exact:** 2.10 million m³ captured, 1.18 million to outfalls, 0.92 million surcharged back.
  - **The pipes lower the water at the city's sites; they do not raise it:** M4 (Ripley/McGee) 0.21 → 0.14 m (P 0.32 → 0.05).
    M5–M7 stay dry, as in the run without pipes.
  - **The first overflows are artefacts:** they come in the first 5 minutes, at catch basins and dead ends (721 dead ends surcharge),
    not at Hildreth/Cook, Farm/Country or Maple St. Instant routing with a capacity cap surcharges any node that has no outlet from
    the first drop.
- **Decision (Claude, under Mo's 12:23 instruction "do what is right"):** option (a) does not reproduce the surcharge the city describes.
  So the pre-registered Fitchburg/Marlborough test (`PREREG_TEST.md`, 11 sites, usable once) is **not spent on (a)**. Next is option
  (b), EPA SWMM with dynamic wave, storage and proper outfall/dead-end handling, on the same coupling. It gets the same development
  check first, and the test is run on whichever version passes the development check.
- **Development check, option (b) EPA SWMM 5.2 dynamic wave, same storm and box (30 Nov, `docs/proto/turing/mdev_marlborough_aug2023_drainswmm/devcheck.md`;
  development only, not a test):**
  - **The engine is sound:** SWMM routing error 0.0 %; coupling mass balance 0.10 % of the 2.23 million m³ captured (rule < 1 %);
    1.07 million m³ to outfalls, 1.16 million m³ surcharged back.
  - **Same outcome as (a):** M4 (Ripley/McGee) P 0.32 → 0.04, depth 0.21 → 0.14 m; M1–M3 lower; M5–M7 stay dry (≤ 0.03 m).
    Closures in Marlborough at P ≥ 0.5: 0 in all three runs.
  - **First overflows again in the first 5 minutes,** spread over the city (2,535 nodes overflow at least once; 722 dead ends), not at
    Hildreth/Cook, Farm/Country or Maple St; only one of the first 10 is within 300 m of a site (M7, 176 m).
- **Decision (Claude, under Mo's 12:23 instruction):** neither (a) nor (b) passes the development check, so the pre-registered test
  (`PREREG_TEST.md`) is **not run**; it stays unspent. With two independent routings giving the same answer, the limit is the
  surface water reaching the inlets (the 2D model puts little water on these streets), not the pipe solver. Nothing goes live.
  Next steps are for Mo and the advisors: (1) check the mapped network at M5–M7 against the city's description (sizes, connections,
  inlets), (2) whether the city's reports there come from storms with radar rain higher than 8 Aug 2023 at those streets.
- **Next development check (written before the run, 30 Nov 18:15; development only, Marlborough 8 Aug 2023, not a test):** the
  network near M4–M7 matches the city's description (readout of `network.json` within 100 m of each site), so the open question is the inflow.
  M5 (Hildreth/Cook) collects 42 catch basins through 12–18 in pipes to an outfall; M6 (Farm/Country) has 4–5 in pipes; M7 (Maple St)
  6–10 in pipes ending at a manhole with no outlet; M4 12–36 in to an outfall. The 2D model generates almost no rain excess on these
  sloping streets (NLCD 0 % impervious at most road cells), so the inlets receive little water. Check: the same SWMM coupling with the
  1 m impervious grid (`LF_IMP_FILE`, already built; `IMP=1`), cases chunk_imp and drainswmm_imp, read with `devcheck.py` against ref.
  Reported, not scored. If M5–M7 then surcharge and the first overflows move to the named junctions, the combined variant becomes the
  candidate for the pre-registered test (`PREREG_TEST.md`, still unspent); otherwise the drainage line stops until the towns confirm
  the networks and the storm date.
- **Result of that check (run 1 Dec 01:31 UTC, `docs/proto/turing/mdev_marlborough_aug2023_drainswmm_imp/devcheck.md`):** the rule
  is not met. With the 1 m impervious grid and SWMM, M5–M7 stay at P 0.00–0.02 and 0.00–0.05 m of water within 40 m; none of the
  first ten overflowing nodes lies within 300 m of any site. Mass balance passes (0.085 % of captured). The impervious grid alone
  (chunk_imp) raises the stream sites M1–M4 a little (M4 P 0.30 to 0.36) and adds three closures (New St, Windsor St, Hurley Cir);
  adding the pipes removes all three and lowers M4 to 0.05. (The devcheck table labels both columns "imp": the first is chunk_imp,
  the second drainswmm_imp.) Decision as written: the drainage line stops here; `PREREG_TEST.md` stays unspent until the towns
  confirm the networks at M5–M7 and the storm date of the reports. Nothing goes live.

## 8. Amendment 2 (4 Dec 2026, 16:53 ET): Physics Round 2 item P2, drainage on the fine grid (written before any fine-grid drainage run)
Brief: `claude/model_colab/2026-12-04_Prompt_Physics_Round2.md` P2 (Mo-delegated 4 Dec). The 20 m checks (§7) lowered water at the city
sites; a likely reason is that a 20 m cell cannot concentrate water at a catch basin. This amendment restarts the development check on the
fine grid. **Development only (Marlborough, 18 Aug 2023); `PREREG_TEST.md` stays unspent.**

1. **Where and when.** P1 box M1 (`docs/proto/finegrid/PREREG.md`), storm aug2023b, nested exactly as the P1 fine run of M1 (same inflow
   file, rules of Amendment 1). Grid = the P1 working resolution. If the coupled run (CPU chunks, §2) does not finish in 24 h on one
   Turing node at that grid, the next coarser P1 grid is used and this is reported. Not started before the P1 decision is written.
2. **Inlets at their mapped positions.** Marlborough catch basins (city layer, 10,952) placed on the cell holding each mapped point;
   capture = HEC-22 grate-in-sag capacity at 0.15 m ponding × (1 − clog), as §2. MassDOT inlets on state roads in the box added with
   the same capture and no pipe (water captured there leaves the domain), reported as their own line.
3. **Clogging as an explicit parameter.** Three drained runs: clog = 0, 0.5 (the HEC-22 design value used so far), 1.0 (`LF_INLETS_CLOG`);
   plus one run with clog 0.5 and the two debris-blocked Mowry Brook culverts (Royce Rd, Farm Rd; `LF_XINGS_PARTIAL=1.0`,
   `LF_XINGS_SET=ids:u62560,u55932`, as `DEVCHECK_BLOCKED.md`). Engine SWMM (`LF_DRAINNET_ENGINE=swmm`). The undrained fine run of P1 is the reference.
4. **Readouts (reported, not scored):** the §5 items 1–4 for every run; depth at the road point nearest each of M1–M8 (`proto/depth_obs.py
   compare`, rows MARL-*); mass balance (< 1 % of captured, §2).
5. **Rule for spending `PREREG_TEST.md` (fixed now):** the drainage line goes to its real test only if, in the clog 0.5 run, water
   concentrates at the named surcharge sites: at least 3 of M4–M8 have ≥ 0.10 m on the road (deployed closure depth) **and** at least
   one of the first 10 overflowing nodes lies within 300 m of M5, M6 or M7; and the mass balance holds. Otherwise the drainage line stays
   paused and the result is recorded in PROJECT_LOG §6 with the fine-grid numbers. Any change to this rule is a new amendment before the run.

## 9. Amendment 3 (8 Dec 2026, 22:50 ET): P2 on the 1 m grid with buildings (written before any fine-grid drainage run)
Mo's decision (work board `grid-1m`, 7 Dec 04:22 ET, confirmed 8 Dec 15:41 ET): P1.3 buildings and P2 drainage run at **1 m** in the nested
boxes. This replaces "Grid = the P1 working resolution" in §8 item 1; the 1/2/5 m convergence with buildings + inlets runs separately and
does not change this check. Everything else in §8 stands, including the rule in §8 item 5. **Development only; `PREREG_TEST.md` stays unspent.**

1. **Runs (all M1 box, aug2023b, 1 m, nested as `fg_M1_1m`, CPU build with the sink patch, `LF_VOUT=0`):**
   buildings in every run as P1.3 Amendment 3 (`LF_BUILDINGS=hf:buildings/M1_buildings_massgis.json`, `LF_BUILDING_ROOF=flat`,
   `LF_BUILDING_ROAD_M=2`; all four boxes passed the three checks on 8 Dec).
   - `fg_M1_1m_p2ref`: one solver call, no drainage (reference).
   - `fg_M1_1m_p2chunk`: `LF_DRAINNET=none`, the same 5-min chunks and restarts with no pipes (what the restarts alone change).
   - `fg_M1_1m_p2c0`, `_p2c05`, `_p2c10`: `LF_DRAINNET=marlborough`, `LF_DRAINNET_ENGINE=swmm`, `LF_DRAINNET_MASSDOT=1`, `LF_INLETS_CLOG` = 0, 0.5, 1.0.
   - `fg_M1_1m_p2c05blk`: as `_p2c05` plus the two debris-blocked Mowry Brook culverts (`LF_XINGS_PARTIAL=1.0`, `LF_XINGS_SET=ids:u62560,u55932`).
2. **Nested inflows in chunks (code fix, `proto/drainage/couple.py`).** The 20 m checks had no inflow hydrographs; on the fine grid the
   M1 box has 5 river inflows (`bdyfile run.bdy`). Each chunk restarts the solver at t = 0, so the series is cut per chunk (`chunk.bdy`: the
   value at t0 and t0 + 300 s, linear as LISFLOOD-FP interpolates). Without this every chunk would replay the first 5 minutes of inflow.
3. **MassDOT inlets (§8 item 2), rule fixed from geometry only:** of the 108 MassDOT surface inlets in the run box, 100 lie within 10 m
   (`lf_inlets.NODE_DEDUP_M`) of a city catch basin (median 1.2 m: the same structures in both inventories) and are not added twice; the
   other 8 are added with the same capture and no pipe (what they take leaves the domain, reported as `free_inlets_left_m3` and included in
   the mass balance).
4. **Box edge (reported, not changed):** of the city network, 2,136 nodes lie in the run box (1,249 catch basins); 17 pipes leave the box
   (their outlet ends are outlets) and 26 enter it from outside. Water those 26 would bring is not modelled, as the surface outside the box
   is not modelled either; the river inflows carry the upstream stream flow.
5. **Sites in this box:** M1-M3 and M5-M7 lie in the run box; M4 and M8 (Ripley Ave) lie about 4.5 km west, outside it. The §8 item 5
   rule is unchanged, so in this box "at least 3 of M4-M8 with >= 0.10 m" means all three of M5, M6, M7, together with the first-10-node
   condition and the mass balance.
6. **Readouts (§8 item 4):** `finegrid.slurm STEP=p2check` (devcheck items 1-4 per drained run against `_p2ref` and `_p2chunk`; site grid
   readout; `depth_obs.py compare`, MARL-* rows). If a coupled run does not finish in 24 h on one node, §8 item 1 applies (next coarser grid, reported).

## 10. Amendment 4 (10 Dec 2026, 21:30 ET; written before any run under it): no re-capture of returned water, capture limited to the cell's own water, dead ends as storage

Mo's yes (work board `drain-recapture-fix`, 10 Dec 19:02 ET). Reason: at 1 m in M1 (`P2_1M_RESULT.md`) the coupler captured 281,000-601,000 m³
against ~33,000 m³ of rain excess, because water the network returned to the surface in one 5-minute chunk was captured again in the
next, and dead-end pipes returned everything they took. Changes (opt-in `LF_DRAINNET_A4=1`; everything else in sections 8-9 unchanged):

1. **No re-capture of returned water.** In chunk k, an inlet whose cell receives returned water (surcharge or outfall from chunk k-1)
   plans no capture in chunk k.
2. **Capture limited to the cell's own water.** An inlet plans at most (water on its cell at the start of the chunk + rain on its cell
   during the chunk) / chunk length, and never more than its HEC-22 capacity (clogging as in section 8). Returned water does not count.
3. **Dead ends as storage.** A dead-end node that is not an outlet (section 7 rule unchanged) first stores what reaches it, up to the
   full volume of the pipes that end at it (π D²/4 × length); only the excess surcharges. Stored water stays in the pipes (reported as
   `dead_end_storage_m3`, part of the mass balance).

Runs, readout and rule: the same six M1 runs of section 9 (`fg_M1_1m_p2ref`, `_p2chunk`, `_p2c0`, `_p2c05`, `_p2c10`, `_p2c05blk`) with
`LF_DRAINNET_A4=1` and the suffix `_a4`, the same `finegrid STEP=p2check` readout and the unchanged section 8 rule. Added check before the
rule is read: captured volume ≤ rain excess + river inflow entering the box (otherwise the run is reported as still recirculating and
the rule is not applied). Development only, nothing live. `PREREG_TEST.md` stays unspent until these runs are read out. Note: these are
CPU runs; M1 CPU runs close their mass balance (10 Dec check), so the CPU water-creation fault seen in W1/L1/L2 does not apply here; each
run's `.mass` Qerror is reported with the readout.

## 11. Amendment 5 (11 Dec 2026, 10:05 ET; written before any run under it): mass-balance condition judged against the water entering the box

Mo's decision (work board `drain-recapture-fix`, 11 Dec 08:47 ET, option b). **This amendment is made after seeing a failed balance check**
in the Amendment 4 runs (`P2_1M_A4_RESULT.md`), and is recorded as such.

Why: the volume the routing engine (SWMM continuity) does not account for is about 22 m³ both before and after Amendment 4. Only the
denominator of the section 8 check changed: captured volume fell from 281,000–601,000 m³ to ~1,600 m³, so the same 22 m³ went from about
0.007 % to 1.4 % of captured without any change in the physics. Against all the water entering the M1 box (~33,000 m³ of rain after losses
plus river inflow), 22 m³ is about 0.07 %, too small to move any road reading.

Change (opt-in `LF_DRAINNET_A5=1`, `proto/drainage/couple.py`): the coupler balance condition is |removed − routed| < 1 % of the total
water entering the box during the run = rain fed to the solver on the box cells + river inflow (the Qin column of each chunk's mass file
× 60 s). The 1 % figure is kept. The share of captured volume is still reported (`rel_captured`). Everything else in sections 8–10 is unchanged.

Runs: only `fg_M1_1m_p2c0_a5` and `fg_M1_1m_p2c05_a5` (same settings as the `_a4` runs plus `LF_DRAINNET_A5=1`); the reference, restarts-only,
clog 1.0 and clog 0.5 + blocked-culvert `_a4` runs are reused (the amendment does not change their solve). Then the `p2check` readout and the
rain check on all six, the section 8 rule applied once on the clog-0.5 run, and M5–M7 depths reported. Development only, nothing live.
