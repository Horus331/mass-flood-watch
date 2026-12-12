# CPU solver water creation at 2 m / 1 m: thread-count diagnostic (reporting only)

Written 10 Dec 2026, 22:40 ET (11 Dec 03:40 UTC), before any of the runs below. Work board card p4-heldout-grid, result 2 ("explain the CPU mass fault").

## What is known

- CPU (OpenMP) LISFLOOD-FP 8.2 runs at 2 m and 1 m in W1, L1 and L2 report a large negative Qerror in the last mass interval, i.e. water that no input explains: W1 2 m −159 m³/s, W1 1 m −244, L2 2 m −56, L1 2 m −17. CPU runs at 5 m and every M1 CPU run close (Qerror ≈ 0).
- Not from buildings or inlets: W1 2 m on bare ground (`fg_W1_2m_barec`) gives −159.9 m³/s and 20 closed segments; the same run on the GPU closes 4.
- The CPU depth field has a speckle pattern (typical of an unstable explicit update or of a data race between threads).
- All CPU fine-grid runs used 16 OpenMP threads (`ntasks 16`, `OMP_NUM_THREADS=$SLURM_NTASKS`).

## Question

Is the extra water a thread-count effect (a race in the OpenMP loops) or present with one thread (a CPU numerical problem at small cells)?

## Runs (same inputs and settings as `fg_W1_2m_barec`; only the thread count or the repeat changes)

| Run | Threads | Purpose |
|---|---|---|
| `fg_W1_2m_barec_r16` | 16 | repeat: is the 16-thread result reproducible? |
| `fg_W1_2m_barec_t4` | 4 | dose response |
| `fg_W1_2m_barec_t1` | 1 | no threading at all |

Readout: last-interval and run-total Qerror from each run's `res.mass`, and closed segments in the run summary (CPU at ≥ 1 thread vs the GPU bare 2 m run: 4 closed).

## Reading, fixed before the runs

- t1 clean (|Qerror| < 1 m³/s, closures within ±2 of the GPU) and t4/t16 not → a threading fault; next step: find the loop in the CPU source, and the production rule becomes "fine-grid CPU runs single-threaded or with a fixed build".
- t1 shows the same water creation → not threading; next step: time-step / CFL and depth-threshold handling at small cells (a separate note before any run).
- r16 different from the first 16-thread run → non-deterministic, which by itself points to a race.

Nothing here changes a live setting, a frozen rule or a scored result. P4 stays not frozen until this is explained.

## Interim result 1 (11 Dec 01:45 ET): the 16-thread repeat is identical; the extra water enters as a constant "rain" term after the rain ends

- `fg_W1_2m_barec_r16` reproduces `fg_W1_2m_barec` exactly: the same 24 segments at P ≥ 0.5, and every line of `res.mass` identical (last interval Qerror −159.9151 m³/s in both). So the 16-thread result is deterministic, which makes a thread race less likely (the 1- and 4-thread runs still decide).
- The mass file (`diag_cpufault_mass16` on the turing-queue branch) shows where the water comes from. The `Rain-(Inf+Evap)` column follows the storm up to hour 5 (309, 772, 30,896 m³ per 5-min interval) and then stays at **89,539 m³ per interval from hour 6 to the end (hour 18)**, although the rain file has 0 mm in hours 6–9 and 12–17 (`W1_raincheck_bi2.json`). Qerror ≈ Qin − Qout − dV/dt (e.g. 13.8 − 173.7 − 0.8 = −160.7 vs −159.9 booked), so the negative Qerror is that rain-like term: about 160 m³/s keeps entering after the storm, the outflow stays at ~173 m³/s against ~14 m³/s of river inflow, and the low ground fills (the W1 lake).
- Small negative Qerror already before any rain (−7 to −10 m³/s at hours 1–2).
- Reading: the fault is in the CPU solver's source term (rain or infiltration handling) at this grid, not in the momentum solver. Next, read-only: the CPU rain source and the same column in clean CPU runs (W1 5 m, M1 2 m) and the run's parameter file (`diag_cpufault_rain`). No new run until the cause is named.

