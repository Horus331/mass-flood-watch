# PUBLISH_ONCE1: publish the complete District 3 set once (2 Jan 2027 11:10Z; operations, no model change)

Found by the autopilot (11:00Z hand-off): the 06Z District shadow run of 2 Jan was published 7 times (09:10Z to 09:55Z). In
proto/turing/forecast_d3.slurm each member counts finished members only after it takes the publish lock; six members finished while
m0 was publishing, so each then counted 8 of 8 and published the same set again (about 10 needless commits to main, each a Pages deploy).

Mend (3 lines): a member that gets the lock after the complete set was published exits (flag $FC/PUBLISHED_ALL); the flag is set only
after the last commit of a complete set succeeded (set -e stops a failed push first, so the next member still publishes); a new solve
of the same cycle clears it, so a rerun publishes again. The PUBLISH=0 test branch sets the flag only when its commit succeeded.
Nothing in the model, the closures or the headline changes.

Rehearsal of the lock logic only (8 shell processes, /tmp, not the job): today's pattern 8 publishes before, 2 after (first member
early + the complete set); m0 last: 1 before and after; first complete publish fails: the next member still publishes (2 after).

Checks, written before it runs live: (a) the next three cycles have at most 2 'whole District 3' commits each; (b) the last one says
8 of 8 (or counts the failed members); (c) a rerun of one old cycle under its own PFX publishes again; (d) closures and headline the
same as without the mend on one cycle (by construction: only the number of publishes changes).
