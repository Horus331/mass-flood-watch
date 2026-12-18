"""LIT1 (docs/proto/lit/PREREG_LIT1.md): the local half.  Read only; no model run, no model change.

Reads the deployed held-out runs' per-segment p_close and peak depth (docs/proto/lit/segpd/<run>/segpd.json, from proto/lit/segpd_dump.py
on Turing) and, as proto/static_compare.py does, the segment universe, road points and label sites of the local parity catalogue run.
Then scores test A (closure depth 15/30/50 cm), test B (match-distance curve) and test C (model depth inside H x V x C classes).

    python proto/lit/lit_eval.py                 -> docs/proto/lit/LIT1.json and LIT1.md
    python proto/lit/lit_eval.py --dry-catalogue  (code check on the catalogue model's own p/depth; prints only, writes nothing)
    python proto/lit/lit_eval.py --selftest
"""
import argparse, json, math, os, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto')); sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing'))
import inlets_plan as IP
CAT = os.path.join(ROOT, 'docs/proto/parity/catalog'); SEGPD = os.path.join(ROOT, 'docs/proto/lit/segpd')
DEP = os.path.join(ROOT, 'docs/proto/inflow/inflow_v1'); OUT = os.path.join(ROOT, 'docs/proto/lit')
HELD = tuple(IP.DECISION); DEV = ('sep2023', 'aug2021'); SEEDS = 5; NBOOT = 2000; LINK = 150.0
DEPTHS = (0.15, 0.30, 0.50); RADII = (0, 20, 30, 50, 100, 150); ALPHA = 50.0; DBINS = (0.0, 0.15, 0.30)
CHECK_NOTE = ('The pre-registered check did not pass exactly, so every comparison below is against this re-read of the deployed model, on the '
              'same sites: aug2026 scores 1 site more here (written record AUG2026-X01 matches road segment 22328 within 30 m on the catalogue '
              'road geometry, which the deployed run scored as a miss), and sep2018 has 2 more road segments here (3097 vs 3095; same hits). '
              'Official deployed figures stay 23/98 and 33/123.')
PHI = np.vectorize(lambda z: 0.5 * (1.0 + math.erf(z / math.sqrt(2.0))))


def masks(key, k, n):
    out = []
    for s in range(SEEDS):
        o = np.lexsort((np.random.default_rng(s).random(n), -key)); f = np.zeros(n, bool); f[o[:k]] = True; out.append(f)
    return out


def hits(M, sites):
    return float(np.mean([sum(bool(f[g].any()) for g in sites) for f in M])) if sites else 0.0


def dbin(d):
    d = np.asarray(d, float); return np.where(d <= 0, 0, np.where(d <= DBINS[1], 1, np.where(d <= DBINS[2], 2, 3)))


def hclass(b6, edges):
    b6 = np.asarray(b6, float); return np.where(b6 <= 0, 0, 1 + np.searchsorted(edges, b6, side='right').clip(0, 2))


def cell_share(train, edges):
    """train: list of (b6, depth, y) -> 16-cell smoothed closure share (pooled share as prior, weight ALPHA)."""
    Y = np.zeros(16); N = np.zeros(16)
    for b6, d, y in train:
        c = hclass(b6, edges) * 4 + dbin(d); np.add.at(N, c, 1); np.add.at(Y, c, y.astype(float))
    base = Y.sum() / max(1.0, N.sum()); return (Y + ALPHA * base) / (N + ALPHA)


def selftest():
    assert list(dbin([0, 0.1, 0.2, 0.4])) == [0, 1, 2, 3]
    assert list(hclass([0, 1, 2, 3], np.array([1.5, 2.5]))) == [0, 1, 2, 3]
    sh = cell_share([(np.array([0, 3.0]), np.array([0, 0.5]), np.array([False, True]))], np.array([1.0, 2.0]))
    assert sh[3 * 4 + 3] > sh[0], sh
    M = masks(np.array([3.0, 2.0, 1.0]), 1, 3); assert all(m.tolist() == [True, False, False] for m in M)
    assert abs(PHI(0.0) - 0.5) < 1e-12
    print('lit_eval selftest ok')


