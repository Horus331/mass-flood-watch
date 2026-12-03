"""Band coverage test readout (docs/proto/forecast/PREREG_BAND_COVERAGE.md + execution note of 3 Dec 2026; written before any band result).

    python proto/band_eval.py      # -> docs/proto/forecast/band_result.json

Normal = the deployed-arm runs of recalibration tier H2 (docs/proto/recal/h2_runs/rc1h2_d_<storm>/); dry / wet = docs/proto/forecast/band_runs/
band_{dry,wet}_<storm>/ (ARC I / ARC III on the same settings). Flag = the published rule (p_close >= 0.5): per-site hits from score_v2.json
(domains.box.rule._hits, sites in the same order across arms), flagged segment ids from flagged.json (union for normal + wet).
N = sites hit by normal; U = sites hit by normal or wet; D = sites hit by dry; F_N, F_U flagged segments; S = segments in the boxes.
Band useful if U - N >= 3 and added-site lift >= normal lift and F_U <= 2 F_N. Also reported without sites within 150 m of the 29 H1 sites.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
H2 = os.path.join(ROOT, 'docs/proto/recal/h2_runs'); BR = os.path.join(ROOT, 'docs/proto/forecast/band_runs')
OUT = os.path.join(ROOT, 'docs/proto/forecast/band_result.json')


def load(d):
    s = os.path.join(d, 'score_v2.json'); f = os.path.join(d, 'flagged.json')
    if not (os.path.exists(s) and os.path.exists(f)): return None
    b = json.load(open(s))['domains']['box']
    return dict(ids=[x['id'] for x in b['sites']], hits=np.asarray(b['rule']['_hits'], float), k=int(b['rule']['k']), S=int(b['n_segments']),
                flagged=set(json.load(open(f))['segments']))


def readout(rows, n_sites):
    N = sum(float(r['n'].sum()) for r in rows); U = sum(float(np.maximum(r['n'], r['w']).sum()) for r in rows); D = sum(float(r['d'].sum()) for r in rows)
    FN = sum(len(r['fn']) for r in rows); FU = sum(len(r['fn'] | r['fw']) for r in rows); S = sum(r['S'] for r in rows)
    lift_n = (N / n_sites) / (FN / S) if FN and n_sites else None
    lift_add = ((U - N) / n_sites) / ((FU - FN) / S) if FU > FN and n_sites else None
    useful = bool(U - N >= 3 and lift_add is not None and lift_n is not None and lift_add >= lift_n and FU <= 2 * FN)
    return dict(sites=n_sites, N=N, U=U, D=D, added_sites=U - N, F_N=FN, F_U=FU, S=S, flags_ratio=round(FU / FN, 3) if FN else None,
                normal_lift=lift_n, added_site_lift=lift_add, dry_keeps_share_of_normal=(D / N) if N else None, band_useful=useful)


def main():
    import score_v2 as SV
    import recal_eval as RE
    storms = [s for s in SV.HELDOUT + SV.NEW16]
    rows, rows_x, per, missing = [], [], {}, []
    # H1 sites for the 150 m exclusion (same construction as recal_eval.h2_excl)
    h1 = []
    for s in RE.DM.OOS:
        xy = RE.site_xy(s)
        for i in RE.DM.oos_sites(s) or []: h1 += [xy.get(j) or RE.REMOVED_LABELS[j] for j in i.split('+')]
    h1 = np.radians(np.array(h1))

    def near(lon, lat):
        a, b = np.radians(lon), np.radians(lat)
        h = np.sin((h1[:, 1] - b) / 2) ** 2 + np.cos(b) * np.cos(h1[:, 1]) * np.sin((h1[:, 0] - a) / 2) ** 2
        return bool((2 * 6371000 * np.arcsin(np.sqrt(h)) <= 150.0).any())
    n_all = n_x = 0
    for s in storms:
        A = {'n': load(os.path.join(H2, f'rc1h2_d_{s}')), 'd': load(os.path.join(BR, f'band_dry_{s}')), 'w': load(os.path.join(BR, f'band_wet_{s}'))}
        if any(v is None for v in A.values()): missing.append(s); continue
        if not (A['n']['ids'] == A['d']['ids'] == A['w']['ids']): raise SystemExit(f'{s}: site lists differ between arms')
        r = dict(n=A['n']['hits'], d=A['d']['hits'], w=A['w']['hits'], fn=A['n']['flagged'], fw=A['w']['flagged'], S=A['n']['S'])
        rows.append(r); n_all += len(r['n'])
        per[s] = dict(sites=len(r['n']), N=float(r['n'].sum()), U=float(np.maximum(r['n'], r['w']).sum()), D=float(r['d'].sum()),
                      F_N=len(r['fn']), F_U=len(r['fn'] | r['fw']), k_normal=A['n']['k'], k_wet=A['w']['k'])
        xy = RE.site_xy(s); keep = [k for k, i in enumerate(A['n']['ids']) if not any(near(*xy[j]) for j in i.split('+'))]
        if keep:
            rows_x.append(dict(r, n=r['n'][keep], d=r['d'][keep], w=r['w'][keep])); n_x += len(keep)
    res = dict(prereg='docs/proto/forecast/PREREG_BAND_COVERAGE.md (+ execution note 3 Dec 2026)', normal='deployed (recalibration round 1 not adopted)',
               storms=[s for s in storms if s not in missing], missing=missing, all=readout(rows, n_all), excl150=readout(rows_x, n_x), per_storm=per)
    res['verdict'] = 'incomplete' if missing else ('band useful' if res['all']['band_useful'] else 'band not useful')
    json.dump(res, open(OUT, 'w'), indent=1, default=float)
    print(json.dumps({k: res[k] for k in ('verdict', 'missing', 'all', 'excl150')}, indent=1, default=float))


if __name__ == '__main__':
    main()
