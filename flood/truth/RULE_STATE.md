# MassDOT's own list of places that flood again and again: rule written 26 Dec 19:53Z, before any model is read on it
proto/data/massdot_repeat_flood_d3.csv: 38 places in District 3 that the department itself wrote down, no dates. The old project kept it apart and never scored the whole list. It is the list of the people this model is for. No model here was built on it.

## Placing
A place = the pieces of the named road within 150 m of its pin (names as in RULE_PLANS.md, both names of a numbered road). If no named piece lies within 150 m, the nearest piece within 60 m and its road; if none, the place is left out and named. Two places that share a piece are one.
Places already on the open or the sealed half of the towns' lists stay in, and are counted and shown.

## Question
The department mostly lists its own, busy roads, so busy lists would win here for the wrong reason. So no ranking of all roads decides. Each place is compared with 400 stand-ins drawn over the whole district: a piece with traffic and length like the place's nearest piece (both within the closest tenth of all roads, by rank), widened to its own road within 150 m in the same way. The reading of a place is the largest of its pieces, for places and stand-ins alike.
Measure: the share of stand-ins that the place beats, ties counted half (0.50 = chance).
Storm: the same 10-year storm as for the towns (results/second_land, all the land). Shown for BOTH (each piece the better of its two places in the new and the old model; decides, as before), new, old, simple map, and as checks of the matching cars and length, which must come out near 0.50.
The water knows something here if the mean share of BOTH is above 0.50 with its range (places drawn by town, 10,000 times, 95 %) above 0.50. One look. Whatever comes out is written down, and nothing is tuned on it.
38 places can only show a big effect: a mean of about 0.60 or more.

Changed 19:54Z, after a trial with random numbers in place of the models and before any model was read: the random numbers came out at 0.60, because a place near a crossing has more pieces than its stand-ins and the largest of more pieces is larger. So a stand-in now takes as many pieces as its place (the nearest ones of its own road, around a random point of it). The marks EB, WB, SB and MM are taken off the names before matching.
Second change, 19:55Z, again on random numbers only: the pieces of a stand-in together must be as long as those of the place (within a quarter), because the check on length read 0.61. Where fewer than 100 stand-ins are found the tenth is widened, at most four times. (The simple map, a list without rain, was seen in that trial: 0.60, 0.49 to 0.71. It does not decide.)
Tried on 12 sets of random numbers: mean 0.51, none passes. 36 places in 20 towns, none lost; one is also on the open half of the towns' lists, one on the sealed half. Length check 0.57 (0.50 to 0.64): the places' roads stay a little longer than their stand-ins', a small head start for every water model. Now the one look.

## The look, 26 Dec 19:56Z: THE WATER KNOWS SOMETHING HERE (by the rule above, one look)
| List | Beats this share of stand-ins with the same traffic and length | Range | Places in the top tenth |
|---|---|---|---|
| BOTH, new and old model together (decides) | 0.649 | 0.540 to 0.758 | 28 % |
| New model | 0.652 | 0.552 to 0.747 | 25 % |
| Old model | 0.606 | 0.492 to 0.719 | 25 % |
| Simple map (no rain, no moving water) | 0.519 | 0.433 to 0.605 | 11 % |
| Check: cars / length | 0.460 / 0.567 | | 8 % / 14 % |
Chance is 0.50 and 10 %. This is the first list on which the water passes a rule written before, with cars and length held equal.
Checked afterwards, because length read above 0.50: against only the 50 next longer and 50 next shorter stand-ins BOTH reads 0.640 (0.535 to 0.747) and the new model 0.648 (0.549 to 0.741). So length does not explain it.
What it does not say: new against old is not settled (0.046 apart, ranges overlap); 36 places with no dates say WHERE, not WHEN; eight places lie under 0.40 (Blackstone Main St, Holden Chapel St, Worcester South St, Natick Oak St, Wayland Rte 20 at 27, Pepperell Rte 119, Uxbridge Mill St, Natick Rte 30 the clearest). Those are a list to learn from only after a second list exists to check on, because looking into them uses this one up.
It fits the towns' lists: there the scores at the top rose too, the gain over all spots did not pass.