_NBI = None


def nbi_flags(r):
    """PREREG_LIT2.md test D: number of NBI condition flags (0-4) for one structure row."""
    def num(v):
        try: return int(v)
        except (TypeError, ValueError): return None
    w, sc, ch, yr = num(r['waterway_71']), num(r['scour_113']), num(r['channel_61']), num(r['year'])
    return int(w is not None and w <= 5) + int(sc is not None and sc <= 3) + int(ch is not None and ch <= 4) + int(yr is not None and 1700 < yr < 1950)


def nbi_mult(px, py, pidx, n, maxd=60.0):
    global _NBI
    from scipy.spatial import cKDTree
    if _NBI is None:
        NB = json.load(open(os.path.join(ROOT, 'docs/network/nbi_ma.json'))); C = NB['columns']
        rows = [dict(zip(C, r)) for r in NB['rows'] if str(dict(zip(C, r))['waterway_71']).strip() not in ('', 'N')]
        from pyproj import Transformer
        tr = Transformer.from_crs(4326, 26986, always_xy=True)
        x, y = tr.transform(np.array([r['lon'] for r in rows]), np.array([r['lat'] for r in rows]))
        _NBI = (cKDTree(np.column_stack([x, y])), np.array([nbi_flags(r) for r in rows]))
    T, K = _NBI; d, j = T.query(np.column_stack([px, py]))
    best = np.full(n, np.inf); kk = np.zeros(n, int)
    for i in np.argsort(-d):            # nearest last wins
        best[pidx[i]] = min(best[pidx[i]], d[i])
        if d[i] <= best[pidx[i]]: kk[pidx[i]] = K[j[i]]
    has = best <= maxd; kk = np.where(has, kk, 0)
    return 1.0 + 0.5 * kk, has


def load(audit, dry):
    os.environ['SCORE_AUDIT'] = str(audit)
    import importlib, score_v2 as S, bench_v3 as B
    importlib.reload(S)
    from scipy.spatial import cKDTree
    H = json.load(open(os.path.join(ROOT, 'docs/proto/scoring/benchmark_v3.json')))['tuning']['thresholds']['Hstar']
    SF = json.load(open(os.path.join(ROOT, 'docs/proto/static/static_flags.json')))['categories'].get('fema_sfha', {})
    runs = {d.split('_')[0]: d for d in os.listdir(CAT)}; out = {}
    for s in HELD + DEV:
        d = runs[s]; R = S.load_run(os.path.join(CAT, d), s); n = len(R['seg'])
        if dry: p, dep, nd = R['p'].astype(float), R['depth'].astype(float), n
        else:
            J = json.load(open(os.path.join(SEGPD, f'inf1_{d}_base', 'segpd.json'))); nd = J['n_segments']
            m = dict(zip(J['segment'], zip(J['p'], J['depth'])))
            p = np.array([m.get(int(x), (0.0, 0.0))[0] for x in R['seg']]); dep = np.array([m.get(int(x), (0.0, 0.0))[1] for x in R['seg']])
        labs = {l['key']: l for l in R['labels']}; mk = [k for k, v in R['matches'].items() if k in labs]
        cl = S.link_clusters(np.array([[labs[k]['x'], labs[k]['y']] for k in mk]).reshape(-1, 2), LINK)
        groups = [[mk[i] for i in np.nonzero(cl == c)[0]] for c in (np.unique(cl) if len(cl) else [])]
        sites = [sorted({x for k in g for x in R['matches'][k]}) for g in groups]
        xy = [np.array([[labs[k]['x'], labs[k]['y']] for k in g]) for g in groups]
        fx = B.features(os.path.join(CAT, d), s, R['seg']); sf = np.array([float(SF.get(str(int(x)), 0.0)) for x in R['seg']])
        b6 = (sf / 100.0 + (fx['hand'] <= H)) * fx['vuln'] * np.log10(1 + fx['aadt'])
        y = np.zeros(n, bool)
        for g in sites: y[g] = True
        nb_m, nb_has = nbi_mult(R['px'], R['py'], R['pidx'], n)
        dj = None if dry else json.load(open(os.path.join(DEP, f'inf1_{d}_base', 'score_v2.json' if audit == 0 else f'score_v2_audit{audit}.json')))['domains']['box']
        out[s] = dict(n=n, nd=nd, p=p, depth=dep, sites=sites, xy=xy, b6=b6, y=y, tree=cKDTree(np.column_stack([R['px'], R['py']])),
                      pidx=R['pidx'], px=R['px'], py=R['py'], dep=dj, S=S,
                      hsf=(sf / 100.0 + (fx['hand'] <= H)), vx=fx['vuln'] * np.log10(1 + fx['aadt']), nbm=nb_m, nbhas=nb_has)
    return out


