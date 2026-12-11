"""Cut one window of one run at one moment into a small file, so a figure can be drawn without the run folder (reporting only;
work board card replay-1m-preview, Mo 11 Dec 2026: the Dec 15 pair 20 m whole-segment vs 1 m flooded-stretch).

    python proto/window_export.py --storm sep2023 --run leominster_sep2023_t2 --win 178520,919652,179000,919992 --utc 2023-09-11T22:50 \
        --out results/pair_L1/leominster_sep2023_t2.npz

Writes <out>.npz: depth_m (window at the snapshot nearest --utc), base_m (window at the run's start-up snapshot, the one the closure
rule subtracts), z (ground, if the run has z.npy), buildings (if any), x0, y1, res, hour, base_hour; and <out>_segments.json: the run's
segments.geojson features that touch the window, with their depth series d.  Snapshot source: results/res-NNNN.wd (every --saveint s) when
that file exists, else the 30-min frames_cm.npz.
"""
import os, sys, json, argparse, glob, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--storm', required=True); ap.add_argument('--run', required=True)
    ap.add_argument('--win', required=True); ap.add_argument('--utc', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--saveint', type=float, default=0.0); ap.add_argument('--results', default='results')
    a = ap.parse_args()
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    rd = os.path.join(work, f'run_{a.storm}_proto_{a.run}'); od = os.path.join(rd, 'out')
    m = json.load(open(os.path.join(od, 'meta.json'))); bx0, by0, bx1, by1 = m['box']; r = float(m['res_m'])
    t0 = dt.datetime.fromisoformat((m.get('t0') or m.get('start')).replace('Z', '+00:00'))
    want_h = (dt.datetime.fromisoformat(a.utc).replace(tzinfo=dt.timezone.utc) - t0).total_seconds() / 3600
    x0, y0, x1, y1 = [float(v) for v in a.win.split(',')]
    c0 = int(np.floor((x0 - bx0) / r)); c1 = int(np.ceil((x1 - bx0) / r)); r0 = int(np.floor((by1 - y1) / r)); r1 = int(np.ceil((by1 - y0) / r))
    cut = lambda A: np.asarray(A[r0:r1, c0:c1], np.float32)
    summ = os.path.join(a.results, a.run, 'summary.json'); base_h = None
    if os.path.exists(summ):
        rc = (json.load(open(summ)).get('checks', {}).get('rules', {}) or {}).get('res_consistent') or {}
        base_h = rc.get('start_snapshot_h')
    F = np.load(os.path.join(od, 'frames_cm.npz')); hrs = np.asarray(F['hours'], float)

    def snap(h):
        """(depth in m over the window, hour used, source)."""
        if a.saveint > 0:
            k = int(round(h * 3600 / a.saveint)); p = os.path.join(rd, 'results', f'res-{k:04d}.wd')
            if not os.path.exists(p) and os.path.exists(p + '.gz'): p += '.gz'
            if os.path.exists(p):
                import w9_lisflood as W
                A = np.nan_to_num(W.read_asc(p)[0]); return cut(A), k * a.saveint / 3600, os.path.basename(p)
        k = int(np.argmin(np.abs(hrs - h))); return cut(F['depth_cm'][k]) / 100.0, float(hrs[k]), f'frames_cm[{k}]'

    D, h_used, src = snap(want_h)
    B, bh_used, bsrc = snap(base_h) if base_h is not None else (np.zeros_like(D), None, 'none')
    out = dict(depth_m=D, base_m=B, x0=bx0 + c0 * r, y1=by1 - r0 * r, res=r, hour=h_used, base_hour=bh_used if bh_used is not None else -1.0)
    zp = os.path.join(od, 'z.npy'); bp = os.path.join(od, 'buildings.npy')
    if os.path.exists(zp): out['z'] = cut(np.load(zp))
    if os.path.exists(bp): out['buildings'] = np.load(bp)[r0:r1, c0:c1].astype(np.uint8)
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True); np.savez_compressed(a.out, **out)
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); feats = []
    sp = os.path.join(a.results, a.run, 'segments.geojson')
    if os.path.exists(sp):
        for f in json.load(open(sp))['features']:
            g = f.get('geometry') or {}; c = g.get('coordinates') or []; parts = c if g.get('type') == 'MultiLineString' else [c]
            pts = np.asarray([p for pt in parts for p in pt], float)
            if not len(pts): continue
            X, Y = tr.transform(pts[:, 0], pts[:, 1])
            if X.max() >= x0 and X.min() <= x1 and Y.max() >= y0 and Y.min() <= y1:
                feats.append(dict(type='Feature', geometry=g, properties={k: f['properties'].get(k) for k in ('segment', 'road', 'd', 'p_close')}))
    stem = os.path.splitext(a.out)[0]
    json.dump(dict(type='FeatureCollection', features=feats), open(stem + '_segments.json', 'w'))
    info = dict(run=a.run, storm=a.storm, window=[x0, y0, x1, y1], asked_utc=a.utc, hour=h_used, source=src, base_hour=bh_used, base_source=bsrc,
                t0=t0.isoformat(), res_m=r, segments=len(feats), frame_hours_available=[float(h) for h in hrs[:3]] + ['...'])
    json.dump(info, open(stem + '.json', 'w'), indent=1); print(json.dumps(info))


if __name__ == '__main__':
    main()
