# The one-site scoring gap (aug2026 written record X01): traced (20 Dec 2026)

Data: lit1_geom2 (proto/lit/segpd_dump.py with SCORE_AUDIT=1) on the deployed held-out runs, compared with the catalogue re-read.

- Same road geometry: the deployed aug2026 run and the catalogue have the same segment set (fingerprint 305971bc34a0) and the same
  distances from X01: 4.7 m to segment 22329 and 17.5 m to segment 22328.
- Different match lists: the deployed run's match file lists X01 on segment 22329 only; the catalogue re-read, where X01 is a newer label
  row, matches both segments within 30 m. 22328 is the one in the top 3 %, so the re-read gains one site.
- Likely cause (not yet proved): the run's published match file is written by proto/closure_ml.extract from prototype.label_segments on the
  run's own road-point set (Qm when present), while score_v2 matches newer label rows on the full point set. The rule (30 m) is the same;
  the point sets differ.

Decision: official figures stay 23/98 and 33/123. Before the next comparison against the deployed model, one match rule and one point set
are named for every label (backlog item), and the deployed baseline is restated once on it, with old and new figures in the CHANGELOG.