def score(D):
    S = next(iter(D.values()))['S']; A = {}; Bc = {}; C = {}; per = {}
    # test C: per storm cell shares fitted on the other storms
    for s in HELD + DEV: D[s]['k3'] = int(round(0.03 * D[s]['n']))
    for s in HELD:
        r = D[s]; n = r['n']; k3 = r['k3']; key0 = S.rank_key(r['p'], r['depth']); M0 = masks(key0, k3, n)
        row = dict(sites=len(r['sites']), n=n, nd=r['nd'], k3=k3, model3=hits(M0, r['sites']), rule_k=int((r['p'] >= 0.5).sum()))
        if r['dep'] is not None: row.update(dep_sites=int(r['dep']['n_sites']), dep3=float(r['dep']['shares']['0.03']['site_hits']), dep_rule_k=int(r['dep']['rule']['k']))
        m = [len(g) for g in r['sites']]
        row['chance3'] = float(S.chance_hit(n, k3, m).sum()) if m else 0.0
        for t in DEPTHS:      # test A
            pt = PHI((r['depth'] - t) / 0.10); pt = np.where(r['depth'] > 0, pt, 0.0); fl = pt >= 0.5
            row[f'A{t:g}_3'] = hits(masks(S.rank_key(pt, r['depth']), k3, n), r['sites']); row[f'A{t:g}_rk'] = int(fl.sum())
            row[f'A{t:g}_rh'] = hits([fl], r['sites'])
            row[f'A{t:g}_rch'] = float(S.chance_hit(n, int(fl.sum()), m).sum()) if m and fl.sum() else 0.0
        for rad in RADII:     # test B: same sites and flags, match radius r
            segs = []
            for P in r['xy']:
                if rad == 0: ix = r['tree'].query(P)[1]; ix = np.atleast_1d(ix)
                else: ix = np.array(sorted({j for q in r['tree'].query_ball_point(P, rad) for j in q}), int)
                segs.append(sorted(set(r['pidx'][ix].tolist())) if len(ix) else [])
            row[f'B{rad}_3'] = hits(M0, [g for g in segs]) if segs else 0.0
            mm = [max(1, len(g)) for g in segs]; row[f'B{rad}_ch'] = float(S.chance_hit(n, k3, mm).sum()) if mm else 0.0
        pc = []
        for f in M0:          # partial credit: nearest flagged road point per site
            fp = f[r['pidx']]
            if not fp.any() or not r['xy']: pc.append(0.0); continue
            from scipy.spatial import cKDTree
            T = cKDTree(np.column_stack([r['px'][fp], r['py'][fp]]))
            pc.append(sum(float(np.clip((150.0 - T.query(P)[0].min()) / 130.0, 0, 1)) for P in r['xy']))
        row['Bpartial'] = float(np.mean(pc))
        others = [o for o in HELD + DEV if o != s]   # test C
        nz = np.concatenate([D[o]['b6'][D[o]['b6'] > 0] for o in others]); edges = np.quantile(nz, [1 / 3, 2 / 3]) if len(nz) else np.array([1.0, 2.0])
        sh = cell_share([(D[o]['b6'], D[o]['depth'], D[o]['y']) for o in others], edges)
        cc = sh[hclass(r['b6'], edges) * 4 + dbin(r['depth'])]
        keyc = cc * 1e6 + S.rank_key(r['p'], r['depth']) / 1e5
        row['C3'] = hits(masks(keyc, k3, n), r['sites'])
        b6 = r['b6']; row['static3'] = hits(masks(b6, k3, n), r['sites'])
        row['Ds3'] = hits(masks(r['hsf'] * r['nbm'] * r['vx'], k3, n), r['sites'])          # test D (PREREG_LIT2.md)
        row['Dm3'] = hits(masks(S.rank_key(r['p'], r['depth'] * r['nbm']), k3, n), r['sites'])
        row['D_struct'] = int(r['nbhas'].sum()); row['D_flag'] = int((r['nbm'] > 1).sum())
        row['D_sites_struct'] = sum(1 for g in r['sites'] if r['nbhas'][g].any()); row['D_sites_flag'] = sum(1 for g in r['sites'] if (r['nbm'][g] > 1).any())
        per[s] = row
    return per


