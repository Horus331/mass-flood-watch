"""New model against old on the new key, both read in their own 10-year storm (rules/second.md, look 2). python -m flood.checks.more_old <folder,folder>"""
import json, sys, numpy as np
from flood import score as F
from flood.checks import more_look as m
from flood.checks.flow_score import by_road
from flood.checks.plans_test import old


def main(folders):
    N = {}
    for f in folders.split(','):
        for r, v in by_road(f)['design10'].items(): N[r] = N.get(r, 0.) + v
    O = old(); key = json.loads(m.KEY.read_text()); st = key['storms']; B = {tuple(json.loads(f.read_text())['box']) for f in m.ROOT.glob('docs/proto/design/design_v*/des*_10yr_*/flood_meta.json')}; mid = np.array([p[len(p) // 2] for p in m.network()[1]]); seen = np.any([(mid[:, 0] >= a) & (mid[:, 0] <= c) & (mid[:, 1] >= b) & (mid[:, 1] <= d) for a, b, c, d in B], 0); ok = seen & np.array([i in N for i in range(m.N)]); part = 1 - ok.mean(); print(f'roads the old run does not cover: {100 * part:.0f} %')
    for X in st.values(): X['roads'] = [r for r in X['roads'] if ok[r]]; X['sites'] = [x for x in X['sites'] if all(ok[r] for r in x['roads'])]
    st = key['storms'] = {s: X for s, X in st.items() if X['sites']}; S = m.ready(st); print('look number', F.look('new against old, 10-year storm', key), 'at this key'); full = lambda x: np.array([x.get(i, 0.) for i in range(m.N)]); W = {'new': full(N), 'old': full(O)}
    for X in st.values(): p = np.array(X['roads']); X['two'] = np.zeros(m.N); X['two'][p] = np.maximum(m.share(W['new'][p]), m.share(W['old'][p]))
    v = {k: m.beats(S, {s: w for s in st}) for k, w in W.items()}; v['both'] = m.beats(S, {s: X['two'] for s, X in st.items()}); out = {k: m.tell(k + ' model' if k != 'both' else 'both together', x, S) for k, x in v.items()}; out['new minus old'] = m.tell('new minus old', v['new'] - v['old'], S, zero=0.); d = out['new minus old']
    print('NEW BETTER' if d['yes'] else 'OLD BETTER' if max(d['spot'][1], d['storm'][1]) < 0 else 'NOT SETTLED'); m.tell('both minus new', v['both'] - v['new'], S, zero=0.); json.dump(dict(out, places=len(S)), open(m.ROOT / 'flood/results/more_old.json', 'w'), indent=0)


if __name__ == '__main__': main(sys.argv[1])
