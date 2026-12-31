# When the page may call a road closed

Written 31 Dec 2026, 10:41Z, before the run of ordinary rain exists and before any count with these rules.

Why: on 31 Dec Mo looked at the new map and said that the places it marks as closed make no sense. He is right. December 28 brought 67 mm in a day, a rain that comes about once a year. No such day closes 804 roads. Quinsigamond Avenue, Lamartine Street and Shrewsbury Street in Worcester are closed on the page before the storm has begun.

## Rule 1: ordinary rain (one rule for all 77 towns)
The model is run once with ordinary rain: 25 mm in 6 hours, the same everywhere, average soil, average rivers (prep/ordinary_storm.py). It falls several times a year, and roads don't close in it. So where the model puts 15 cm or more on a road in this rain, at any hour, the fault is the model's: a brook that really runs in a tunnel, a hollow whose drain is not known, a bridge that is missing from the ground, a road drawn in a river, water left from before.
- A piece of road counts as closed in a storm only where it is 30 cm deep over 6 m or more and stays under 15 cm in ordinary rain.
- A road whose deep pieces all fail this is 'not sure': drawn thin and gray, never counted, never in the list.
- The blue water of the page is drawn against the same measure: what stands there in ordinary rain is pale, like a pond.

## Rule 2: after the rain
Street drains empty a street within hours; the model lets low streets drain at a fixed small rate and has no drain in many hollows. So its hours of opening are not believed away from rivers: a piece that is not joined to a river counts as closed at most until 6 hours after the last hour with 1 mm or more. Beside rivers the hours stay as computed.

## Marks
1. Real floods must not vanish. September 2023 (Leominster) and the open storms with road reports: of the reported roads that the model closes, at most one in five may turn 'not sure'.
2. The rule must hit false closings, not all closings alike: the share that turns 'not sure' among closed roads without a report must be at least twice that among closed roads with one.
3. The biggest twenty closures left on December 28 are looked at by hand. If more than five of the twenty can't be true, the rule is not enough, and the page says so until the next one.

The sealed storms, their frozen ranking and the look of 5 to 7 January don't use any of this. It is a rule of the page.

## Added 31 Dec, 11:27Z, before the ordinary rain was read: footpaths are no roads
34 of the first 150 closed "roads" of December 28 are rail trails, towpaths and footpaths (data/footpaths.json, 672 pieces, already left out of the sealed scores). No car closes there. They leave the lists, the counts and the red; the map draws them as thin lines.