def boot(per, k1, k2=None, nb=NBOOT, seed=0):
    st = list(per); rng = np.random.default_rng(seed); v = []
    a = np.array([per[s][k1] - (per[s][k2] if k2 else 0) for s in st]); b = np.array([per[s]['sites'] for s in st], float)
    for _ in range(nb):
        i = rng.integers(0, len(st), len(st)); v.append(a[i].sum() / max(1, b[i].sum()))
    return [round(float(np.percentile(v, 2.5)), 4), round(float(np.percentile(v, 97.5)), 4)]


def summary(per):
    T = lambda k: sum(r[k] for r in per.values()); S_ = T('sites'); N = T('n')
    o = dict(storms=len(per), sites=S_, roads=N, model3=T('model3'), chance3=T('chance3'))
    o['A'] = {f'{t:g}': dict(rate3=T(f'A{t:g}_3') / S_, hits3=T(f'A{t:g}_3'), red_hits=T(f'A{t:g}_rh'), red_rate=T(f'A{t:g}_rh') / S_,
                             red_flagged_share=T(f'A{t:g}_rk') / N, red_lift=(T(f'A{t:g}_rh') / T(f'A{t:g}_rch')) if T(f'A{t:g}_rch') else None)
              for t in DEPTHS}
    o['B'] = {str(r): dict(rate3=T(f'B{r}_3') / S_, hits3=T(f'B{r}_3'), chance=T(f'B{r}_ch') / S_, lift=(T(f'B{r}_3') / T(f'B{r}_ch')) if T(f'B{r}_ch') else None)
              for r in RADII}
    o['B']['partial'] = dict(rate3=T('Bpartial') / S_, credit=T('Bpartial'))
    o['C'] = dict(rate3=T('C3') / S_, hits3=T('C3'), diff_vs_model_ci95=boot(per, 'C3', 'model3'), static3=T('static3') / S_)
    o['D'] = dict(static3=T('static3') / S_, Dstatic3=T('Ds3') / S_, Dstatic_ci95=boot(per, 'Ds3', 'static3'),
                  model3=T('model3') / S_, Dmodel3=T('Dm3') / S_, Dmodel_ci95=boot(per, 'Dm3', 'model3'),
                  roads_with_structure=T('D_struct'), roads_flagged=T('D_flag'), sites_with_structure=T('D_sites_struct'), sites_flagged=T('D_sites_flag'))
    return o


def check(per, dry):
    if dry: return True, []
    bad = [s for s, r in per.items() if r['n'] != r['nd'] or r['sites'] != r['dep_sites'] or abs(r['model3'] - r['dep3']) > 1e-9 or r['rule_k'] != r['dep_rule_k']]
    return not bad, bad


def fmt(x): return f'{100 * x:.1f} %'


