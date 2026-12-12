"""Sept 2023 access gap (12 Dec 2026): does the machine change the access numbers? Same code, same published inputs, run here and on Turing.

    python proto/envcheck.py --out <json>      # versions, a projection test point, road points and Census-block snapping for the Sept 2023
                                               # District box, and whole-segment access from the published run folder (no peak-depth grid)
Reporting only; writes <json> and <json minus .json>_blocks.npz (block -> segment / road point) for a side-by-side diff.
"""
import argparse, hashlib, json, os, shutil, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
import cascade as CA  # noqa: E402
import impacts as IM  # noqa: E402


def h(a): return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); a = ap.parse_args()
    import pyproj, scipy
    from pyproj import Transformer
    run = os.path.join(ROOT, 'docs', 'proto', 'turing', 'd3_sep2023_t2'); summ = json.load(open(os.path.join(run, 'summary.json'))); box = summ['box_epsg26986']
    S = json.load(open(CA.SEGMENTS)); meta = dict(box=box, res_m=20.0, shape=[int(round((box[3] - box[1]) / 20.0)), int(round((box[2] - box[0]) / 20.0))])
    P = IM.road_points(S, meta); BT = CA.block_table(box, P, S['n'])
    tr = Transformer.from_crs(4326, 26986, always_xy=True)
    res = dict(made_by='proto/envcheck.py', host=os.uname().nodename, python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,
               pyproj=pyproj.__version__, proj=pyproj.proj_version_str, transform=tr.description,
               test_point=[round(v, 4) for v in tr.transform(-71.75, 42.52)],
               road_points=dict(n=int(len(P['x'])), xy=h(np.round(np.column_stack([P['x'], P['y']]), 2)), rc=h(np.column_stack([P['r'], P['c']]).astype(np.int64)), seg=h(np.asarray(P['seg']).astype(np.int64))),
               blocks=dict(n=int(len(BT['pop'])), pop=int(BT['pop'].sum()), seg=h(BT['seg']), pt=h(BT['pt'])))
    w = tempfile.mkdtemp(); shutil.copy(os.path.join(run, 'summary.json'), w); shutil.copy(os.path.join(run, 'segments.geojson'), w)
    C = CA.from_outdir(w, S); res['whole_segment_peak'] = {k: v for k, v in C['totals']['peak'].items() if k.startswith('pop')}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(res, open(a.out, 'w'), indent=1, default=str)
    np.savez_compressed(a.out[:-5] + '_blocks.npz', seg=BT['seg'], pt=BT['pt'], pop=BT['pop'], lon=BT['lon'], lat=BT['lat'], px=np.asarray(P['x']), py=np.asarray(P['y']), pseg=np.asarray(P['seg']))
    print(json.dumps(res, indent=1, default=str))


if __name__ == '__main__':
    main()
