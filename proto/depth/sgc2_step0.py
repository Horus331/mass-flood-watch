"""SGC2 step 0 (docs/proto/depth/PREREG_SGC2.md): channels30 width and depth at the DEPTH1 gauges and the HWM2010 marks.

    HF_TOKEN=... python proto/depth/sgc2_step0.py   -> docs/proto/depth/SGC2_STEP0.json and SGC2_STEP0.md
Read only: no model run, no setting changed.
"""
import csv, json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
RES, NEAR = 20.0, 60.0


def load_grid():
    from huggingface_hub import hf_hub_download
    import w9_lisflood as W
    tok = os.environ.get('HF_TOKEN')
    D = np.load(hf_hub_download(W.REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=tok))
    M = json.load(open(hf_hub_download(W.REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=tok)))
    return {k: D[k] for k in ('chan', 'width', 'depth', 'area') if k in D.files}, M


def sampler(G, M):
    from pyproj import Transformer
    tg = Transformer.from_crs(4326, 26986, always_xy=True); x0, y0, x1, y1 = M['box']; r = float(M['res_m']); n = int(np.ceil(NEAR / r))
    def at(lon, lat):
        x, y = tg.transform(lon, lat); i = int((y1 - y) // r); j = int((x - x0) // r)
        best = None
        for di in range(-n, n + 1):
            for dj in range(-n, n + 1):
                a, b = i + di, j + dj
                if 0 <= a < G['chan'].shape[0] and 0 <= b < G['chan'].shape[1] and G['chan'][a, b]:
                    d = r * np.hypot(di, dj)
                    if d <= NEAR and (best is None or d < best[0]): best = (d, a, b)
        if best is None: return None
        _, a, b = best; W_, D_ = float(G['width'][a, b]), float(G['depth'][a, b])
        return dict(dist_m=round(best[0], 1), width_m=round(W_, 2), depth_m=round(D_, 2), frac=round(min(W_ / RES, 1.0), 3),
                    burn_m=round(D_ * min(W_ / RES, 1.0), 3), area_km2=round(float(G['area'][a, b]), 1) if 'area' in G else None)
    return at


def spearman(a, b):
    from scipy.stats import spearmanr
    r = spearmanr(a, b); return float(r.correlation if hasattr(r, 'correlation') else r[0])


def main():
    G, M = load_grid(); at = sampler(G, M)
    D1 = json.load(open(os.path.join(ROOT, 'docs/proto/depth/DEPTH1.json')))['pairs_list']; pairs = []
    for p in D1:
        gs = {g['site']: g for g in json.load(open(os.path.join(ROOT, f"docs/proto/obs/gauges_{p['storm']}.json")))['gauges']}
        g = gs.get(p['site']); c = at(g['lon'], g['lat']) if g else None
        pairs.append(dict(p, ratio=max(p['model_rise'], 0.01) / max(p['obs_rise'], 0.01), zero=p['model_rise'] < 0.05 and p['obs_rise'] >= 0.3, cell=c))
    ok = [p for p in pairs if p['cell']]
    rho = spearman([p['ratio'] for p in ok], [p['cell']['frac'] for p in ok]) if len(ok) > 2 else None
    zero = [p for p in ok if p['zero']]; zero_narrow = all(p['cell']['frac'] < 0.5 for p in zero) if zero else None
    H = json.load(open(os.path.join(ROOT, 'docs/proto/depth/HWM2010.json')))['marks']; coords = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/depth/ofr2010_d3.csv'))): coords[(r['source'], r['hwm_id'])] = (float(r['lon']), float(r['lat']))
    marks = []
    for m in H:
        c = coords.get((m['source'], m['hwm_id'])); cell = at(*c) if c else None
        marks.append(dict(hwm_id=m['hwm_id'], river=m['river'], err=m['wse_error_m'], cell=cell))
    mk = [m for m in marks if m['cell']]
    if len(mk) > 2:
        x = np.array([m['cell']['burn_m'] for m in mk]); y = np.array([m['err'] for m in mk]); A = np.vstack([x, np.ones_like(x)]).T
        slope = float(np.linalg.lstsq(A, y, rcond=None)[0][0]); rr = float(np.corrcoef(x, y)[0, 1])
    else: slope = rr = None
    verdict = 'geometry explains the small-stream misses' if (rho is not None and rho >= 0.5 and zero_narrow) else 'not explained by channel drawing: SGC2 stops, VOL1 next'
    out = dict(prereg='docs/proto/depth/PREREG_SGC2.md', pairs_with_cell=len(ok), pairs=len(pairs), spearman_ratio_vs_frac=rho,
               zero_rise_pairs=len(zero), zero_rise_all_narrow=zero_narrow, hwm_marks_with_cell=len(mk), hwm_err_vs_burn=dict(slope=slope, r=rr),
               verdict=verdict, pair_rows=pairs, mark_rows=marks)
    json.dump(out, open(os.path.join(ROOT, 'docs/proto/depth/SGC2_STEP0.json'), 'w'), indent=1)
    L = ['# SGC2 step 0: channel width at the gauges and marks (proto/depth/sgc2_step0.py)', '', f'Verdict: **{verdict}**', '',
         f'- Check 1: Spearman(model/observed rise, min(W/20,1)) = {rho if rho is None else round(rho, 2)} over {len(ok)} of {len(pairs)} pairs (needs 0.5 or more).',
         f'- Check 2: zero-rise pairs {len(zero)}, all with W/20 < 0.5: {zero_narrow}.',
         f'- Reported: HWM2010 error vs burn depth over {len(mk)} marks: slope {slope if slope is None else round(slope, 2)}, r {rr if rr is None else round(rr, 2)} (primary arm had no inflow).', '',
         '| gauge | storm | km2 | obs rise | model rise | width m | W/20 | burn m |', '|---|---|---|---|---|---|---|---|']
    L += [f"| {p['name'][:32]} | {p['storm']} | {p['drain_km2']} | {p['obs_rise']} | {p['model_rise']} | {p['cell']['width_m'] if p['cell'] else '-'} | "
          f"{p['cell']['frac'] if p['cell'] else '-'} | {p['cell']['burn_m'] if p['cell'] else '-'} |" for p in sorted(pairs, key=lambda p: p['drain_km2'])]
    open(os.path.join(ROOT, 'docs/proto/depth/SGC2_STEP0.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:8]))


if __name__ == '__main__':
    main()
