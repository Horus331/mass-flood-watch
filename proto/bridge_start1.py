"""BRIDGE_START1 step 0 (docs/proto/calib/PREREG_AQUEDUCT1.md): for the 4 riverside roads that close with no rain in aqueduct1_c1, the
cells within 30 m of each road line: start depth (start.wd), model ground (z.npy), peak depth (hmax.npy), whether the cell is a channel
cell (start depth > 0 is used: only channel cells get start water), and the distance to the nearest NBI bridge. No model run.

    python proto/bridge_start1.py turing <NAME>      # results/<NAME>/bridge_start1.json
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import river_base1 as RB

ROADS4 = [50340, 45406, 46146, 834]; RUN = 'run_ev20150531_proto_aqueduct1_c1'


def turing(name):
    from pyproj import Transformer
    W = os.environ['LF_WORK']; wd = os.path.join(W, RUN); out = os.path.join(wd, 'out')
    st, h = RB.read_asc(os.path.join(wd, 'start.wd')); res = h['cellsize']; ny, nx = st.shape; x0 = h['xllcorner']; y1 = h['yllcorner'] + ny * res
    Z = np.load(os.path.join(out, 'z.npy')); H = np.load(os.path.join(out, 'hmax.npy'))
    X = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all_v2.json'))); C = X['columns']; tr = Transformer.from_crs(4326, 26986, always_xy=True)
    br = [dict(zip(C, r)) for r in X['rows'] if r[C.index('nbi_id')] and r[C.index('lon')] is not None]
    bx, by = tr.transform([b['lon'] for b in br], [b['lat'] for b in br]); bx, by = np.asarray(bx), np.asarray(by)
    R = {}
    for sid, pcs in RB.road_lines(ROADS4).items():
        bx0, by0, bx1, by1 = RB.bbox(pcs)
        c0, c1 = max(0, int((bx0 - 30 - x0) // res)), min(nx, int((bx1 + 30 - x0) // res) + 1)
        r0, r1 = max(0, int((y1 - by1 - 30) // res)), min(ny, int((y1 - by0 + 30) // res) + 1)
        rows = []
        for r in range(r0, r1):
            for c in range(c0, c1):
                x, y = x0 + (c + 0.5) * res, y1 - (r + 0.5) * res
                if RB.dist_to_pieces(np.array([x]), np.array([y]), pcs)[0] > 30: continue
                d = np.hypot(bx - x, by - y); j = int(np.argmin(d)) if len(d) else None
                rows.append(dict(x=x, y=y, start_m=round(float(np.nan_to_num(st[r, c])), 3), ground_m=round(float(Z[r, c]), 2), peak_m=round(float(H[r, c]), 3),
                                 channel=bool(np.nan_to_num(st[r, c]) > 0), bridge_m=round(float(d[j]), 0) if j is not None else None,
                                 bridge=(br[j].get('road') or '') + ' / ' + (br[j].get('stream') or '') if j is not None else None))
        wet = [q for q in rows if q['peak_m'] >= 0.30]
        R[sid] = dict(cells=len(rows), wet_cells=len(wet), wet_on_channel=sum(q['channel'] for q in wet), wet_within_60m_of_bridge=sum((q['bridge_m'] or 1e9) <= 60 for q in wet),
                      crest_m=round(max(q['ground_m'] for q in rows), 2) if rows else None, rows=rows)
    Rd = os.path.join('results', name); os.makedirs(Rd, exist_ok=True); json.dump(dict(rule='BRIDGE_START1 step 0', run=RUN, roads=R), open(os.path.join(Rd, 'bridge_start1.json'), 'w'), indent=1)
    print({k: {kk: v[kk] for kk in ('cells', 'wet_cells', 'wet_on_channel', 'wet_within_60m_of_bridge', 'crest_m')} for k, v in R.items()})


if __name__ == '__main__':
    turing(sys.argv[2])