## Correction to interim 1 (11 Dec 02:50 ET): the rain column is cumulative; the extra water is not rain

- The clean CPU runs (`diag_cpufault_rain`) show the same behaviour of the `Rain-(Inf+Evap)` column after the rain ends: W1 5 m holds ~85,800 m³ and M1 2 m ~24,000 m³ through hours 13–18, slowly falling (infiltration). So the column is the run total of net rain, not the rain of each interval, and its constant value in the W1 2 m run is normal. **The statement in interim 1 that a constant rain term keeps entering after the storm is wrong.**
- What stands: in W1 2 m the CPU solver books Qerror ≈ Qin − Qout − dV/dt ≈ −160 m³/s from hour 6 on, i.e. the outflow (~173 m³/s) exceeds river inflow (~14 m³/s) with no rain and a steady volume, so water appears inside the box. In the clean W1 5 m run the outflow tracks the inflow (27.2 vs 26.9 m³/s at hour 13, Qerror 0.00).
- The 4-thread run (`fg_W1_2m_barec_t4`) closes the same 24 segments (9.4 km) as the 16-thread runs, so a thread race is now unlikely; the 1-thread run decides.
- Leading candidate (not yet shown): the local-inertial update is unstable on parts of the 2 m grid (the speckle pattern) and the solver resets negative depths to zero, which adds water. Next, read-only: the CPU source for the depth update and the time-step rule; the CPU source path (`src/rain/...`) did not exist in the work folder, so the file list is read first.

## Result (11 Dec 2026, 09:50 ET): not a threading fault

The 1-thread run (`fg_W1_2m_barec_t1`, 8.7 h solve) is identical to the 4- and 16-thread runs: every mass line the same (last interval
Qin 13.84, Qout 173.713, Qerror −159.9151 m³/s; most negative −168.89), the same 24 segments (9.4 km) at P ≥ 0.5 (`diag_cpufault_mass`).
By the reading fixed above: **not threading**; the water appears deterministically in the CPU solver at this grid. Next step (separate note
before any run): the time step and depth-threshold handling at small cells, starting from the unbooked reset of negative depths in the
CPU depth update (`iterateq.cpp` UpdateH) and the boundary outflow at 2 m. Until explained, CPU runs at ≤ 2 m in W1, L1 and L2 stay not valid;
M1 and all 5 m CPU runs remain clean.

## Next step, written 12 Dec 2026 (00:40 ET) before any run: time step vs depth reset

Source facts (read-only, `tools/lisflood_src/iterateq.cpp` UpdateH): each floodplain cell gets `h += Tstep·(net face flux)/dA`, then
`if (h < 0) h = 0` with no entry in the mass account. Any step whose outgoing fluxes exceed the water in a cell therefore creates the
missing water silently, and the mass file shows it only as Qerror. Whether that happens often enough here depends on the time step.

Two diagnostics on the same inputs and settings as `fg_W1_2m_barec` (W1, 2 m, bare ground, CPU, 16 threads):

| Run | Change | What it shows |
|---|---|---|
| `fg_W1_2m_barec_cfl35` | `LF_CFL=0.35` (default 0.7) | whether the water creation depends on the time step |
| `fg_W1_2m_barec_negh` | opt-in counter build: the volume added by the negative-depth reset (Σ −h·dA) written per mass interval, as `LF_PATCH_SINK_COUNT` does for the sink; production builds untouched | how much water the reset adds |

Reading, fixed now:
- reset volume per interval within 10 % of |Qerror|·interval from hour 6 on → the reset is where the water comes from;
- `cfl35` last-interval |Qerror| below 10 % of 159.9 m³/s and closures within ±2 of the GPU bare 2 m run (4) → the CPU time step is too
  long for this grid; next note proposes a CFL setting for fine-grid CPU runs, tested on M1 (must stay unchanged) before any use;
