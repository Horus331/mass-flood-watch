"""Writes web/data/results.json from the numbers of the road test (flood/checks/road_test.py, third argument), so nothing is typed by hand.
python -m web.results <json of the road test> [--note "text beside the new model"]"""
import argparse, datetime as dt, json
from pathlib import Path
from flood import score as F

A = argparse.ArgumentParser(); A.add_argument('file'); A.add_argument('--note', default='rain, soil, drains, culverts and moving water'); a = A.parse_args(); D = json.loads(Path(a.file).read_text()); t = F.truth('open')
NAMES = [('new model', 'New model', a.note), ('old model', 'Old model', 'the one on the current site'), ('length_traffic', 'Long and busy roads', 'length times cars, knows nothing about water'), ('length', 'Longest roads', 'knows nothing about water'), ('traffic', 'Busiest roads', 'knows nothing about water')]
K = dict(headline='all roads', fair='similar traffic', length='by length'); M = [dict(name=n, note=o, **{k: round(D['scores'][m][v][0]) for k, v in K.items()}, **({'new': 1} if m == 'new model' else {})) for m, n, o in NAMES]
M.append(dict(name='Blind chance', note='roads picked at random', **{k: round(D['chance'][v]) for k, v in K.items()})); out = dict(made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), sites=sum(len(X['sites']) for X in t['storms'].values()), storms=len(t['storms']), models=M)
W = json.loads((Path(__file__).parents[1] / 'flood/results/state_list.json').read_text()); R = [('new model', 'New model', a.note), ('old model', 'Old model', 'the one on the current site'), ('both', 'Both together', 'each road takes the better of its two places'), ('simple map', 'Simple flood map', 'low ground, knows nothing about rain')]
out['own'] = dict(places=W['places'], towns=W['towns'], rows=[dict(name=n, note=o, **dict(zip(('beats', 'low', 'high'), map(round, W['beats'][k]))), **({'new': 1} if k == 'new model' else {})) for k, n, o in R])
(Path(__file__).parent / 'data/results.json').write_text(json.dumps(out, indent=0)); print(json.dumps(out)[:600])
