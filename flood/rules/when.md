# When: does the model know which storm floods a road?

Written 31 Dec 2026, 11:52Z, before anything below was computed.

The sealed look said: the storm's own water ranks the roads no better than the fixed water of a ten-year storm. That look compares roads within a storm. This is the other question, asked directly: the same road, storm against storm.

## The score
For every placed report of the 39 open storms (90 places) and of the two building storms: the share of the other storms in which that road held less water than in the storm that flooded it (ties count half). 50 of 100 is a coin. It needs no other road, so length and traffic can't help. The storms all brought heavy rain somewhere, so 100 is out of reach.
The same score for three lists that need no model: the heaviest hour of rain at the road, the heaviest 24 hours, and the whole storm's rain.

## Marks
1. The model knows WHEN if its score is above the best of the three rain lists, and the 95 % range of the difference (whole storms drawn again) is above 0.
2. Level with rain: the difference lies within 3 points and its range holds 0. Then the page may use the model for where and the rain for when, and says so.
3. Worse: the model hides what the rain alone would tell.

## What is tried against it
The water that the model puts on a road in ordinary rain (rules/closed.md) says nothing about a storm. So: points that hold 15 cm or more in ordinary rain are left out, and the road's water is what the other points hold. Same score, same marks. It is computed once, with the ordinary rain as it was run, no number is chosen by the result. The open reports have been read 23 times before; this counts as looks 24 and 25 and proves nothing by itself: what passes goes into the next sealed test.

## Result, 31 Dec 11:58Z (look 24)
A first run gave the model 80 of 100 and was wrong: each storm was computed only where its rain or its reports were, and a road that was not computed counted as dry. Now a storm is a comparison for a road only if the road was computed in it, for every list alike (18 other storms in the middle).
Open storms, 89 places: model water 57.8, whole storm's rain 56.3, heaviest 24 hours 56.0, heaviest hour 51.3. Model minus the best rain list +1.5 (-9.4 to +11.9). Mark 2: LEVEL WITH RAIN. Both are close to a coin. The two building storms: 96.6 against 99.8, both storms far above the others in everything.
So for WHEN, the model adds nothing to the rain yet, as the sealed look said. The try without ordinary water follows once that run is in.
