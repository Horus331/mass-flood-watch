# WARN_END1: NWS warnings 'until further notice' (display; Mo's yes 31 Dec 10:04Z)

Fault: storm_archive.py (alerts_live) and outlook.py took `ends or expires`. For an NWS river warning with no end ('until further
notice'), `expires` is only when the message itself runs out, so the site showed such warnings ending at that time (31 Dec: the
Sudbury at Saxonville and Charles-side warnings showed as ending 18:00Z), and a Flood Watch for Acton read 'from 1 Jan 12:00Z until
31 Dec 18:00Z', an end before its start.

Change (display and state only; no model, score or list changes):
- alerts_live keeps `end` as before for the storm archive and adds `ends` (null when NWS gives none), `expires` and `open_ended`.
- sentinel: an open-ended alert has no end shown ('until further notice') and keeps counting until its message expires plus 6 h, so a
  late re-issue leaves no gap; a VTEC CAN or EXP drops an alert at once; the updates of one VTEC warning (same office, phenomenon,
  significance and event number) count as one alert, the newest sent.
- outlook: `ends` is null for an open-ended alert (it counts on every day from onset while it is in the feed), and the headline says
  'until further notice' when any flood warning is open-ended; otherwise the latest end, with minutes when they are not :00.
- forecast headline (watch_clause): an open-ended warning reads 'in force from <start> until further notice'; minutes when not :00.

Checks (written with the code, run before going live; all pass): (1) the five flood alerts of outlook.json 31 Dec 03:58Z replayed:
2 keep their ends (1 Jan 12:00Z, 16:30Z), 3 are open-ended; (2) the Acton watch shows on 1 Jan and is still counted at 31 Dec 19:00Z;
(3) no alert has an end before its start; (4) a cancelled (CAN) alert disappears at once; (5) the existing selftests of sentinel,
outlook, forecast and storm_archive pass. Cases kept: docs/proto/forecast/warn_end1_cases.

Also mended by the same change (WARN_TWO_TIMES1): the forecast headline showed the Ayer-area river warning ending 'Fri 9 AM' from
its first message while the outlook showed 'Fri 11 AM' from the update; one VTEC warning now counts once, at its newest end, and
11:30 shows as 11:30.
