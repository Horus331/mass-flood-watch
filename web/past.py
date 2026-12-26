"""Writes web/data/past.json: for each past storm, the reported spots and whether the model had them in its top 3 % of roads.
python -m web.past <results folder, or old_model> [--trial "text shown on top"]"""
import argparse, json
from pathlib import Path
import numpy as np
from flood import places, score as F
from flood.checks.flow_score import load

A = argparse.ArgumentParser(); A.add_argument('model'); A.add_argument('--trial', default=''); a = A.parse_args(); t = F.truth('open'); M = load(a.model, t) if Path(a.model).is_dir() else F.load_model(a.model, t)
P = dict(json.loads((places.ROOT / 'docs/graph_segments.json').read_text())['props'], road=places.road_names()); out = []
for s, X in t['storms'].items():
    z = np.load(places.ROOT / f'flood/data/storms/{s}.npz'); h = F.hits(M[s], X); spots = []
    for x, y in zip(X['sites'], h): r = next((r for r in x['roads'] if P['road'][r]), x['roads'][0]); spots.append(dict(road=P['road'][r] or 'Unnamed road', town=P['town'][r], hit=round(float(y), 1)))
    out.append(dict(id=s, start=str(np.datetime64(str(z['t0'])) + np.timedelta64(int(z['lead']), 'h')) + 'Z', rain_mm=round(float(z['rain'].sum(0).mean() / 100)), roads=len(X['roads']), top=round(F.SHARE * len(X['roads'])), spots=spots))
out.sort(key=lambda x: x['start'], reverse=True); W = Path(__file__).parent / 'data'; W.mkdir(exist_ok=True); (W / 'past.json').write_text(json.dumps(dict(trial=a.trial, storms=out), separators=(',', ':')))
n = [p['hit'] for s in out for p in s['spots']]; print(len(out), 'storms,', len(n), 'spots,', round(sum(n), 1), 'caught,', (W / 'past.json').stat().st_size // 1000, 'kB')
