# The new flood model

Built beside the old one (`proto/`, `sim/`, `docs/`), which stays as it is until this one beats it on the same storms.

| File | What it does |
|---|---|
| `contract.yaml` | The only names pieces may share, with units and allowed range |
| `core.py` | Runs pieces in order, checks names and ranges. What does not depend on the storm is worked out once |
| `run.py`, `places.py` | Runs one experiment in one small river basin. `python -m flood.run experiments/base.yaml` lists the basins |
| `score.py` | Scores any model on the same storms: helped, hurt or can't tell |
| `rank.py` | Turns water into a list of roads, together with plain facts: length, cars, drains, heaviest hour. A new fact is one function |
| `pieces/` | `steps.py` holds the ten steps; the other files hold the methods they use |
| `experiments/` | Every file changes one thing in another. `rivers.yaml` is the first version, frozen; `edges.yaml` is the second version so far; `base.yaml` is where they start from |
| `truth/` | Where water was reported on roads. `held23` is sealed; every opening is written to `openings.csv` |
| `baselines/` | The old model, the simple map and traffic, as numbers to beat |
| `rules/` | For each part: pass marks written before the run, then the result, passed or not |
| `checks/` | Each part against real measurements |
| `catalog.yaml` | All 99 datasets we hold: used, a check, next, or left out and why |
| `prep/`, `jobs/`, `data/` | Making the data files, big runs on other machines, and the small files the model reads |
| `tests/` | Answers we already know |

## Add a piece
1. Write a function in its file under `pieces/`, with `@piece(name, needs=[...], gives=[...])` above it.
2. Copy a file in `experiments/`, and change one word.
3. `python -m flood.run experiments/yours.yaml --place 010700040204 --storms sep2023`

## Add a fact to the ranking
Write a function in `rank.py` with `@fact("name")` above it: storm in, one number per road out. `python -m flood.checks.facts` fits it on one set of storms, reads it on the other, and says whether it goes in.

Nothing else changes. If a step needs a change in `core.py`, the design has failed: say so.

## Score
`python -m flood.score old_model open` prints three scores: top 3 % of all roads, top 3 % among roads with similar traffic, and top 3 % of the road length.
Busy roads are reported more, so a plain list of busy roads scores 34 % on the headline and 6 % (blind chance) on the fair score. A gain must show on the two fair ones.
