# Culvert drainage area vs its NWM reach: result

Made 2026-12-13T13:54Z by `proto/culvert_area.py` (pre-registration `PREREG_CULVERT_AREA.md`). Report only: the live feed is unchanged.

Classes (944 crossings): bigger_stream 6, on_reach 468, side_stream 470

| Check | Value | Rule | Result |
|---|---|---|---|
| (a) StreamStats crossings | n 7, median abs ln 0.037, worst 2.37x | ≤ 0.405, ≤ 3x | pass |
| (b) culverts ≤ 10 m from the flowline on their reach | 130 of 167 (0.778) | ≥ 0.75 | pass |

**Method usable.**

Today's live suspects (2026-12-13T12:54Z): 27. Area says side stream: 14; on the reach (would be cleared): 13; on a bigger stream: 0; unknown: 0. Side-stream culverts not yet suspects: 456.
## What it means (13 Dec 2026)

- **The ground-based areas are good.** On the 7 crossings with a surveyed (StreamStats) drainage area, the lidar area is within 4 % at
  the median; the worst is 2.4×. Check (b) passes at 78 %.
- **About a quarter of the live culverts are compared with the wrong stream.** Of the 502 culverts the live feed uses (within 100 m of
  a reach), 129 drain less than half of what enters their reach; their median area is about 2 % of the reach's. For them the NWM reach
  flow is roughly 50 times too much, so "may overtop" is far too easy. Today's two rules mark 27 culverts: the area agrees on 14 and
  says the other 13 really are on their reach (those should not be hidden). It finds 115 more side-stream culverts the rules miss.
- **Next step (after the 14–15 Dec storm test, its own changelog entry):** scale the reach flow to each culvert by its area,
  `Q_culvert = Q_reach × A / TOT`, in place of the two guess rules. `A`, `TOT` and the class per culvert are in `culvert_area.json`.
- **Shadow from now on.** Each live NWM run also writes `area_shadow` into `nwm.json`: the same culverts with the reach flow scaled by
  their own area. The map is unchanged. This gives a side-by-side record through the 14–15 Dec storm. Early sign: one culvert the
  `low_flow` rule hides is on its reach by area and still over capacity in dry weather, so its barrel record is likely wrong; the
  `low_flow` rule should stay for barrel errors when the scaling goes live.

## Live (18 Dec 2026)

The scaling is live in `proto/live_feeds.py` (CHANGELOG 2026-12-18). The low-flow rule stays for barrel errors; the side-stream rule now covers only culverts without an area.