- both → the instability shows up through the reset; the time-step fix is the remedy, the counter the check;
- neither → the reset and the time step are ruled out; next: the boundary outflow at 2 m (separate note).
Reporting only; no live setting, frozen rule or scored result changes. P4 stays not frozen.

## Result 2 (12 Dec 2026, 02:15 ET): with half the time step the water creation is gone

`fg_W1_2m_barec_cfl35` (same inputs, `LF_CFL=0.35`, 16 threads; mass file `diag_cpufault_mass_cfl35` on the turing-queue branch):
- last interval Qin 13.84, Qout 15.60, **Qerror −0.30 m³/s** (was −159.9 at CFL 0.7); most negative over the run −1.10 m³/s (was −168.9);
  run-total net rain the same (89,538.6 m³), so the inputs are unchanged;
- **5 segments at P ≥ 0.5** (was 24 at CFL 0.7; the GPU bare 2 m run closes 4);
- job time 1 h 24 min in all (solve + post), shorter than the CFL 0.7 runs.

By the reading fixed above (|Qerror| < 10 % of 159.9 m³/s and closures within ±2 of the GPU): **the CPU time step is too long for this
grid**; the W1 lake at 2 m came from that. The reset counter run (`fg_W1_2m_barec_negh`, rebuilt after an out-of-memory build) will show
whether the extra water entered through the unbooked negative-depth reset. Next, as fixed above: a separate note proposing a CFL value for
fine-grid CPU runs, checked on M1 (whose CPU runs were clean and must not change) before any use. Until then the CPU runs at ≤ 2 m in W1,
L1 and L2 stay not valid; nothing live or scored changes.

## Next step, written 12 Dec 2026 (02:30 ET) before any run: is CFL 0.35 safe for the clean boxes, and does it fix 1 m too?

Two runs on the CPU build, identical to their reference except `LF_CFL=0.35`:

| Run | Reference (CFL 0.7) | Why |
|---|---|---|
| `fg_M1_2m_bi_cfl35` | `fg_M1_2m_bi` (buildings + inlets; clean, Qerror ≈ 0) | a box with no fault must not change |
| `fg_W1_1m_bi2_cfl35` | `fg_W1_1m_bi2` (buildings + inlets; Qerror −244 m³/s) | the 1 m working grid in the faulty box |

Reading, fixed now:
- M1: same segments at P ≥ 0.5 and median |Δd| on wet road points ≤ 1 cm → CFL 0.35 does not move a clean run;
- W1 1 m: last-interval |Qerror| below 10 % of 244 m³/s → the 1 m CPU runs carried the same fault;
- both → proposed to Mo: fine-grid CPU runs use CFL 0.35, and the W1/L1/L2 fine-grid results that rested on CPU runs (the W1 2 vs 1 m
  verdict of 9 Dec, the L1/L2 2 m numbers) are redone once under their own frozen rules. Nothing is redone or changed before his yes.
- M1 moves → CFL 0.35 is not neutral; no proposal; next: a note on the depth threshold instead.

## Result 3 (12 Dec 2026, 05:15 ET): the water enters through the unbooked negative-depth reset

`fg_W1_2m_barec_negh` (counter build, CFL 0.7, otherwise identical; `diag_cpufault_negh_r2` on the turing-queue branch). The counter's
running total of water added by `if (h < 0) h = 0` in UpdateH: 6.67 million m³ at 57,300 s → 7.81 million m³ at 64,500 s, i.e.
**159.1 m³/s** over the last two hours, against the mass file's Qerror of −156.8 to −162.4 m³/s in the same intervals (−158.4 at
64,200 s). Within 2 %, inside the 10 % bar. The run itself repeats the CFL 0.7 behaviour (same mass lines as before).

By the reading fixed on 12 Dec 00:40 ET, with result 2: **the instability shows up through the reset.** At CFL 0.7 on this 2 m grid the
explicit update over-drains cells; the solver sets the negative depth to zero and the missing water is created without being booked.
The time-step fix (CFL 0.35) is the remedy; the counter is the check. Pending: M1 2 m and W1 1 m at CFL 0.35 (note of 02:30 ET).
