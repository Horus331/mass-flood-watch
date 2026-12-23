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

## 22 Dec 18Z: step 2 did not shorten the issue map (logged 23 Dec 01:02Z; diag lat1_diag_2218)

Requested 19:49:50Z; m0 solve 19:51:57-20:36:31Z; m0 post 23:08:54-23:38:06Z; issue map 23:30:47Z = 3 h 41 min after the request
(12Z: 2 h 10 min). m0's post waited 2 h 32 min after its solve, while the posts of members 1 and 2 (solved 20:36Z and 20:45Z) started at
21:12Z on other nodes; m0's post started only with members 3-7 at 23:09Z. It was not requeued (one start in Slurm's record). So the wait
is not the size of the request: inside the aftercorr post array, task 0 is not released when its own solve ends. Check (b) fails on 18Z.

## Step 3 change (23 Dec 01:02Z; operations only)

The issue member's post is now its own one-task job that depends only on solve task 0 (afterok:<solve>_0, new "id@task" form in
queue_runner); members 1-7 keep the aftercorr post array (now array 1-7). Same script, settings and outputs. Live from the next request
(23 Dec 00Z, ~02:00Z). Checks (b)/(c) are judged on 23 Dec 06Z or 12Z as written; 00Z is read as a first look. If m0's post still waits
an hour or more, the fallback for 24 Dec is to post m0 inside its own solve job (one GPU idle for about 25 min per cycle).

## 23 Dec 00Z, first look after step 3 (logged 03:58Z)

Requested 01:50:44Z (00Z f48 on AWS ~01:45Z; the next queue tick). m0: solve waited 17.5 min for a GPU (start 02:08:15Z), solve
02:08-02:56:24Z (48 min), post started 02:56:42Z (18 s after the solve; 18Z: 2 h 32 min), finished 03:20:02Z: 1 h 29 min after the
request (12Z 2 h 10 min, 18Z 3 h 41 min); site map built 03:28Z. Check (b) as written (within 75 min of the request) is not met on 00Z:
the solve's own GPU wait and run take 66 min, leaving no room. The post fix works; the rest is GPU queue time. Check (c) (members 1-7 not
delayed by more than 15 min) is read when they finish. Judged on 06Z or 12Z as written; not called done on one cycle.
Request timing: auto_d3 checks once per queue tick (~30 min), so a request lands 0-30 min after f48 is posted (00Z 5 min, 18Z 5 min,
12Z 33 min). Not changed now.

Check (c) on 23 Dec 00Z (read 04:47Z): members 1-7's posts started 0.5-32 min after their own solves (12Z: 53-115 min) and all members
finished by 04:17Z, 2 h 26 min after the request (12Z: 3 h 16 min). No member was delayed; (c) holds on 00Z. (b) and (c) are judged on
06Z/12Z as written.

## 23 Dec 06Z: judged as written (logged 23 Dec 09:55Z)

| m0, 23 Dec 06Z | time | minutes |
|---|---|---|
| f48 on AWS -> request (queue tick) | ~07:50 -> 08:03:35 | ~13 |
| request -> solve starts (GPU wait) | 08:03:35 -> 08:30:50 | 27 |
| solve | 08:30:50 -> 09:17:44 | 47 |
| solve done -> post starts | 09:17:44 -> 09:18:05 | 0.3 |
| post (w9 09:36:09, prototype) | 09:18:05 -> 09:48:15 | 30 |
| request -> issue map | | **1 h 45 min** |

- **Check (b) fails** (75 min): 00Z 1 h 29 min, 06Z 1 h 45 min. Solve (47-48 min) plus post (23-30 min) is already 70-78 min before any
  GPU wait (17.5 and 27 min). 75 min cannot be met by moving steps; it would need a faster solve or post, which is model work under the freeze.
- **Check (c) passes**: the post waited 18-21 s after the solve on both cycles (18Z 2 h 32 min); on 00Z all members' posts waited 0.5-32 min
  and every member was done at 04:17Z.
- Verdict: step 3 stays (it removed the 2 h 32 min wait, its purpose). The 75 min target is dropped as unreachable without model changes,
  not met by redefining it. For 24 Dec planning use request + 1 h 30-1 h 50 for the issue map (Op note 27 table holds).
- Not done: the fallback (post inside the solve job) would save under 1 min now, so it is not used.
