# The new flood model

Built beside the old one (`proto/`, `sim/`, `docs/`), which stays as it is until this one beats it on the same storms.

| File | What it does |
|---|---|
| `contract.yaml` | The only names pieces may share, with units and allowed range |
| `core.py` | Runs pieces in order, checks names and ranges, keeps results so nothing is computed twice |
| `score.py` | Scores any model on the same storms: helped, hurt or can't tell |
| `pieces/` | One file for each part: rain, ground, terrain, drains, water, roads, rank |
| `experiments/` | `base.yaml` is the best model so far; every other file changes one thing in it |
| `truth/` | Where water was reported on roads. `held23` is sealed; every opening is written to `openings.csv` |
| `baselines/` | The old model, the simple map and traffic, as numbers to beat |
| `tests/` | Answers we already know |

## Add a piece
1. Write a function in its file under `pieces/`, with `@piece(name, needs=[...], gives=[...])` above it.
2. Copy a file in `experiments/`, and change one word.
3. `python -m flood.run experiments/yours.yaml`

Nothing else changes. If a step needs a change in `core.py`, the design has failed: say so.

## Score
`python -m flood.score old_model open` prints the headline (top 3 % of all roads) and the traffic-fair score (top 3 % among roads with similar traffic).
Busy roads are reported more, so a plain list of busy roads scores 34 % on the headline and 6 % (blind chance) on the fair score. A gain must show on both.