def main(dry):
    res = {}
    for audit, name in ((0, 'published'), (1, 'published + written records')):
        per = score(load(audit, dry)); ok, bad = check(per, dry)
        res[name] = dict(check_ok=ok, check_failed_storms=bad, summary=summary(per),
                         per_storm={s: {k: v for k, v in r.items()} for s, r in per.items()})
    if dry:
        for k, v in res.items(): print(k, json.dumps(v['summary'])[:900])
        return
    json.dump(dict(prereg=['docs/proto/lit/PREREG_LIT1.md', 'docs/proto/lit/PREREG_LIT2.md'], made_by='proto/lit/lit_eval.py', results=res), open(os.path.join(OUT, 'LIT1.json'), 'w'), indent=1)
    L = ['# LIT1 results: closure depth, match distance, depth inside H x V x C classes', '',
         'Pre-registration: `PREREG_LIT1.md`. Deployed held-out runs, read only. No model change.', '', CHECK_NOTE, '']
    for name, v in res.items():
        s = v['summary']; L += [f'## {name} ({s["sites"]} sites, 23 storms)', '', f'- Check: {"passed" if v["check_ok"] else "FAILED " + str(v["check_failed_storms"])}.',
                                f'- Deployed model at 3 %: {s["model3"]:.1f}/{s["sites"]} = {fmt(s["model3"] / s["sites"])}; chance {fmt(s["chance3"] / s["sites"])}.', '',
                                '| closure depth | 3 % rate | red-line rate | roads at red line | red-line lift |', '|---|---|---|---|---|']
        L += [f'| {t} m | {fmt(a["rate3"])} | {fmt(a["red_rate"])} | {100 * a["red_flagged_share"]:.2f} % | {a["red_lift"]:.1f} |' if a['red_lift'] else
              f'| {t} m | {fmt(a["rate3"])} | {fmt(a["red_rate"])} | {100 * a["red_flagged_share"]:.2f} % | - |' for t, a in s['A'].items()]
        L += ['', '| match radius | 3 % rate | chance | lift |', '|---|---|---|---|']
        L += [f'| {r if r != "0" else "nearest road"}{" m" if r != "0" else ""} | {fmt(b["rate3"])} | {fmt(b["chance"])} | {b["lift"]:.1f} |' for r, b in s['B'].items() if r != 'partial']
        L += [f'| partial credit (1 at 20 m, 0 at 150 m) | {fmt(s["B"]["partial"]["rate3"])} | | |', '',
              f'- Test C, depth inside H x V x C classes: {s["C"]["hits3"]:.1f}/{s["sites"]} = {fmt(s["C"]["rate3"])} '
              f'(model {fmt(s["model3"] / s["sites"])}, static {fmt(s["C"]["static3"])}); difference from the model, 95 % interval '
              f'{100 * s["C"]["diff_vs_model_ci95"][0]:+.1f} to {100 * s["C"]["diff_vs_model_ci95"][1]:+.1f} points.', '']
    open(os.path.join(OUT, 'LIT1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
    L = ['# LIT2 test D results: bridge and culvert condition (NBI) as a multiplier', '', 'Pre-registration: `PREREG_LIT2.md`. Deployed held-out runs, read only. No model change.', '', CHECK_NOTE, '']
    for name, v in res.items():
        d = v['summary']['D']; S_ = v['summary']['sites']
        L += [f'## {name} ({S_} sites)', '', f"- Roads with an NBI structure over water within 60 m: {d['roads_with_structure']} (storm-summed); with one or more flags: {d['roads_flagged']}; "
              f"flood sites touching them: {d['sites_with_structure']} and {d['sites_flagged']}.",
              f"- Static H×V×C: {fmt(d['static3'])} -> {fmt(d['Dstatic3'])} with the NBI multiplier (95 % interval of the difference {100 * d['Dstatic_ci95'][0]:+.1f} to {100 * d['Dstatic_ci95'][1]:+.1f} points).",
              f"- Model: {fmt(d['model3'])} -> {fmt(d['Dmodel3'])} (95 % interval {100 * d['Dmodel_ci95'][0]:+.1f} to {100 * d['Dmodel_ci95'][1]:+.1f} points).", '']
    open(os.path.join(OUT, 'LIT2.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--dry-catalogue', action='store_true')
    a = ap.parse_args()
    selftest() if a.selftest else main(a.dry_catalogue)
