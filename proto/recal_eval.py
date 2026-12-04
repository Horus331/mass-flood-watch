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


REMOVED_LABELS = {'AUG2026-01': (-71.88387, 42.45359)}   # an H1 site later removed from the labels (proto/labels_round2.py REMOVE); coordinates from git history


def site_xy(storm):
    """Label id -> (lon, lat) for one storm, from its own label file(s) (ids repeat across storms)."""
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, f'proto/data/labels_{storm}_*.csv'))):
        for r in csv.DictReader(open(f)): out[r['id']] = (float(r['lon']), float(r['lat']))
    return out


def h2_excl(R, storms, boot, rule, radius=150.0):
    """PREREG_RECAL1 amendment 1, "also reported": the H2 comparison without H2 sites within 150 m of the 29 H1 sites (reported only)."""
    import copy
    import score_v2 as SV
    h1 = []
    for s in DM.OOS:
        xy = site_xy(s)
        for i in DM.oos_sites(s) or []: h1 += [xy.get(j) or REMOVED_LABELS[j] for j in i.split('+')]   # merged sites: 'A+B'
    h1 = np.radians(np.array(h1))
    def near(lon, lat):
        a, b = np.radians(lon), np.radians(lat)
        h = np.sin((h1[:, 1] - b) / 2) ** 2 + np.cos(b) * np.cos(h1[:, 1]) * np.sin((h1[:, 0] - a) / 2) ** 2
        return bool((2 * 6371000 * np.arcsin(np.sqrt(h)) <= radius).any())
    sh = f"{rule['share']:g}"; Rx = {'D': [], 'W': []}; dropped = []; kept = []
    for s in storms:
        xy = site_xy(s); ids_ = [x['id'] for x in R['D'][s]['domains']['box']['sites']]
        keep = [k for k, i in enumerate(ids_) if not any(near(*xy[j]) for j in i.split('+'))]; dropped += [f'{s}:{ids_[k]}' for k in range(len(ids_)) if k not in keep]
        if not keep: continue
        kept.append(s)
        for arm in 'DW':
            r = copy.deepcopy(R[arm][s]); b = r['domains']['box']
            b['sites'] = [b['sites'][k] for k in keep]; b['shares'][sh]['_hits'] = [b['shares'][sh]['_hits'][k] for k in keep]
            Rx[arm].append(r)
    c = SV.compare(dict(runs=Rx['D']), dict(runs=Rx['W']), boot, rule=rule)
    return dict(radius_m=radius, storms=kept, dropped=dropped, n_sites=c['n_sites'], delta_recall=c['delta_recall'],
                delta_recall_lower=c['delta_recall_lower'], per_storm=c['per_storm'],
                note='reported only (amendment 1); FSS and lift use whole boxes and are not recomputed here')


H2_PLAN = 'proto/turing/plans/recal1_h2.json'
H2_IMP = 'data/imp/ccap2016_h2_20m.npz'      # amendment 1: same builder and source, box covers all 23 held-out boxes


def h2_plan():
    """H2 (PREREG §5 + amendment 1): W and D on the 23 held-out catalogue boxes, parity setup of the earlier held-out-23 tests."""
    import glob, re
    sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
    import score_v2 as SV
    common = json.load(open(os.path.join(ROOT, 'proto/turing/plans/c2_roads_v1.json')))['common']
    assert common['LF_CN_SCALE'] == '0.88' and common['LF_INFIL_MMH'] == '2' and 'LF_IMP_FILE' not in common, common
    common = {k: v for k, v in common.items() if k not in ('LF_CN_SCALE', 'LF_INFIL_MMH')}
    w = parts(winner()); assert w['x'] == 'x1', 'H2 plan assumes crossings v1'
    arms = dict(D=dict(LF_CN_SCALE='0.88', LF_INFIL_MMH='2'),
                W=dict(LF_CN_SCALE=f"{w['cn']:.2f}", LF_INFIL_MMH=INF[winner().split('_')[2]], **({'LF_IMP_FILE': H2_IMP} if w['imp'] == 'c' else {})))
    T = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'parity', 'catalog', '*_20m', 'config.json'))):
        c = json.load(open(p)); s = c['storm']
        if not re.fullmatch(rf'{s}_[a-z]+_20m', c['name']) or s not in SV.HELDOUT + SV.NEW16: continue
        assert s not in SV.LOCKED and c['env'] == 'LF_PARITY=1 LF_CN_SCALE=0.88', c
        for arm, e in arms.items():
            T.append(dict(name=f'rc1h2_{arm.lower()}_{s}', storm=s, arm=arm, role='held-out 23 (decision)',
                          env=dict(BOX=c['box'], HOURS=str(c['hours']), STORM=s, **e)))
    assert len(T) == 46, len(T)
    P = dict(id='recal1_h2', about='Recalibration round 1, H2 tier, docs/proto/recal/PREREG_RECAL1.md §5 + amendment 1 (GPU, run_plan_gpu)',
             results_root='recal1_h2', dest='docs/proto/recal/h2_runs', common=common, tasks=T)
    IP.check(P); json.dump(P, open(os.path.join(ROOT, H2_PLAN), 'w'), indent=1); print(H2_PLAN, len(T), 'tasks'); return P


