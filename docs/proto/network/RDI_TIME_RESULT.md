# Responder delay over the whole storm (2 Dec 2026, reporting only)

Definition fixed before any number: `RDI_DEFINITION.md` addendum 1 (2d810874a9). Code `proto/rdi_time.py`; data `rdi_time_<run>.json`;
figure `fig/rdi_time.png`. Whole-District 3 runs, whole-segment closure as deployed, every 30-min frame of the 48 h window.

| | Sept 2023 fire / hospital / police | Sept 2021 fire / hospital / police |
|---|---|---|
| Peak index | 0.068 / 0.045 / 0.113 | 0.298 / 0.218 / 0.537 |
| Hours with index ≥ 0.01 | 20.5 / 12.0 / 22.5 | 38.2 / 37.8 / 38.8 |
| Mean index over the hours with closures | 0.018 / 0.012 / 0.026 | 0.062 / 0.045 / 0.097 |
| Delayed coverage (million person-hours) | 2.3 / 3.9 / 2.1 | 7.9 / 15.9 / 7.7 |
| Average extra minutes of a delayed resident | 3.3 / 4.8 / 2.6 | 3.2 / 4.4 / 2.6 |

In plain words: the peak lasts a few hours, but a smaller delay stays for most of the 48 h window (about a day in Sept 2023, the whole
window in Sept 2021). A delayed resident waits about 3–5 extra minutes on average over the storm.

Caveats: the long tail is partly water ponded in closed lidar depressions that the model cannot drain (about 115 segments still closed at the
end of the window, `proto/resilience.py` caveat), so the duration is an upper bound. Peaks differ slightly from the peak-frame index
(`RDI_RESULT.md`), which used the frame with the most closed segments rather than the frame with the largest index.
