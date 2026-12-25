# MassDOT log rows that may mix fields from two events (EVENTS_FEED1, noted 25 Dec 2026 08:56Z)

Before 25 Dec 07:56Z the logger flattened all events of a poll into one row, so a row can carry a field of an earlier event where the last
event lacked that tag. Nothing is deleted; rows are kept as written. Autopilot read (25 Dec 08:45Z), to be rechecked:
- 23 of 229 rows have start and end dates in the wrong tag order.
- 3 rows have coordinates in the wrong order: 27 Nov 13:30Z I-495 Exit 88, 18 Dec 18:30Z I-195, 21 Dec 19:41Z US-1.
- Event 2814854457120099 (I-90, 4 Nov) is logged at two places, 42.21/-71.78 and 42.429/-71.594.
- No proto/data/labels_*auto.csv row cites massdot_events, so no wrong-place label came from it (autopilot search).
This detector misses rows mixed without an order change. Loss size per storm window: EVENTS_FEED1_loss.json.
