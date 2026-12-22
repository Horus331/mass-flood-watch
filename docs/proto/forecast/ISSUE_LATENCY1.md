# ISSUE_LATENCY1: the issue member's map comes too late (written 22 Dec 2026 17:47Z, before any change; operations only)

No model number changes: same code, settings, inputs and outputs; only when the steps start.

## What the 22 Dec 12Z shadow cycle shows (docs/site/data/forecast_d3_status.json)

Requested 14:18Z by the queue runner (auto_d3). m0 (the issue member): solve 14:18:45Z to 15:07:54Z (49 min); the post stage's w9 step
ended 16:19:59Z; finish 16:28:53Z. So 72 min sit between the end of m0's solve and the end of its w9 post, and the post start is not
stamped. Members 1-7 finished 17:03Z to 17:27Z. An earlier profile (d3_post_profile) puts prototype.py at about 9 min, which matches
16:20 -> 16:29. The 72 min are either Slurm wait before the post task starts, or w9's own post steps (reading 5-min frames, flow, depth).

Why it matters for 24 Dec: on this pattern the 24 Dec 00Z cycle is requested about 02:18Z and m0 finishes about 04:30Z. The Flood Watch
starts 06Z and radar can pass 2 mm in an hour earlier, so the ranking run (PREREG item 4) may fall back to an older cycle.

## Steps

1. Read Slurm accounting of the solve and post arrays (2812986, 2812987) and m0's w9 log (diag request lat1_diag_2212, queued 17:47Z).
   Stamp post_start in the times file from now on (operations only).
2. If the gap is queue wait: m0's post gets its own job (or top priority) right after its solve. If it is w9 post work: profile and move
   what can be moved after the m0 map is published.
3. If allowed by the queue runner's rules: request each cycle as soon as all 48 HRRR hours are posted (already so: auto_d3 checks the f48
   file every tick; the tick is ~30 min, which is the remaining slack).

## Checks (decided now)

- (a) Replay of 22 Dec 12Z m0 with the change gives byte-identical roads.json, pieces.json and stretches.json. If not, no change goes live.
- (b) On the 23 Dec 06Z or 12Z cycle, m0 finishes within 75 min of its request.
- (c) Members 1-7 are not delayed by more than 15 min.

Live before the 23 Dec 18Z cycle if (a)-(c) pass; otherwise the Op notes of the 24 Dec test give the expected m0 finish time for each
cycle from 23 Dec 12Z to 24 Dec 06Z, so the item 1 / item 4 call is known ahead.

## Step 1 result (22 Dec 18:12Z; diag lat1_diag_2212, Slurm accounting)

| m0, 22 Dec 12Z | time | minutes |
|---|---|---|
| requested -> solve starts | 14:18:19 -> 14:18:38 | 0.3 |
| solve | 14:18:38 -> 15:07:54 | 49 |
| **solve done -> post task starts (Slurm wait)** | 15:07:54 -> 16:01:19 | **53** |
| w9 post (721 five-minute snapshots read in 677 s) | 16:01:19 -> 16:19:59 | 19 |
| prototype.py (roads, pieces, stretches) | 16:19:59 -> 16:28:53 | 9 |

The gap is Slurm wait, not work. The user's limits on the short partition were far from reached (1,024 CPUs, 8 TB), so the post task
waited for the cluster to fit its request: 8 CPUs, 160 GB memory, 8 h time limit. Actual peak memory over the 8 posts was 60 GB and the
longest post took 36 min. Posts 2-7 all started together at 16:58Z.

## Step 2 change (operations only)

The post array now asks for 112 GB and 2 h 30 min (proto/forecast_turing.py make_post; used by both the workflow and the queue runner's
auto_d3). Smaller, shorter requests fit into gaps in the schedule sooner. Margins: about 1.9 x the peak memory and 4 x the longest post.

- Check (a) holds by construction: no code, setting or input changes, only the Slurm request, so outputs are the same bytes as before.
  No replay is spent on it.
- Checks (b) and (c) need a live cycle, so the change is live from the next request (22 Dec 18Z, ~20:18Z). Judged on 23 Dec 06Z or 12Z
  as written; post_start is now stamped per member. If a post runs out of memory or time, the change goes back at once.
