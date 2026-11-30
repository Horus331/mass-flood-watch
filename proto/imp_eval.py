"""1 m impervious test (docs/proto/imp/PREREG.md): Turing jobs and the scoring.

    python proto/imp_eval.py jobs        # queue requests: dm_<storm>_imp solve + post for the 9 storms (as DISTRICT_MAP jobs)
    python proto/imp_eval.py score       # -> docs/proto/imp/result.json + RESULT.md (needs all dm_<storm>_imp/seg.json)
"""
import json, os, sys
import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
import district_map_eval as DM

OUT = os.path.join(ROOT, 'docs', 'proto', 'imp')
IMP_FILE = 'data/imp/ccap2016_d3_20m.npz'


def jobs():
    out = []
    for s in DM.DEV + DM.OOS:
        name = f'dm_{s}_imp'; e = dict(DM.LIVE, NAME=name, STORM=s, HOURS=str(DM.REF_HOURS[s]), LF_IMP_FILE=IMP_FILE)
        out.append(dict(id=f'{name}_solve', kind='run_storm', env=dict(e, STAGE='solve'),
                        sbatch=dict(partition='short', gres='gpu:1', constraint='A100|H100|H200', time='04:00:00', mem='160G')))
        out.append(dict(id=f'{name}_post', kind='run_storm', env=dict(e, STAGE='post'), after=[f'{name}_solve'],
                        sbatch=dict(partition='short', time='06:00:00', mem='160G')))
    return out


def side(tag):
    rows, P = [], dict(hits=0, sites=0, flagged=0, inb=0)
    for s in DM.DEV + DM.OOS:
        A = DM.load(f'dm_{s}_{tag}')
        if A is None: rows.append(dict(storm=s, status='missing')); continue
        D, F, I = A; ids = DM.oos_sites(s) if s in DM.OOS else [m['id'] for m in D['strict']]
        M = {m['id']: m['segs'] for m in D['strict']}; hits = [i for i in (ids or []) if i in M and F[np.asarray(M[i])].any()]
        rows.append(dict(storm=s, role='held-out' if s in DM.OOS else 'development', status='ok', flagged=int(F.sum()), sites=len(ids or []),
                         hits=len(hits), hit_ids=hits))
        if s in DM.OOS: P['hits'] += len(hits); P['sites'] += len(ids or []); P['flagged'] += int(F.sum()); P['inb'] += int(I.sum())
    rec = P['hits'] / P['sites'] if P['sites'] else None; share = P['flagged'] / P['inb'] if P['inb'] else None
    return rows, dict(P, recall=rec, flagged_share=share, lift=(rec / share) if rec is not None and share else None)


def score():
    rc, pc = side('imp'); rr, pr = side('ref')
    complete = all(r.get('status') == 'ok' for r in rc)
    dev_c = sum(r['hits'] for r in rc if r.get('role') == 'development'); dev_r = sum(r['hits'] for r in rr if r.get('role') == 'development')
    ratio = pc['flagged'] / pr['flagged'] if pr['flagged'] else None
    cond = dict(recall=pc['hits'] >= 6, flags=ratio is not None and ratio <= 1.5,
                lift=pc['lift'] is not None and pr['lift'] is not None and pc['lift'] >= 0.8 * pr['lift'], development=dev_c >= dev_r)
    res = dict(prereg='docs/proto/imp/PREREG.md', complete=complete, candidate=dict(storms=rc, pooled=pc), reference=dict(storms=rr, pooled=pr),
               flag_ratio=ratio, development_hits=dict(candidate=dev_c, reference=dev_r), conditions=cond,
               verdict=('pass' if all(cond.values()) else 'fail') if complete else 'incomplete')
    os.makedirs(OUT, exist_ok=True); json.dump(res, open(os.path.join(OUT, 'result.json'), 'w'), indent=1)
    print(json.dumps(dict(verdict=res['verdict'], conditions=cond, ratio=ratio, cand=pc, ref=pr, dev=res['development_hits']), indent=1))
    return res


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'score'
    if c == 'jobs': print(json.dumps(jobs(), indent=1))
    else: score()
