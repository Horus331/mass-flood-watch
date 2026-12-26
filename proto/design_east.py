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
    sha0 = hashlib.sha256(open(os.path.join(D, 'roads_10yr.csv'), 'rb').read()).hexdigest()
    E = sorted(glob.glob(os.path.join(D, os.environ.get('EAST_SET', 'design_v1f'), 'des1*_10yr_*', 'design_roads.csv')))
    tiles = [tuple(int(v) * 1000 for v in re.search(r'des1[ef]_10yr_(\d+)_(\d+)', f).groups()) for f in E]
    src = 'design_v1b' if glob.glob(os.path.join(D, 'design_v1b', 'des1_10yr_*', 'design_roads.csv')) else 'design_v1'
    O = sorted(glob.glob(os.path.join(D, src, 'des1_10yr_*', 'design_roads.csv'))); otiles = [DR.tile_xy(f) for f in O]
    old = {r['segment']: r for r in csv.DictReader(open(os.path.join(D, 'roads_10yr.csv')))}
    # every District road with its centre, from the network (73 District towns of the outlook)
    import labels_expand as LE
    from pyproj import Transformer
    T = Transformer.from_crs(4326, 26986, always_xy=True)
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    towns73 = {t.upper() for t, _, _ in __import__('forecast').d3_towns()}
    seg = {}
    for i, (g, tw) in enumerate(zip(G['geo'], G['props']['town'])):
        if (tw or '').upper() not in towns73: continue
        P = [p for part in LE._decode(g) for p in part]
        if not P: continue
        x, y = T.transform(np.mean([p[0] for p in P]), np.mean([p[1] for p in P])); seg[str(i)] = (float(x), float(y), tw)
    inbox = lambda x, y, ts: any(t[0] <= x < t[0] + TILE and t[1] <= y < t[1] + TILE for t in ts)
    east_rows = {}
    for f, t in zip(E, tiles):
        for r in csv.DictReader(open(f)):
            s = r['segment']
            if s not in seg: continue
            x, y, _ = seg[s]
            m = min(x - t[0], t[0] + TILE - x, y - t[1], t[1] + TILE - y)
            if s not in east_rows or m > east_rows[s][0]: east_rows[s] = (m, r, t)
    # (a) overlap x 204-206 km: wet (listed) in either run -> same side of P >= 0.5
    ov = [s for s, (x, y, _) in seg.items() if 204000 <= x < OLD_X1 and inbox(x, y, tiles) and inbox(x, y, otiles)]
    wet = [s for s in ov if s in old or s in east_rows]
    same = sum((float((old.get(s) or {}).get('p_close') or 0) >= 0.5) == (float((east_rows.get(s, (0, {}))[1]).get('p_close') or 0) >= 0.5) for s in wet)
    # new file: roads whose centre is east of the old tiles
    new = [dict(segment=s, home_tile=f'{t[0] // 1000}_{t[1] // 1000}', **{k: r[k] for k in ('road', 'town', 'road_class', 'p_close', 'peak_depth_m', 'hours_over_30cm', 'storm_total_mm')})
           for s, (m, r, t) in east_rows.items() if seg[s][0] >= OLD_X1]
    new.sort(key=lambda r: (-float(r['p_close'] or 0), -float(r['peak_depth_m'] or 0)))
    with open(os.path.join(D, 'roads_10yr_east.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['segment', 'home_tile', 'road', 'town', 'road_class', 'p_close', 'peak_depth_m', 'hours_over_30cm', 'storm_total_mm']); w.writeheader(); w.writerows(new)
    comp = []
    for s, (x, y, tw) in sorted(seg.items(), key=lambda kv: int(kv[0])):
        st = 'old tiles' if inbox(x, y, otiles) else 'east tiles' if inbox(x, y, tiles) else 'not computed'
        comp.append(dict(segment=s, town=tw, computed=st))
    with open(os.path.join(D, 'computed_10yr.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['segment', 'town', 'computed']); w.writeheader(); w.writerows(comp)
    sha1 = hashlib.sha256(open(os.path.join(D, 'roads_10yr.csv'), 'rb').read()).hexdigest()
    cnt = {k: sum(c['computed'] == k for c in comp) for k in ('old tiles', 'east tiles', 'not computed')}
    J = dict(east_tiles=len(E), old_source=src, district_roads=len(comp), computed=cnt, east_new_rows=len(new), east_new_red=sum(float(r['p_close'] or 0) >= 0.5 for r in new),
             check_a=dict(overlap_roads=len(ov), wet_either=len(wet), same_side=same, share=round(same / len(wet), 3) if wet else None, pass_=bool(wet) and same / len(wet) >= 0.95),
             check_b=dict(roads_10yr_unchanged=sha0 == sha1), check_c=dict(all_marked=len(comp) == sum(cnt.values())))
    json.dump(J, open(os.path.join(D, 'DESIGN_EAST1.json'), 'w'), indent=1); print(json.dumps(J, indent=1))


if __name__ == '__main__': main()
