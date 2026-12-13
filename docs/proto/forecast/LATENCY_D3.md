# Whole-District 3 run on Turing: where the 6–10 h delay goes, and the fix plan (30 Nov 2026)

District coverage plan (c), agreed with Mo on 30 Nov: the district run stays hidden until a test passes. This is operations only: no
model setting changes.

## Measured (the shadow run's own member times, `docs/site/data/forecast_d3_status.json`)
| HRRR cycle | queue request | first GPU start | issue member solved | last member solved | last post finished | published | total |
|---|---|---|---|---|---|---|---|
| 29 Nov 06Z | 12:21 (+6.3 h) | 13:00 | 13:37 | 14:44 | 16:08 | 16:15 | **10.3 h** |
| 29 Nov 12Z | 14:16 (+2.3 h) | 14:44 | 15:23 | 16:11 | 17:46 | 17:52 | **5.9 h** |
| 29 Nov 18Z | 22:57 (+5.0 h) | 23:24 | 00:01 | 01:54 | 03:33 | 03:45 | **9.8 h** |
| 30 Nov 00Z | 04:44 (+4.7 h) | 04:52 | 05:28 | 06:11 | 07:50 | 08:00 | **8.0 h** |

Where the time goes:
1. **Before Turing hears of the cycle: 2.3–6.3 h.**
   - HRRR's 48 h run reaches AWS about 1 h 45 min after issue.
   - The GitHub forecast workflow is scheduled 40 min later, but **GitHub starts scheduled runs 1–2 h late**: the 02:40Z run of 30 Nov
     started at 04:33Z.
   - The queue then waits up to 30 min for the next tick.
2. **Waiting for GPUs: 8–40 min**, then 36–40 min of solve per member. The 8 members do not all get GPUs at once, so the last one
   finishes 40–110 min after the first.
3. **Post-processing: about 1.5 h.** It starts only after *all* solves, because the post array depends on the whole solve array.
4. **Publishing: about 10 min.**

## Fixes, in order (expected total after each)
1. **Turing starts the run itself.** The queue runner already ticks every 30 min on Turing and Turing reaches AWS (the solver downloads
   HRRR there). Each tick checks whether the newest 00/06/12/18Z HRRR 48 h cycle is complete on AWS and queues the district run for it
   once. This removes GitHub's late start. Expected: **3.5–4.5 h**.
2. **The issue member publishes as soon as it is done.** The post depends on the solve per array task (Slurm `aftercorr`) instead of
   the whole array, and the issue member's post publishes first. The script already lets member 0 publish first; it was blocked by the
   whole-array dependency. Expected: issue-member map at **about 3 h**, with the 8-member agreement following when the last member
   finishes.
3. **Closures before frames.** Write and publish the closure status (prototype closures, k-of-n), then build the 5-min map frames
   (`build_data.py`) in a second commit. Expected: closures at **about 2–2.5 h**.
4. **Shorter post.** Profile `prototype.py` on the 17.6 M-cell grid and use the 8 cores the job already has. Target: the post under
   30 min, for a total of **about 1.5–2 h**.
5. **Same publish fix as `publish.sh`.** `forecast_d3.slurm` still runs `git pull --rebase` in the shared clone. That is the failure
   mode found on 28 Nov: a stale unpushed forecast commit blocked every rebase. It moves to the private-index commit.

Each fix is checked on the shadow run, which is not public, and measured with the member times above. The public forecast (the boxes)
is untouched.

## Status (30 Nov, 16:30Z)
- **Fix 1 on since 15:38Z:** `auto_d3` is set in `jobs.json`. The 12Z cycle was still queued by GitHub (15:33Z, +3.5 h), before the
  switch; the first cycle Turing can queue itself is 18Z (HRRR 48 h run on AWS about 19:45Z). Checked in the 18:30 ET health check.
- **Fix 2 live:** post tasks depend on their own solve task (`aftercorr`).
- **Fix 3 in place:** the k-of-n closure status is committed before the 5-min frames are built (`map_pending: true` until the second
  commit); the public forecast pointer moves only with the second commit.
- **Fix 4, step 1 in place:** each member's post now records when the w9 post-processing ends (`post_w9` in the member times) and profiles
  `prototype.py` (cProfile); the issue member's profile is published as `d3_post_profile.txt`. Step 2 (the speed-up itself) follows from
  that profile.
- **Fix 5 live** (private-index commit).

## Fix 4, step 2 (13 Dec 2026)
Measured on the 13 Dec 06Z cycle (issue member): HRRR issue 06:00Z, queue request 07:58 (+2.0 h; Turing queues it itself, fix 1),
GPU start 08:10, solved 08:45 (35 min), w9 post finished 10:21, closure step (`prototype.py`) 10:40, map 10:46: **4.8 h** in all.
The w9 post read each 5-min depth snapshot twice plus the .Qx/.Qy flux pair, one at a time: 577 snapshots x 4 ASCII grids of 17.6 M
cells (~2.3 s each). `prototype.py` took 1,128 s, 740 s of it in HDS-5 bisections for culvert flows (`d3_post_profile.txt`), two thirds
of them at the road crest, which does not change between cycles.
Change: one pass over the snapshots on 8 processes, a C text parser (same float32), and a memo of `q_at_headwater` kept on Turing
scratch between cycles. Identical outputs (selftests). Expected total after it: about 3-3.5 h from HRRR issue to the district map,
most of it now HRRR's own delay (1 h 45 min) and the GPU solve. Next measured on the first cycle after the change.
