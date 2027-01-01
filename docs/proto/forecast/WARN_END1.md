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

## WARN_AHEAD2 (1 Jan 2027 01:05Z; found by the autopilot, reproduced)
- Fault: warnings_ahead() and in_force() skipped a message (onset passed, or CAN / EXP) before comparing versions, so an older message of
  the same VTEC warning could stay: at 00:40Z the Acton warning 0049 was listed in force (the 16:11Z EXT, onset moved to 00Z) and again
  ahead from 12Z (the superseded 14:47Z NEW). A partial cancel would have left the cancelled towns in force until the old end.
- Mend: supersede() at the top of both (nws_hold calls both): per VTEC key and town, only the newest sent message counts; a tie keeps both
  rows so the CAN / EXP skip removes only the cancelled one; alerts without VTEC pass unchanged.
- Checks (selftest): onset moved earlier and passed -> in force only; partial cancel -> Stow only; full cancel -> nothing; onset moved
  later -> ahead only; tie CAN / CON -> CON; no VTEC -> unchanged. Replay of 167 status versions since 30 Dec 00:40Z with the old and new
  code: 3 differ (00:10, 00:25, 00:40Z today), each only by losing the superseded Acton line ahead; no town in force changes.
- The outlook reads api.weather.gov/alerts/active directly (no look-back) and the forecast line reads status.json, so both follow. Still
  to check on a live case: whether the active feed itself can list a superseded message beside its update.
- The Acton Flood Watch left status.json after 00:00Z as the 6 h hold says (00:40Z status: five warnings, no watch).

## OPEN_SPAN1 (1 Jan 2027 09:10Z; found by the autopilot, reproduced by code read and replay)
- The 07:54Z outlook showed Thu 7 Jan as a storm on 2.1 mm: alerts_in() lets an open-ended river warning run through all 7 days, and 2.1 mm is
  just over LIGHT_MM, so the ALERT_BADGE1 alert-only branch was skipped. Mend: alert_only_day(): a day whose only flood alerts are river Flood
  Warnings stays alert-only up to RAIN_MM (10 mm); watches, Flash Flood Warnings, towns over the gate and WPC level 2+ unchanged. Selftests
  pass (2.1 mm river warning -> alert only; 12 mm -> storm; with a watch or a flash flood warning -> unchanged). Replay of 60 saved outlooks
  since 24 Dec: 3 days change (25 Dec 5.3 mm, 29 Dec 5.1 mm, 7 Jan 2.1 mm), each a river warning alone.
- Open question for Mo (public display, not changed): should an open-ended river warning be shown on days 3 to 7 at all, or only while the
  NWS message itself is valid?
