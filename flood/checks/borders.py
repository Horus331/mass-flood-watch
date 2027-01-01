"""Where does a river come so close to the border with a basin above that its meadows cross it? There the model lets it fall out (rules/when.md, 1 January 2027). From the maps alone, before any water. python -m flood.checks.borders [metres of river, 200]"""
import json, sys
import numpy as np
from flood import places
from flood.site import base


def main(least=200., near=100.):
    import shapely; from shapely.geometry import LineString, shape; from shapely.ops import transform, unary_union; from pyproj import Transformer
    to = Transformer.from_crs(4326, 26919, always_xy=True).transform; _, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); L = [(W['river_names'][r[0]] or '', LineString(a)) for r in W['rivers'] if len(a := dec(r, 1)) > 1]; L = [(n, g) for n, g in L if n.endswith('River')]; t = shapely.STRtree([g for _, g in L]); S = {n: transform(to, shape(places.place(n)[0]).buffer(0)) for n in places._down() if n in places.names()}; out = []
    for a, b in places._down().items():
        if a not in S or b not in S: continue
        line = S[a].buffer(25).intersection(S[b].buffer(25)).buffer(near)      # a strip along the border of the two
        got = {}
        for i in t.query(line): m = L[i][1].intersection(line).length; got[L[i][0]] = got.get(L[i][0], 0) + m
        n = max(got, key=got.get, default=None)
        if n and got[n] >= least: out.append((a, b, n, round(got[n]), round(places.km2(b))))
    for o in sorted(out, key=lambda o: -o[3]): print(f'{o[0]} -> {o[1]}  {o[2]:28s} {o[3]:6d} m within 100 m of the border; land above the end of the lower one {o[4]} km2')
    print(len(out), 'of', sum(a in S and b in S for a, b in places._down().items()), 'borders'); return out


if __name__ == '__main__': main(float(sys.argv[1]) if len(sys.argv) > 1 else 200.)