def h2(boot=2000):
    import glob
    import score_v2 as SV
    R = {'D': {}, 'W': {}}
    for f in sorted(glob.glob(os.path.join(ROOT, 'docs/proto/recal/h2_runs/rc1h2_*/score_v2.json'))):
        arm = os.path.basename(os.path.dirname(f)).split('_')[1].upper(); r = json.load(open(f)); r['primary'] = True; R[arm][r['storm']] = r
    both = [s for s in SV.HELDOUT + SV.NEW16 if s in R['D'] and s in R['W']]
    rule = dict(SV.ADOPT_V2, level='share')
    cmp_ = SV.compare(dict(runs=[R['D'][s] for s in both]), dict(runs=[R['W'][s] for s in both]), boot, rule=rule) if both else None
    res = dict(prereg='docs/proto/recal/PREREG_RECAL1.md §5 H2 + amendment 1', winner=winner(), storms=both,
               missing=[s for s in SV.HELDOUT + SV.NEW16 if s not in both], compare=cmp_)
    if cmp_:
        d, lo = cmp_['delta_recall'], cmp_['delta_recall_lower']
        res.update(not_worse=bool(d >= -0.02), gain=bool(d >= 0.04 and lo > 0),
                   verdict=('not worse' if d >= -0.02 else 'worse: round ends') if not res['missing'] else 'incomplete')
    if cmp_: res['excl150'] = h2_excl(R, both, boot, rule)
    json.dump(res, open(f'{OUT}/h2_result.json', 'w'), indent=1)
    if cmp_: print('without sites within 150 m of the 29 H1 sites:', json.dumps({k: res['excl150'][k] for k in ('n_sites', 'dropped', 'delta_recall', 'delta_recall_lower')}))
    print(json.dumps({k: res.get(k) for k in ('verdict', 'not_worse', 'gain', 'missing')} |
                     ({k: cmp_[k] for k in ('n_sites', 'delta_recall', 'delta_recall_lower', 'delta_fss', 'worst_storm_change', 'lift_rule')} if cmp_ else {}), indent=1))


