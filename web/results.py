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
ROOT = Path(__file__).parents[1]; L, O = (json.loads((ROOT / f'flood/results/{n}.json').read_text()) for n in ('more_look', 'more_old')); span = lambda v: dict(beats=round(100 * v['mean']), low=round(100 * min(v['spot'][0], v['storm'][0])), high=round(100 * max(v['spot'][1], v['storm'][1])))
out['seen'] = dict(places=125, storms=51, old_places=O['places'], rows=[dict(name='New model', note='the water of each storm itself', new=1, **span(L['water'])), dict(name='New model, one fixed storm', note='the same 10-year storm every time', **span(L['new model, 10-year storm'])), dict(name='Old model, one fixed storm', note='the same 10-year storm every time, on the places it covers', **span(O['old'])), dict(name='Simple flood map', note='low ground, knows nothing about rain', **span(L['simple map']))],
    top=[dict(name=n, **dict(zip(('headline', 'fair', 'length'), map(round, L['list: ' + k])))) for n, k in (('Length and traffic, with water', 'FACTS + NEW'), ('Length and traffic only', 'FACTS'), ('Length times cars', 'length x cars'), ('Busiest roads', 'busiest roads'))])
(Path(__file__).parent / 'data/results.json').write_text(json.dumps(out, indent=0)); print(len(json.dumps(out)), 'characters')
