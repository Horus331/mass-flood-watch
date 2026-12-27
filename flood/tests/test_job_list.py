"""Jobs for the storms of a key: every basin of every storm is run once, with all above it."""
import json
from flood import core, places
from flood.prep import job_list


def test_every_basin_of_every_storm_once():
    b = sorted(places._basins()); storms = {'one': (b[:9], 48), 'two': (b[3:12], 60), 'three': (b[:9], 36)}; J = job_list.jobs(storms, 300); runs = [(p, s) for w, S in J for p in w for s in S]
    assert len(runs) == len(set(runs)) and set(runs) == {(p, s) for s, (w, _) in storms.items() for p in places.order(w)}
    assert all(set(places.order(w)) == set(w) for w, _ in J)


def test_the_sealed_list_holds_what_the_key_needs():
    J = json.loads((core.HERE / 'experiments/sealed_runs.json').read_text())['jobs']; assert len({s for _, S in J for s in S}) == 23 and sum(len(w) * len(S) for w, S in J) == 314
