"""The runs that the new key needs: for every storm the basins that hold a place, and all above them (RULE_MORE.md). -> flood/experiments/more_a.json (no flood-control dam above) and more_b.json (with one); and into more.json the roads that are ranked in every storm.
python -m flood.truth.more_list"""
import json
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely.geometry import Point, shape
from flood import places

HERE = Path(__file__).parent; LEFT = {'010700061206': 'the Merrimack itself, 53 basins above it, most of them in New Hampshire without ground'}; BIG = 14


def main():
    J = json.loads((HERE / 'more.json').read_text()); where = {int(i): b for b in places.names() for i in places.place(b)[1]}; D = json.loads((places.ROOT / 'flood/data/flood_dams.json').read_text()); jobs = {}
    ll = Transformer.from_crs(26919, 4326, always_xy=True).transform; dams = {b for b in places.names() for d in D['dams'] if shape(places.place(b)[0]).contains(Point(ll(*d['foot'])))}; print('basins with a dam', dams)
    for s, X in J['storms'].items():
        sites = X['sites'] if isinstance(X, dict) else X; want = sorted({where[i] for x in sites for i in x['roads'] if i in where} - set(LEFT)); all_ = places.order(want); J['storms'][s] = dict(roads=sorted({int(i) for b in all_ for i in places.place(b)[1]}), sites=sites); left = set(want)
        for t in sorted(want, key=lambda b: -len(places.order([b]))):
            if t in left: own = left & set(places.order([t])); left -= own; jobs.setdefault(t, []).append(s)
    out = {'a': [], 'b': []}
    for t, S in sorted(jobs.items()):
        o = places.order([t]); many = max(1, BIG // len(o)); all_wanted = [t]
        for k in range(0, len(S), many): out['b' if dams & set(o) else 'a'].append([all_wanted, S[k:k + many]])
    for k, v in out.items(): (places.ROOT / f'flood/experiments/more_{k}.json').write_text(json.dumps(dict(experiment='experiments/edges.yaml', apart=True, jobs=v))); print(k, len(v), 'jobs', sum(len(places.order(w)) * len(s) for w, s in v), 'basin runs')
    (HERE / 'more.json').write_text(json.dumps(J, separators=(',', ':'), default=int)); print(len(J['storms']), 'storms; roads ranked', int(np.median([len(x['roads']) for x in J['storms'].values()])), 'in the middle storm')


if __name__ == '__main__': main()
