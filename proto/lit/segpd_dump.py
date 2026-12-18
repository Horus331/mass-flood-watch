"""Literature tests LIT1 (docs/proto/lit/PREREG_LIT1.md): the Turing half.  No new runs, no model change.

For every task of a plan (default arm 'base' of proto/turing/plans/lit_v1.json = the deployed inflow_v1 base runs of the held-out and
development storms) this reads the per-segment closure chance p_close and peak depth of the run's box (the same segment universe
score_v2 counts, through score_v2.load_run) and writes them, sparse, to <task>/segpd.json beside the run's score_v2.json.
collect_scores (PLAN=proto/turing/plans/lit_v1.json) then brings segpd.json to docs/proto/lit/segpd/<task>/ on main, where
proto/lit/lit_eval.py scores the closure-depth curve, the match-distance curve and the depth x H x V x C classes locally.

    PLAN=proto/turing/plans/lit_v1.json python proto/lit/segpd_dump.py      (on Turing, through proto/turing/segpd_dump.slurm)
    python proto/lit/segpd_dump.py --selftest
"""
import argparse, json, os, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def sparse(seg, p, depth, n_box):
    p = np.round(np.asarray(p, float), 3); d = np.round(np.clip(np.asarray(depth, float), 0, None), 3)
    keep = (p > 0) | (d > 0)
    return dict(n_segments=int(n_box), segment=[int(x) for x in np.asarray(seg)[keep]], p=p[keep].tolist(), depth=d[keep].tolist())


def geometry(R, near_m=60.0):
    """18 Dec: which road geometry the deployed scorer used (the scorer-disagreement check of the 17:45Z hand-off).  Label -> matched segment
    ids (as score_v2 matched them), and for every located label the segments with a road point within near_m and the nearest distance."""
    import hashlib
    seg = np.asarray(R['seg']); P = np.column_stack([R['px'], R['py']])
    near = {}
    for lab in R['labels']:
        if lab.get('coord') == 'town': continue
        d = np.hypot(P[:, 0] - lab['x'], P[:, 1] - lab['y']); m = d <= near_m; best = {}
        for i, di in zip(R['pidx'][m], d[m]):
            s_ = int(seg[i]); best[s_] = min(best.get(s_, 1e9), float(di))
        near[lab['key']] = {str(k): round(v, 1) for k, v in sorted(best.items(), key=lambda kv: kv[1])}
    return dict(match_src=R['match_src'], n_points=int(len(R['px'])), point_step_m=float(R['step']),
                seg_hash=hashlib.sha1(','.join(map(str, sorted(int(x) for x in seg))).encode()).hexdigest()[:12],
                matches={k: [int(seg[i]) for i in v] for k, v in R['matches'].items()}, near=near)


def selftest():
    o = sparse([5, 6, 7], [0, 0.5, 0.0004], [0.0, 0.31, 0.2], 3)
    assert o['segment'] == [6, 7] and o['p'] == [0.5, 0.0] and o['depth'] == [0.31, 0.2], o
    print('segpd_dump selftest ok')


def main():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import score_v2 as S
    plan = os.environ.get('PLAN', 'proto/turing/plans/lit_v1.json')
    P = json.load(open(os.path.join(ROOT, plan))); root = os.path.join(os.environ['LF_WORK'], P['results_root']); n = 0
    for t in P['tasks']:
        F = os.path.join(root, t['name'], 'full')
        if not os.path.exists(os.path.join(F, 'flood_meta.json')): print('missing', t['name']); continue
        R = S.load_run(F, t['storm']); o = sparse(R['seg'], R['p'], R['depth'], len(R['seg']))
        o.update(run=t['name'], storm=t['storm'], universe=R['universe'], made_by='proto/lit/segpd_dump.py', **geometry(R))
        json.dump(o, open(os.path.join(root, t['name'], 'segpd.json'), 'w'), separators=(',', ':')); n += 1
        print(t['name'], len(o['segment']), 'of', o['n_segments'])
    print(f'wrote {n} of {len(P["tasks"])}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
    selftest() if a.selftest else main()
