# Claims (who is working on what)

| item | who | since | state |
|---|---|---|---|
| Turing queue keeps itself alive (Mo: yes 14 Dec) | thread | 14 Dec | scrontab disabled on Turing (job 2781848); runner waits and retries resubmit for its whole job instead; watchdog.sh kept for manual/OnDemand use |
| Dec 14-15 first cold-season prospective test | thread (plan from autopilot 15:45Z) | 12 Dec | freeze before rain; PREREG in docs/proto/prospective/dec2026/ |
| Forecast archive: every cycle, backfill, daily health | thread | 12 Dec | running (archive_daily.yml) |
| Cold-season runoff (winter catalogue, 4 ground settings on Turing) | thread | 12 Dec | pre-registered: docs/proto/coldseason/PREREG.md |
| No-rain members count start-up water (onset rule) | thread (plan from autopilot 09:44Z) | 13 Dec | checks queued (noonset_check_1); CHANGE_2026-12-13.md |
| Statewide fast map plus 1 m boxes (Mo's pick 13 Dec) | thread | 13 Dec | docs/proto/statewide/PLAN.md; fastmap check and statewide_v1 queued |
| ROAD_LINES1 sweep: other network.json road-line readers (top open BACKLOG item) | thread | 2 Jan | done 01:10Z: all keep every piece; nothing to mend |
| NOPLACE1: shared-point check on Worcester flood calls | thread | 2 Jan | done 02:15Z, report only: rule not applied (catches real repeat addresses) |
| PLAN_ENV1 in the other plan scripts (top open item needing no yes) | thread | 2 Jan | done 04:05Z |
| KEY_REACH1: reported places per small river basin (counts only) | thread | 2 Jan | done 05:20Z |
| CROSS_AREA1: MA Stream Crossing Project areas vs culvert areas | thread | 2 Jan | done 06:20Z: stopped at check (a), 10 crossings in District 3 |
| GATE_CALLS1 | thread | 2 Jan | not run: needs the sealed storm dates (rebuild only) and a rain history; handed to the rebuild |
| AQUEDUCT1 arm prepared (LF_XING_SKIP) | thread | 2 Jan | ready 08:15Z, not queued; rides with the next practice batch |
| PUBLISH_ONCE1: publish the complete forecast set once | thread | 2 Jan | live 11:10Z; checks on the next three cycles |
| USGS_SWEEP1: direct calls to the old USGS service | thread | 2 Jan | done 12:20Z: two live ones moved, check passed |
