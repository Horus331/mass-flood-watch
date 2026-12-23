# OUTLOOK_RAN1: put the flood-model result on the day that holds the storm (23 Dec 2026)

## What was wrong
The 7-day outlook built at 06:58Z on 23 Dec showed:
- Wed 23 Dec (dry, 0 mm): level 4, "Flood model ran", with the 48 h model headline (0 likely, 3 possible).
- Thu 24 Dec (the storm, 73 towns over the gate): level 3, "Heavy rain possible: the 48 h forecast reaches only the start (to Thu 7 PM) ... The flood model runs as the storm comes into range."
- Headline: "Flood model run for the storm Wed–Fri".

The model result was put on every day fully inside the 48 h window, so a dry day carried a level 4 label, and the day the model
actually ran for read as if the model had not run. Display only: no model number was wrong.

## Change (proto/outlook.py)
Each day first gets its rain verdict. When the 48 h cycle ran (state run or error, not forced), the result goes on the "model days":
the days the window touches that hold 2 mm or more (town maximum) inside the window. A day the window covers only in part reads
"Flood model ran on the start of the storm (to Thu 7 PM)", with "Rain after Thu 7 PM is not in this run yet" in its detail.
If no day holds 2 mm inside the window (the HRRR gate fired on rain the NBM does not show), the old rule stays: days fully inside.

## Checks, written before the change went live
(a) selftest: a dry day fully inside the window reads Quiet; the rainy partial day gets level 4 with the partial wording and the model
    headline; a rainy day outside the window keeps its own verdict; the storm starts on the rainy day; the old cases still pass.
(b) local rebuild from a fresh fetch at 07:50Z on 23 Dec with the 00Z status: Wed Quiet (level 0), Thu level 4 "Flood model ran on the
    start of the storm (to Thu 7 PM)", headline "Flood model run for the storm Thu–Fri".
(c) the next live outlook build: Wed 23 Dec not level 4, Thu 24 Dec level 4.

## Results
(a) passed. (b) passed (ERO and NWS alerts could not be fetched from this machine, so Fri read level 2 locally; on Actions they are fetched).
(c) passed on the live 13:08Z build (06Z cycle, run 51293234743 on 330da78a8): Wed 23 Dec level 0 "Quiet", no model result; Thu 24 Dec level 4 "Flood model ran" (2 likely, 71 possible), result_here; storm s1 starts and peaks 24 Dec; headline "storm Thu–Fri". Fri 25 Dec reads the partial-window wording (window ends Fri 1 AM). The 06:58Z build seen at 09:47Z-13:08Z was the pre-change outlook put back by the restore (RESTORE_SITE1).
