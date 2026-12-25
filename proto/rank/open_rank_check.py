"""OPEN_RANK_CHECK (BACKLOG RANK1 item 0): rescore the 58 open storms of VOL1 step 2 arm A from their saved segpd.json, so any new
ranking can be scored with the same site sets before it is read.  Read-only; no model run.

    python proto/rank/open_rank_check.py check      -> must reproduce VOL1_STEP2 arm A: 219 sites, 24.8 site hits at the 3 % budget

Sites: label matches in segpd.json (segment ids), labels from score_v2.load_labels inside the run box, clustered within 150 m
(score_v2.SITE_LINK_M); ranking score_v2.rank_key(p, depth); top 3 % with score_v2's 5 random tie seeds.
"""
import glob, json, os, re, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
B = os.path.join(ROOT, 'docs/proto/vol/vol1s2_v1')


def storms():
    return sorted(re.sub(r'^vol2_|_a$', '', os.path.basename(p)) for p in glob.glob(os.path.join(B, 'vol2_*_a')) if os.path.isdir(p[:-2] + '_c'))


def load(storm, arm='a', audit='1'):
    os.environ['SCORE_AUDIT'] = audit
    import importlib, score_v2 as S
    importlib.reload(S)
    d = os.path.join(B, f'vol2_{storm}_{arm}'); sp = json.load(open(os.path.join(d, 'segpd.json'))); meta = json.load(open(os.path.join(d, 'flood_meta.json')))
    seg = np.asarray(sp['segment'], int); pos = {int(s): i for i, s in enumerate(seg)}
    labs = {l['key']: l for l in S.load_labels(sp['storm'], [float(v) for v in meta['box']])}
    mk = [k for k, v in sp['matches'].items() if k in labs and any(int(x) in pos for x in v)]
    cl = S.link_clusters(np.array([[labs[k]['x'], labs[k]['y']] for k in mk]).reshape(-1, 2), S.SITE_LINK_M)
    sites = [sorted({pos[int(x)] for i in np.nonzero(cl == c)[0] for x in sp['matches'][mk[i]] if int(x) in pos}) for c in (np.unique(cl) if len(cl) else [])]
    return dict(storm=storm, seg=seg, p=np.asarray(sp['p'], float), depth=np.asarray(sp['depth'], float), sites=sites, n=len(seg), S=S, dir=d)


def hits(R, key, share=0.03):
    S = R['S']; n = R['n']; k = max(1, int(round(share * n)))
    return float(np.mean([sum(bool(m[g].any()) for g in R['sites']) for m in S.topk_masks(np.asarray(key, float), k)]))


def check():
    rows = []
    for s in storms():
        R = load(s); h = hits(R, R['S'].rank_key(R['p'], R['depth']))
        sc = json.load(open(os.path.join(R['dir'], 'score_v2_audit1.json')))['domains']['box']
        rows.append((s, len(R['sites']), int(sc['n_sites']), h, float(sc['shares']['0.03']['site_hits'])))
    n = sum(r[1] for r in rows); h = sum(r[3] for r in rows); n0 = sum(r[2] for r in rows); h0 = sum(r[4] for r in rows)
    bad = [r for r in rows if r[1] != r[2] or abs(r[3] - r[4]) > 1e-6]
    print(f'{len(rows)} storms: sites {n} (saved {n0}), hits {h:.1f} (saved {h0:.1f}); storms differing: {len(bad)}')
    for r in bad[:10]: print('  ', r)
    ok = len(rows) == 58 and n == 219 and abs(h - 24.8) < 0.05 and not bad
    print('OPEN_RANK_CHECK', 'PASS' if ok else 'FAIL'); return ok


if __name__ == '__main__':
    sys.exit(0 if check() else 1) if sys.argv[1:] == ['check'] else print(__doc__)
