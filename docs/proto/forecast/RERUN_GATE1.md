# RERUN_GATE1: an older or less complete forecast run never overwrites a newer publish (23 Dec 2026)

## What happened
- 23 Dec 00Z cycle: run 51239889033 (started 03:40Z) published the full cycle at 06:58Z: 32 of 32 box runs, 0 likely, 3 possible.
- At about 03:55Z I had re-run the failed jobs of the older run 51221379807 (started 01:45Z). That re-run finished at 09:06Z and published
  over the full cycle (8184e41b0) with its original commit (before OUTLOOK_RAN1) and its 01:46Z data: 0 likely, 1 possible, max 6 h
  rain 33.9 mm instead of 38.9 mm. It replaced the forward-test ledger row, the archive files of the cycle, the site packs and the outlook.
- 09:47Z: the 06:58Z outputs were put back (45fa05560); the 09:04Z files stay in git history at 8184e41b0.
- Cause: a re-run of failed jobs keeps its old commit and old gate output, and the publish step never asked whether the cycle on main
  came from a newer or fuller run.

## Change
- New proto/publish_guard.py. A new first step of the publish job compares this run with the status file on main for the same prefix:
  newer cycle on main -> skip; same cycle published by a run with a higher run id -> skip; same cycle with more finished box runs on main
  -> skip; same cycle on main without a stamp (published before this change) -> skip unless this run has more finished box runs.
  GitHub keeps the run id across re-runs, so the run id orders runs by when they started and fetched their data.
- Every later publish step (packs, frames push, outlook, rain timeline, ground, archive, ledger, commit) runs only when the guard says yes.
- The status file now carries `publish`: run id, attempt, commit and finished box runs.
- Limit: a run that started before this change has no guard in its own commit. Rule from now on: never re-run an old forecast run once a
  newer run has published the same cycle (written in the agent log).

## Checks, written before the change went live
(a) selftest: an older run's re-run of a cycle a newer run published (stamped or not) is refused; a newer cycle on main is refused.
(b) selftest: a newer run with more finished box runs replaces a partial; a re-attempt of the same run that finishes more replaces its own
    partial; a newer run with fewer finished box runs does not replace a full publish.
(c) live: the 24 Dec 00Z, 06Z and 12Z cycles each publish once, with a `publish` stamp, and no run is skipped by the guard by mistake
    (a skip shows as a "publish guard" warning in the run).

## Results
(a) and (b) passed (python proto/publish_guard.py selftest). (c) pending.

## 23 Dec 17:48Z: first live reading, and a second cause found
- Run 51335214423 (scheduled 12:43Z) waited in the concurrency queue behind the 06Z run, started 13:10Z and ran the **06Z cycle again**
  for 4 h (its due step read forecast_status.json from the commit the run was created on, which still said 00Z). At publish the guard
  read main (06Z, 32 finished box runs, published before the stamp existed) and skipped: "already published (unstamped, 32 finished box
  runs; this run 32)". Correct: nothing was overwritten. Check (c) is still read on the 24 Dec cycles.
- Amendment (live now): the due step fetches forecast_status.json and outlook.json from main before deciding, so a queued scheduled run
  no longer repeats a cycle that was published while it waited. Check, written now: the next scheduled run that waits behind a run of
  the same cycle ends at due with run=false (or runs only the outlook refresh).
- The 12Z cycle had no public run until the keeper's run 51392165049 (dispatched 17:16Z, runs the newest cycle); the shadow 12Z District
  run (Turing) was not affected and is the scored run.

## Check (c), first live cycle (24 Dec 02:50Z)
23 Dec 18Z: run 51439684602 published once at 02:08Z on 24 Dec (37 likely, 154 possible), guard "publish" and the status carries the stamp
(run 51439684602, attempt 1, 32 finished box runs). The 18Z run's publish finished inside the old 20 min limit. 24 Dec 00Z, 06Z and 12Z still to read.
24 Dec 00Z: run 51476080706 (45 min publish limit) published once at 06:51Z (114 likely, 63 possible), stamped (32 finished box runs).