def h3(boot=2000, seed=0):
    """PREREG_RECAL1 §5 H3 + amendment 2: District 4-6 transfer storms, rc1h3_w vs rc1h3_d (transfer_test.yml), site recall at 3 %,
    the paired two-stage bootstrap of score_v2.compare (which refuses District 4-6 storms by design)."""
    R = {}
    for arm in 'dw':
        p = os.path.join(ROOT, f'docs/proto/transfer/rc1h3_{arm}/score_d456.json')
        R[arm] = {r['storm']: r for r in json.load(open(p))['runs'] if r.get('primary') and r['domains']['box']['n_sites'] > 0} if os.path.exists(p) else {}
        # storms re-dispatched alone after a failure are scored in rc1h3_<arm>_retry (transfer_rescore.yml; execution note 3 Dec 2026):
        # they fill only storms the main run did not score
        p2 = os.path.join(ROOT, f'docs/proto/transfer/rc1h3_{arm}_retry/score_d456.json')
        if os.path.exists(p2):
            for r in json.load(open(p2))['runs']:
                if r.get('primary') and r['domains']['box']['n_sites'] > 0 and r['storm'] not in R[arm]: R[arm][r['storm']] = r
    import score_v2 as SV
    cat = [e['id'] for e in json.load(open(os.path.join(ROOT, 'docs/proto/obs/catalog_d456.json')))['events']]
    storms = [s for s in cat if s in R['d'] and s in R['w']]
    hb, hc, per, rb, rc = [], [], {}, [0.0, 0.0], [0.0, 0.0]
    for s in storms:
        B, C = R['d'][s]['domains']['box'], R['w'][s]['domains']['box']
        if [x['id'] for x in B['sites']] != [x['id'] for x in C['sites']]: raise SystemExit(f'{s}: site lists differ between arms')
        hb.append(np.asarray(B['shares']['0.03']['_hits'])); hc.append(np.asarray(C['shares']['0.03']['_hits']))
        per[s] = dict(sites=len(hb[-1]), base_hits=float(hb[-1].sum()), cand_hits=float(hc[-1].sum()),
                      base_rule_hits=B['rule']['site_hits'], cand_rule_hits=C['rule']['site_hits'], base_rule_share=B['rule']['share'], cand_rule_share=C['rule']['share'])
        rb[0] += B['rule']['site_hits']; rb[1] += sum(B['rule']['_chance']); rc[0] += C['rule']['site_hits']; rc[1] += sum(C['rule']['_chance'])
    N = sum(len(h) for h in hb); res = dict(prereg='docs/proto/recal/PREREG_RECAL1.md §5 H3 + amendment 2', winner=winner(),
                                            scope='CN factor and soak-in only; impervious source and crossings as deployed', storms=storms,
                                            missing_d=[s for s in cat if s not in R['d']], missing_w=[s for s in cat if s not in R['w']], n_sites=N)
    if N:
        d0 = (sum(h.sum() for h in hc) - sum(h.sum() for h in hb)) / N
        rng = np.random.default_rng(seed); dd = []
        for _ in range(boot):
            sel = rng.integers(0, len(storms), len(storms)); a = b = n = 0.0
            for i in sel:
                j = rng.integers(0, len(hb[i]), len(hb[i])); a += hc[i][j].sum(); b += hb[i][j].sum(); n += len(j)
            dd.append((a - b) / n if n else 0.0)
        lo = float(np.percentile(dd, 5))
        nmiss = len(set(res['missing_d']) | set(res['missing_w']))
        res.update(base_hits=float(sum(h.sum() for h in hb)), cand_hits=float(sum(h.sum() for h in hc)), delta_recall=float(d0), delta_recall_lower=lo,
                   rule_lift=dict(base=rb[0] / rb[1] if rb[1] else None, cand=rc[0] / rc[1] if rc[1] else None),
                   not_worse=bool(d0 >= -0.02), gain=bool(d0 >= 0.04 and lo > 0), left_out=nmiss, per_storm=per)
        res['verdict'] = 'incomplete' if nmiss > 8 else ('not worse' if d0 >= -0.02 else 'worse')
    json.dump(res, open(f'{OUT}/h3_result.json', 'w'), indent=1, default=float)
    print(json.dumps({k: res.get(k) for k in ('verdict', 'n_sites', 'base_hits', 'cand_hits', 'delta_recall', 'delta_recall_lower', 'not_worse', 'gain', 'rule_lift', 'missing_d', 'missing_w')}, indent=1, default=float))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['ids']: print('\n'.join(ids()), len(ids()))
    elif a[:2] == ['jobs', 'dev']: print(json.dumps(dev_jobs(int(a[2]) if len(a) > 2 else 0), indent=1))
    elif a[:2] == ['jobs', 'h1']: print(json.dumps(h1_jobs(), indent=1))
    elif a[:1] == ['dev']: dev()
    elif a[:1] == ['h1']: h1()
    elif a[:2] == ['plan', 'h2']: h2_plan()
    elif a[:1] == ['h2']: h2()
    elif a[:1] == ['h3']: h3()
    else: print(__doc__)
