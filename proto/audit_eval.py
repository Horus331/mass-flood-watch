"""3 % measure old vs new for the data reassessment (docs/proto/audit/DATA_REASSESS.md).
Reads <dir>/inf1_<storm>_<box>_20m_base/score_v2_audit{0,1,2}.json (relabel_plan on Turing) for the 23 held-out storms and writes
docs/proto/audit/RESULT.json / RESULT.md.   python proto/audit_eval.py [--dir docs/proto/inflow/inflow_v1] [--boot 2000]"""
import argparse, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV
import inlets_eval as IE
HELD = SV.HELDOUT + SV.NEW16; NAME = re.compile(r'^inf1_(?P<storm>[a-z]{3}20\d\d[a-z]?)_[a-z]+_20m_base$')
ARMS = {'0': 'published labels', '1': '+ written records', '2': '+ written records + 311 / crashes'}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--dir', default=os.path.join(ROOT, 'docs', 'proto', 'inflow', 'inflow_v1'))
    ap.add_argument('--boot', type=int, default=SV.NBOOT); a = ap.parse_args()
    R = {}
    for d in sorted(glob.glob(os.path.join(a.dir, 'inf1_*_base'))):
        m = NAME.match(os.path.basename(d))
        if not m or m['storm'] not in HELD: continue
        for k in ARMS:
            p = os.path.join(d, f'score_v2_audit{k}.json')
            if os.path.exists(p): R.setdefault(k, {})[m['storm']] = dict(json.load(open(p)), primary=True, storm=m['storm'])
    out = dict(made_by='proto/audit_eval.py', arms={}, per_storm={})
    for k, name in ARMS.items():
        runs = [R.get(k, {})[s] for s in HELD if s in R.get(k, {})]
        if not runs: continue
        P = SV.pooled(runs, 'box', a.boot); B = [IE.blk(r) for r in runs]
        out['arms'][k] = dict(name=name, storms=len(runs), sites=sum(b['sites'] for b in B), hits_3pct=sum(b['s3_hits'] for b in B),
                              rate_3pct=P['point']['share_0.03']['site_recall'], ci90_3pct=P['ci90']['share_0.03'].get('site_recall') if P.get('ci90') else None,
                              rule_hits=sum(b['rule_hits'] for b in B), rate_rule=P['point']['rule']['site_recall'],
                              mean_rule_share=sum(b['rule_share'] for b in B) / len(B))
        for r, b in zip(runs, B): out['per_storm'].setdefault(r['storm'], {})[k] = dict(sites=b['sites'], hits_3pct=b['s3_hits'], rule_hits=b['rule_hits'])
    os.makedirs(os.path.join(ROOT, 'docs', 'proto', 'audit'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'docs', 'proto', 'audit', 'RESULT.json'), 'w'), indent=1, default=float)
    L = ['# Data reassessment: 3 % measure old vs new (held-out storms)', '', '| labels | storms | sites | inside top 3 % | rate @3 % | 90 % CI | red-line rate | roads flagged |', '|---|---|---|---|---|---|---|---|']
    for k, v in out['arms'].items():
        ci = v['ci90_3pct']; ci = f"{ci[0]:.3f}-{ci[1]:.3f}" if isinstance(ci, (list, tuple)) else ''
        L.append(f"| {v['name']} | {v['storms']} | {v['sites']} | {v['hits_3pct']:.0f} | **{v['rate_3pct']:.3f}** | {ci} | {v['rate_rule']:.3f} ({v['rule_hits']:.0f}) | {v['mean_rule_share']:.4f} |")
    L += ['', '| storm | ' + ' | '.join(f'sites / @3 % ({k})' for k in ARMS) + ' |', '|---|' + '---|' * len(ARMS)]
    for s in HELD:
        if s in out['per_storm']: L.append(f'| {s} | ' + ' | '.join(f"{v['sites']} / {v['hits_3pct']}" if (v := out['per_storm'][s].get(k)) else '' for k in ARMS) + ' |')
    open(os.path.join(ROOT, 'docs', 'proto', 'audit', 'RESULT.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
