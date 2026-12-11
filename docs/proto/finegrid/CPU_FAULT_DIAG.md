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
