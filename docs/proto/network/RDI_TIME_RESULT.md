# Responder delay over the whole storm (2 Dec 2026, reporting only)

Definition fixed before any number: `RDI_DEFINITION.md` addendum 1 (2d810874a9). Code `proto/rdi_time.py`; data `rdi_time_<run>.json`;
figure `fig/rdi_time.png`. Whole-District 3 runs, closed segments split at their flooded stretch (switched 3 Dec 2026, Mo's yes; whole-segment values of 2 Dec in
the git history of this file), every 30-min frame of the 48 h window.

| | Sept 2023 fire / hospital / police | Sept 2021 fire / hospital / police |
|---|---|---|
| Peak index | 0.061 / 0.038 / 0.109 | 0.255 / 0.181 / 0.501 |
| Hours with index ≥ 0.01 | 17.0 / 11.5 / 21.5 | 38.2 / 37.8 / 38.8 |
| Mean index over the hours with closures | 0.016 / 0.010 / 0.025 | 0.053 / 0.037 / 0.088 |
| Delayed coverage (million person-hours) | 2.3 / 3.8 / 2.1 | 7.7 / 15.8 / 7.6 |
| Average extra minutes of a delayed resident | 3.0 / 4.0 / 2.5 | 2.8 / 3.7 / 2.4 |

In plain words: the peak lasts a few hours, but a smaller delay stays for most of the 48 h window (about a day in Sept 2023, the whole
window in Sept 2021). A delayed resident waits about 2.5–4 extra minutes on average over the storm.

Caveats: the long tail is partly water ponded in closed lidar depressions that the model cannot drain (about 115 segments still closed at the
end of the window, `proto/resilience.py` caveat), so the duration is an upper bound. Peaks differ slightly from the peak-frame index
(`RDI_RESULT.md`), which used the frame with the most closed segments rather than the frame with the largest index.
