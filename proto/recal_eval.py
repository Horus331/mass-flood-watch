"""Recalibration round 1 (docs/proto/recal/PREREG_RECAL1.md): Turing jobs, development table and choice.

    python proto/recal_eval.py ids                    # the 72 combination ids
    python proto/recal_eval.py jobs dev [WAVE]        # queue requests for wave WAVE (0-based, 20 runs = 40 requests per wave)
    python proto/recal_eval.py dev                    # -> docs/proto/recal/dev_table.json/.csv + the choice (needs all 144 seg.json)

Written after the pre-registration was committed (3afb15e8b6), before any run.
"""
import csv, itertools, json, os, sys
import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
import district_map_eval as DM

OUT = os.path.join(ROOT, 'docs', 'proto', 'recal')
XINGS = {'x1': {}, 'x2': dict(LF_CROSSINGS='docs/network/crossings_all_v2.json')}
CN = ['0.80', '0.84', '0.88', '0.92', '0.96', '1.00']
INF = {'i13': '1.3', 'i20': '2', 'i38': '3.8'}
IMP = {'n': {}, 'c': dict(LF_IMP_FILE='data/imp/ccap2016_d3_20m.npz')}
DEPLOYED = 'x1_cn88_i20_n'
WAVE = 20


def ids():
    return [f'{x}_cn{round(float(c) * 100)}_{i}_{m}' for x, c, i, m in itertools.product(XINGS, CN, INF, IMP)]


def env_of(cid):
    x, c, i, m = cid.split('_'); cn = f'{int(c[2:]) / 100:.2f}'
    assert cn in CN and i in INF and m in IMP and x in XINGS, cid
    return dict(LF_CN_SCALE=cn, LF_INFIL_MMH=INF[i], **XINGS[x], **IMP[m])


def parts(cid):
    x, c, i, m = cid.split('_')
    return dict(x=x, cn=int(c[2:]) / 100, inf=float(INF[i]), imp=m)


def run_name(storm, cid): return f'rc_{storm}_{cid}'


def requests(storm, cid):
    name = run_name(storm, cid); e = dict(DM.LIVE, NAME=name, STORM=storm, HOURS=str(DM.REF_HOURS[storm]), **env_of(cid))
    return [dict(id=f'{name}_solve', kind='run_storm', env=dict(e, STAGE='solve'),
                 sbatch=dict(partition='short', gres='gpu:1', constraint='A100|H100|H200', time='04:00:00', mem='160G')),
            dict(id=f'{name}_post', kind='run_storm', env=dict(e, STAGE='post'), after=[f'{name}_solve'],
                 sbatch=dict(partition='short', time='06:00:00', mem='160G'))]


def dev_jobs(wave):
    runs = [(s, c) for c in ids() for s in DM.DEV]
    out = []
    for s, c in runs[wave * WAVE:(wave + 1) * WAVE]: out += requests(s, c)
    return out


def side(name):
    A = DM.load(name)
    if A is None: return None
    D, F, _ = A; M = {m['id']: m['segs'] for m in D['strict']}
    hits = [i for i, sg in M.items() if F[np.asarray(sg)].any()]
    return dict(flagged=int(F.sum()), labels=len(M), hits=len(hits))


def n_changed(cid):
    a, b = parts(cid), parts(DEPLOYED)
    return sum(a[k] != b[k] for k in a)


