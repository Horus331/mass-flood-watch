# DRAIN_EST2: second and last attempt (rules, 25 Dec 2026, written after DRAIN_EST1 failed and before this run)

Why a second attempt: DRAIN_EST1 failed one part of its bar (Sturbridge AUC 0.609 < 0.65). Its target counted a segment as piped
when any point was within 30 m of a pipe, so 59-95 % of road in the training towns counted as piped and the target mostly told
rural from town roads. This attempt changes only the target, decided from that finding, not from any flood score.

Target: a segment is "piped" when at least half of its length (points densified to 10 m) lies within 30 m of a mapped drain line.
Everything else is as in `DRAIN_EST1_PREREG.md`: the same 13 training towns, the same 11 inputs with no town or data flag, the same
two models, leave one town out, the same pass bar (mean AUC at least 0.75, no town below 0.65, predicted share within 15 points
in at least 10 of 13 towns), the same Worcester catch-basin side check (also on the half-length rule) and the same LEARN1 rules
including the "town has data" placebo. No flood report is used. If this fails, no third target is tried under this name.
