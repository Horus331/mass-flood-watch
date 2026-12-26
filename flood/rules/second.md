# The second version: rules written 26 Dec 14:46Z, before any of it is built
The first version (tag in git: commit 5427796f0) is frozen as experiments/rivers.yaml and stays runnable. What it showed: heights right where they are measured (0.79 m on 64 marks), rivers about right in big storms and too low in small and spring ones, road list ahead of the old model but not beyond luck, and not beyond a list of long roads.

## What may go in, and what decides
Nothing below is decided on the 90 open spots. Each has its own measurement:
| Idea | Decided on | Goes in if |
|---|---|---|
| Both models together (each road takes the better of its two places) | the two building storms, already read: 39.0 / 34.8 / 29.2 with the first soil delay | read again with the frozen first version, and the mean of the two fair scores is above both models alone |
| Flood-control dams hold a set release | river gauges below dams, storms not used to set the release | highest flow within half to twice in 70 % of the usable runs there, and the seven gauges change by less than 1 % |
| New pipe maps | towns hidden from the fit, as in rules/drains.md | the size check still passes, and the building storms are not worse |
| Winter and spring water | the 10 rivers over 11 years, a rule of its own; not the two ways already tried | a rule of its own |
| Leaves in the woods | the seven gauges with all storms, once more | they stay unless worse than experiments/delay.yaml by more than 5 % on all storms with the new files |

## How the second version is judged
1. Open spots: one look, by the same rule as the second road test (better than the old model on the two fair scores, above both lists of long roads).
2. Fresh storms, which no model has seen: see below.
3. The 23 held-out storms once, near the end. The 38 locked storms stay locked.

## Fresh storms: the first version against the old one
The storms of 24 and 28 December 2026 came after everything in the first version was fixed or are still to come. They are run with it as it stands, on measured rain (radar), and with nothing changed.
- Compared with the old model on the same measured rain, both lists of long roads, and chance. Same three scores, same way of reading a report as flood/truth/RULE.md, reports read by two readers before any list is opened.
- Few reports are expected (one storm of this size gave 1 to 10), so these storms are added to a running total and not judged alone.
- The task that owns the live forecast keeps its own storm test. This one changes nothing there and only reads its rain and its reports.
