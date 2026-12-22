"""EDGE1 audit (22 Dec 2026): which inflow points of past LF_INFLOW_SCOPE=edge runs were river EXITS, not entries.

grid_entries (sim/colab/lf_inflow.py) used to count a crossing as an entry when the largest upstream area inside the box was at least
the largest outside (a_in >= a_out); NHDPlus area is flat along a reach, so exits tied and passed. build_inflows then kept a crossing
when most of its NHDPlus basin lay outside the box, which drops most exits, but not an exit whose basin is mostly outside the box.
For every prepared inflow file (docs/proto/inflow/prep*/ and docs/proto/*/prep*/ with grid entries) this asks NLDI where each injected
point's river goes (downstream main stem, end of the first 10 km) and marks it entry / exit / unknown.

    python proto/edge_audit.py --out docs/proto/inflow/EDGE1_AUDIT.json
"""
import argparse, glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))


def main(a):
    import lf_inflow as LI
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 26986, always_xy=True)
    files = sorted(set(glob.glob(os.path.join(ROOT, 'docs', 'proto', '*', 'prep*', '*.json')) + glob.glob(os.path.join(ROOT, 'docs', 'proto', '*', '*', 'prep*', '*.json'))))
    out, cache = [], {}
    for f in files:
        try: d = json.load(open(f))
        except Exception: continue
        R = d.get('report') or {}; box = d.get('box')
        if not box or not R.get('entries'): continue
        for e in R['entries']:
            if e.get('src') != 'grid' or e.get('nested') or not e.get('src_name'): continue      # only grid points that got water
            key = (e['comid'], tuple(box))
            if key not in cache: cache[key] = LI.flows_into_box(e['comid'], box, tf, log=lambda *x: print(*x, file=sys.stderr))
            fin = cache[key]
            out.append(dict(file=os.path.relpath(f, ROOT), storm=d.get('storm'), env=d.get('env'), comid=e['comid'], edge=e['edge'], x=e['x'], y=e['y'],
                            up_km2=e.get('up_km2'), q_peak_m3s=e.get('q_peak_m3s'), volume_m3=e.get('volume_m3'),
                            direction=fin or 'unknown'))
            print(out[-1]['file'], e['comid'], out[-1]['direction'], e.get('up_km2'), file=sys.stderr)
    ex = [o for o in out if o['direction'] == 'exit']
    res = dict(files=len(files), injected_grid_points=len(out), exits=len(ex), unknown=sum(o['direction'] == 'unknown' for o in out), through=sum(o['direction'] == 'through' for o in out),
               exit_files=sorted({o['file'] for o in ex}), points=out)
    json.dump(res, open(a.out, 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'points'}))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); main(ap.parse_args())