def dev():
    rows = []
    for c in ids():
        r = dict(id=c, **parts(c), changed=n_changed(c), complete=True, H=0, F=0)
        for s in DM.DEV:
            v = side(run_name(s, c))
            if v is None: r['complete'] = False; continue
            r[f'{s}_hits'], r[f'{s}_labels'], r[f'{s}_flagged'] = v['hits'], v['labels'], v['flagged']
            r['H'] += v['hits']; r['F'] += v['flagged']
        rows.append(r)
    done = all(r['complete'] for r in rows); dep = next(r for r in rows if r['id'] == DEPLOYED)
    choice = None
    if done:
        cap = 1.5 * dep['F']
        for r in rows: r['eligible'] = r['F'] <= cap
        el = [r for r in rows if r['eligible']]
        el.sort(key=lambda r: (-r['H'], r['changed'], abs(r['cn'] - 0.88), r['F']))
        w = el[0]
        choice = dict(winner=w['id'], deployed=DEPLOYED, flag_cap=cap, winner_H=w['H'], winner_F=w['F'], deployed_H=dep['H'], deployed_F=dep['F'],
                      ends_round=w['id'] == DEPLOYED, top5=[r['id'] for r in el[:5]])
    os.makedirs(OUT, exist_ok=True)
    json.dump(dict(prereg='docs/proto/recal/PREREG_RECAL1.md', complete=done, rows=rows, choice=choice), open(f'{OUT}/dev_table.json', 'w'), indent=1)
    keys = list(rows[0])
    with open(f'{OUT}/dev_table.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}, key=lambda k: (k not in keys, k))); wr.writeheader(); wr.writerows(rows)
    print(json.dumps(dict(complete=done, missing=sum(not r['complete'] for r in rows), choice=choice), indent=1))


def winner():
    """The committed development choice (CHOICE.md, cb075e6072); held-out code reads it, never re-derives it."""
    c = json.load(open(f'{OUT}/dev_table.json'))['choice']
    assert c and not c['ends_round'], 'round ended on the development storms'
    return c['winner']


def h1_jobs():
    """H1 (PREREG §5): winner W and deployed D on the 7 held-out District 3 storms, same code."""
    out = []
    for s in DM.OOS:
        for c in (winner(), DEPLOYED): out += requests(s, c)
    return out


def h1_side(cid):
    rows, P = [], dict(hits=0, sites=0, flagged=0, inb=0); ok = True
    for s in DM.OOS:
        A = DM.load(run_name(s, cid))
        if A is None: rows.append(dict(storm=s, status='missing')); ok = False; continue
        D, F, I = A; ids_ = DM.oos_sites(s) or []
        M = {m['id']: m['segs'] for m in D['strict']}; hits = [i for i in ids_ if i in M and F[np.asarray(M[i])].any()]
        rows.append(dict(storm=s, status='ok', flagged=int(F.sum()), sites=len(ids_), hits=len(hits), hit_ids=hits))
        P['hits'] += len(hits); P['sites'] += len(ids_); P['flagged'] += int(F.sum()); P['inb'] += int(I.sum())
    return ok, rows, P


def h1():
    W = winner(); okw, rw, pw = h1_side(W); okd, rd, pd = h1_side(DEPLOYED)
    ratio = pw['flagged'] / pd['flagged'] if pd['flagged'] else None
    not_worse = dict(sites=pw['hits'] >= pd['hits'], flags=ratio is not None and ratio <= 1.5)
    gain = pw['hits'] >= pd['hits'] + 3
    res = dict(prereg='docs/proto/recal/PREREG_RECAL1.md §5 H1', winner=W, deployed=DEPLOYED, complete=okw and okd,
               W=dict(storms=rw, pooled=pw), D=dict(storms=rd, pooled=pd), flag_ratio=ratio, not_worse=not_worse, gain=gain,
               verdict=(('not worse' if all(not_worse.values()) else 'worse: round ends') if okw and okd else 'incomplete'))
    json.dump(res, open(f'{OUT}/h1_result.json', 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ('complete', 'verdict', 'not_worse', 'gain', 'flag_ratio')} | dict(W=pw, D=pd), indent=1))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['ids']: print('\n'.join(ids()), len(ids()))
    elif a[:2] == ['jobs', 'dev']: print(json.dumps(dev_jobs(int(a[2]) if len(a) > 2 else 0), indent=1))
    elif a[:2] == ['jobs', 'h1']: print(json.dumps(h1_jobs(), indent=1))
    elif a[:1] == ['dev']: dev()
    elif a[:1] == ['h1']: h1()
    else: print(__doc__)
