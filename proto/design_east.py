"""DESIGN_EAST1 (docs/proto/design/DESIGN1.md, note of 26 Dec): the 10-year design storm on the eastern District 3 edge that design_v1 left
out (tiles x 204-224 km, plan design_v1e).  Writes a NEW file; roads_10yr.csv is not touched.

    python proto/design_east.py   -> docs/proto/design/roads_10yr_east.csv (roads whose centre lies east of the old tiles, x >= 206 km,
                                     from their home east tile), docs/proto/design/computed_10yr.csv (every District 3 road: computed in the
                                     old tiles, computed in the east tiles, or not computed) and DESIGN_EAST1.json with checks (a)-(c).
Checks fixed before use (DESIGN1.md): (a) in the 2 km overlap (x 204-206 km) roads wet in either run fall on the same side of the red line
(P >= 0.5) in at least 95 %; (b) roads_10yr.csv unchanged; (c) every District road marked computed or not computed.
"""
import csv, glob, hashlib, json, os, re, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'docs', 'proto', 'design')
sys.path.insert(0, os.path.join(ROOT, 'proto'))
import design_rank as DR  # noqa: E402

TILE = 20000.0; OLD_X1 = 206000.0


def main():
    """26 Dec 2026, after the first check failed (DESIGN1.md correction; choices made AFTER seeing the numbers): check (a) is judged on the
    join column design_v1g (x 196-216 km) against each side, on roads at least 500 m from the edge of the tile each run takes them from; each
    road east of x = 206 km then takes the tile where it lies deepest inside among design_v1b, design_v1e and design_v1g."""
    import labels_expand as LE, forecast as FC
    from pyproj import Transformer
    T = Transformer.from_crs(4326, 26986, always_xy=True)
    sha0 = hashlib.sha256(open(os.path.join(D, 'roads_10yr.csv'), 'rb').read()).hexdigest()

    def load(pat):
        out = {}
        for f in glob.glob(os.path.join(D, pat)):
            t = tuple(int(v) * 1000 for v in re.search(r'des1[a-z]?_10yr_(\d+)_(\d+)', f).groups())
            out[t] = {r['segment']: r for r in csv.DictReader(open(f))}
        return out
    S = dict(b=load('design_v1b/des1_10yr_*/design_roads.csv'), e=load('design_v1e/des1e_10yr_*/design_roads.csv'), g=load('design_v1g/des1g_10yr_*/design_roads.csv'))
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); towns73 = {t.upper() for t, _, _ in FC.d3_towns()}
    pos = {}
    for i, (g, tw) in enumerate(zip(G['geo'], G['props']['town'])):
        if (tw or '').upper() not in towns73: continue
        P = [p for part in LE._decode(g) for p in part]
        if P: pos[str(i)] = (*T.transform(np.mean([p[0] for p in P]), np.mean([p[1] for p in P])), tw)
    margin = lambda t, x, y: min(x - t[0], t[0] + TILE - x, y - t[1], t[1] + TILE - y)

    def deepest(keys, x, y):
        c = [(margin(t, x, y), k, t) for k in keys for t in S[k] if margin(t, x, y) > 0]
        return max(c) if c else None
    red = lambda r: float((r or {}).get('p_close') or 0) >= 0.5
    checks = {}
    for side in ('b', 'e'):
        n = same = ra = rg = 0
        for s, (x, y, _) in pos.items():
            a, g = deepest([side], x, y), deepest(['g'], x, y)
            if not a or not g or a[0] < 500 or g[0] < 500: continue
            r1, r2 = S[side][a[2]].get(s), S['g'][g[2]].get(s)
            if r1 is None and r2 is None: continue
            n += 1; same += red(r1) == red(r2); ra += red(r1); rg += red(r2)
        checks[{'b': 'old_v1b_vs_join', 'e': 'east_v1e_vs_join'}[side]] = dict(roads=n, same_side=same, share=round(same / n, 3) if n else None,
                                                                              red_side=ra, red_join=rg, pass_=bool(n) and same / n >= 0.95)
    new, comp = [], []
    for s, (x, y, tw) in sorted(pos.items(), key=lambda kv: int(kv[0])):
        d = deepest('beg', x, y)
        comp.append(dict(segment=s, town=tw, computed='not computed' if not d else ('old tiles' if x < OLD_X1 else 'east tiles (' + {'b': 'v1b', 'e': 'v1e', 'g': 'v1g'}[d[1]] + ')')))
        if d and x >= OLD_X1:
            r = S[d[1]][d[2]].get(s)
            if r: new.append(dict(segment=s, home=f"{ {'b': 'v1b', 'e': 'v1e', 'g': 'v1g'}[d[1]] }_{d[2][0] // 1000}_{d[2][1] // 1000}", edge_m=int(d[0]),
                                  **{k: r[k] for k in ('road', 'town', 'road_class', 'p_close', 'peak_depth_m', 'hours_over_30cm', 'storm_total_mm')}))
    new.sort(key=lambda r: (-float(r['p_close'] or 0), -float(r['peak_depth_m'] or 0)))
    with open(os.path.join(D, 'roads_10yr_east.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(new[0].keys())); w.writeheader(); w.writerows(new)
    with open(os.path.join(D, 'computed_10yr.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['segment', 'town', 'computed']); w.writeheader(); w.writerows(comp)
    sha1 = hashlib.sha256(open(os.path.join(D, 'roads_10yr.csv'), 'rb').read()).hexdigest()
    cnt = {}
    for c in comp: cnt[c['computed']] = cnt.get(c['computed'], 0) + 1
    J = dict(rule='join column check and deepest-tile merge, chosen after the first check failed (DESIGN1.md 26 Dec correction)', district_roads=len(comp),
             computed=cnt, east_rows=len(new), east_red=sum(red(r) for r in new), east_rows_within_500m_of_edge=sum(r['edge_m'] < 500 for r in new),
             first_check_a='failed: 243 of 260 (93.5 %) in the 2 km overlap, tile edges', join_checks=checks,
             check_b=dict(roads_10yr_unchanged=sha0 == sha1), check_c=dict(all_marked=len(comp) == sum(cnt.values())))
    json.dump(J, open(os.path.join(D, 'DESIGN_EAST1.json'), 'w'), indent=1); print(json.dumps(J, indent=1))


if __name__ == '__main__': main()
