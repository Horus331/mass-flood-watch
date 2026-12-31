# The open key read again (written 31 Dec 2026, 19:05Z, before anyone read its official rows for this)
Why: open.json was cleaned for city-app reports only. Its official and news rows (58 of 96 reports) came from the old project unread. The hourly check found among them wind and snow reports and crossings pinned kilometres away. The sealed clean key does not carry this: all its 137 reports went through two blind readers (truth/sealed_read), and crossings were put where the text says. The old sealed key of 123 places, on which 36.6, 26.8 and 35.8 % were read, may carry it.
How: exactly as for the sealed key, same instructions (sealed_read/HOW.md), same code path (sealed_key.py): two readers who see text only, no map of the model, no score, not each other. The 38 city-app reports stay as read on 25 Dec, at their own points. One thing more than there: a report with an 'exact' point that lies over 500 m from the crossing or street that both readers found goes to where the text says.
Result goes to open_clean.json, beside open.json, which is not changed. Then list D, the ranking with and without water, length x cars, length x log cars, busiest and the old model are read on both keys, with the water's gain per report. It counts as looks 27 (old key again, same numbers) and 28.
No weight, no rule and no verdict changes by it. What was chosen on the open key (the page's rules 1 to 4 in rules/closed.md, the river swap) keeps its verdict and gets the corrected numbers beside it.

## Result, 31 Dec 19:30Z (results/open_look.json, results/when_test_clean.json; readers in open_read/)
The two readers agree on water or not for 56 of 58 official reports and on the kind of place for all 58. 19 of the 58 say nothing of water on a public road (wind, trees, snow, sleet, crashes without a named road) and are gone. 12 were pinned more than 150 m from the crossing that their text names, five of them 3 to 21 km away, and are moved. 14 name a long road and nothing more and count only against similar roads. Left: 53 places in 33 storms (90 in 39 before).
Top 3 %, all roads / similar traffic / by length, old key and new key:
ranking with water 39 / 28 / 22 and 38 / 34 / 19; ranking with the ten-year water (list D) 34 / 29 / 18 and 38 / 38 / 17; without water 37 / 24 / 20 and 30 / 32 / 11; length x cars 33 / 22 / 13 and 21 / 26 / 4; length x log cars 37 / 16 / 14 and 23 / 19 / 6; busiest roads 34 / 7 / 13 and 17 / 9 / 4; longest 24 / 19 / 10 and 25 / 21 / 4; old model 18 / 14 / 10 and 16 / 14 / 8; chance 3 and 8.
[Withdrawn 19:55Z, see 'Who reports, and where': the two sentences that stood here said that the traffic lists had lived from wrong pins, and gave the ranking a lead of 17 over length x cars. The lead is real on this key but comes from who is in it.] The ranking against the BEST list without water (longest roads now): +13 (0 to +27): in front, not settled. The gain by water per report: -0.02 before, +0.10 now (-0.07 to +0.30): still not shown on these storms.
WHEN on the new key: model water 56.1, heaviest 24 hours 56.0: level, as before.
Red on the page (rules/closed.md) on the new key: 39 of 194 reported places in 35 storms, 4 of 53 in the smaller ones; rule 3 finds 39 where the list alone, cut to the same number, finds 32. The verdicts on the rules don't change.
What it says of the sealed look: the clean sealed key (48 against 39 for length x cars) went through two readers and does not carry this fault, except perhaps at 'exact' points that lie far from the crossing in their text; that was not checked, because the key stays closed. The old sealed key of 123 places (36.6 against 35.8 for length x cars, 26.8 for the old model) was never read this way and may carry it. The 38 frozen storms get the same reading, blind, before they are ever scored.
These storms were read 29 times by now and helped choose what is in the ranking. It is a correction of the ruler, not a new proof.

## Who reports, and where (31 Dec 19:55Z, found by the hourly check, counted again here: checks/open_mix.py, results/open_mix.json)
The key that was read again holds 15 official places and 38 from the city app, and 35 of those 38 are in two cities, Fitchburg 19 and Worcester 16. Hits in the top 3 % of all roads:
official 15: ranking 9 (with either water), without water 6, length x cars 10, busiest 8, length x log cars 8, chance 2.
city app 38: ranking 11, without water 10, longest 9, length x log cars 4, length x cars 1, busiest 1, chance 2.
So the lead of the ranking over length x cars sits wholly in the city-app places. People report small streets in two cities; officials report main roads. On the official places the traffic list is level or ahead (-7 of 100, -33 to +21).
With the top 3 % taken inside each town, so that choosing the two cities wins nothing: ranking 18 to 19 of 53, length x log cars 18, without water 16, longest 16, length x cars 13, old model 9, chance 4. Ranking minus length x cars +9 (-4 to +23), minus length x log cars 0 (-14 to +13).
What the old key lost and length x cars had found, 18 hits: 7 crash reports, 4 real floods on long roads that can't be pinned, 7 wind, snow or second copies of a place, some badly pinned. Crash reports follow cars. So the reading made the key better, but it did not show that the traffic list is weak.
Verdict: on the open storms the ranking and the best simple list are LEVEL. The sealed look of this morning (69 places, all from official or written reports) stays the only untouched one: 48 against 39, in front and not settled. [21:20Z: not the only comparison there is; see 'All official reports side by side'.]

## For the 38 frozen storms and any new key (written before any of them is read or scored)
1. Same reading: two blind readers, text only, crossings where the text says, an exact point over 500 m from its crossing moves.
2. Crash reports. The old catalogue took them because the crash form says that the road surface had standing or moving water. That says nothing of depth and follows cars. They are no part of the key; they are counted apart, as their own group.
3. Every table is printed four ways: all; official and written reports; city-app reports; top 3 % inside each town. A list is called better only if it is ahead in all four and the range of 'all' is above 0.
4. One flooded stretch in one storm is one place. The same place in several storms is also shown once, by the mean of its storms.
5. Beside length x cars stand length x log cars and longest roads; the ranking is compared with the best of them.

## All official reports side by side (31 Dec 21:20Z, asked by the hourly check; checks/official_pool.py, results/official_pool.json; look 4 at 'more', 31 at the open places)
Three keys with no storm in common: truth/more.json (53 points and short streets, 29 storms), the official places of open_clean (15), the sealed look (69, from its published table, not opened). Hits in the top 3 %, all roads / similar traffic / by length. The final weights saw the reports of more.json, so there the ranking is read with weights from the two building storms alone.
ranking (ten-year water): 29 / 23 / 18, 9 / 7 / 6, 33 / 22 / 22; together 71 / 52 / 46 of 137
the same without water: 18 / 10 / 8, 6 / 4 / 2, 29 / 14 / 14; together 53 / 28 / 24
length x cars: 29 / 14 / 4, 10 / 4 / 2, 27 / 15 / 4; together 66 / 33 / 10
length x log cars 55 / 20 / 18, busiest 46 / 15 / 10, longest 40 / 21 / 7, chance 18 / 17 / 18.
Paired range on the two keys that can be opened (68 places, 43 storms): ranking minus length x cars -1.5 of 100 on all roads (-13 to +10), +18 among roads of similar traffic (+2 to +33), +27 by length (+14 to +39); ranking minus the same without water +21 (+10 to +32), +24, +21.
In plain words: if every road counts as one, the ranking finds no more official floods than a list of long busy roads. Among roads that carry about the same cars it finds clearly more, and it does so because of the water. So the water knows something that traffic does not; and length and traffic know who gets reported.
Limits: drains and heaviest hour were chosen partly on more.json; the open and more places were read before; the sealed share has no paired range here.

## The 38 frozen storms: what they can answer (written 21:25Z, nothing of them read; replaces point 3 above for them)
By the spread seen so far a lead over a list needs about 260 places to be settled if it is 10 points; the 38 storms may give 20 to 60. So:
a. One main question: does the water help? Gain in log chance per report, ranking against the same without water, 95 % range with storms drawn again above 0. The lead over the best simple list is shown and decides nothing.
b. A group with under 10 places is shown and does not count.
c. After the blind reading a script prints the number of places, and nothing else. Under 70 places nothing is scored: new storms from 1 January 2027 on are added, read by the same rule, until there are 70.
d. All roads, similar traffic and by length are always printed together, with length x cars, length x log cars, longest and busiest beside.
