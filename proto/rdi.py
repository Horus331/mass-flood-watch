"""Responder-delay index (docs/proto/network/RDI_DEFINITION.md, fixed 70c338c661 before any number).

    python proto/rdi.py d3_sep2023_t2 d3_sep2021_t2     # -> docs/proto/network/rdi_<run>.json, fig/rdi_extra_minutes.png
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE)
import resilience as RS
import split_net as SN_
OUT = os.path.join(ROOT, 'docs', 'proto', 'network'); SEGS = os.path.join(ROOT, 'docs', 'graph_segments.json')
NAMES = {'fire_station': 'Fire (8 min)', 'hospital': 'Hospital / ambulance (30 min)', 'police': 'Police (4 min)'}


def run(run):
    d = os.path.join(ROOT, 'docs', 'proto', 'turing', run)
    summ, S, inbox, hours, D, props, P = RS.load_inputs(d, SEGS); D[:, ~inbox] = 0
    k = int(np.argmax(summ['closed_per_frame'])); mult, _ = RS.speed_mult(D[k].astype(float), RS.CLOSE_CM)
    closed = inbox & ~np.isfinite(mult)
    net = RS.Net(S); geom = RS.seg_geometry(S); n = net.n
    fac = json.load(open(os.path.join(ROOT, 'docs', 'network', 'facilities.json')))['facilities']; FS = RS.snap_facilities(fac, geom)
    BA = RS.assign_blocks(RS.BLOCKS, P, summ['box_epsg26986']); bseg, _, bpop, _, _ = BA
    # access with closed segments split at their flooded stretch (Mo's yes 3 Dec 2026; split_net.py)
    ctx = SN_.setup(S, P, D, inbox, np.load(os.path.join(d, 'hmax_cm.npz'))['hmax_cm'])
    SNet, GS, multS, bn, onst = SN_.frame(net, ctx, closed, mult, SN_.block_points(P, summ['box_epsg26986']))
    G0 = net.graph(np.ones(n)); G = net.graph(mult); out = dict(definition='docs/proto/network/RDI_DEFINITION.md', run=run, frame=k,
                                                              frame_h=float(hours[k]), closed_segments=int(closed.sum()),
                                                              residents=round(float(bpop.sum())), access_closure='split at the flooded stretch', services={})
    extra = {}
    for s, L in RS.ACCESS_MIN.items():
        T0 = RS.access_minutes(net, G0, FS[s])[bseg]
        T = RS.access_minutes(SNet, GS, [j for j in FS[s] if np.isfinite(multS[j])])[bn]
        T = np.where(onst, np.inf, T)
        dry_ok = np.isfinite(T0)
        noroute = dry_ok & ~np.isfinite(T)
        Dm = np.where(dry_ok & np.isfinite(T), T - T0, np.nan)
        capped = np.where(noroute, 3 * L, np.minimum(np.nan_to_num(Dm, nan=0.0), 3 * L))
        w = np.where(dry_ok, bpop, 0.0)
        aff = np.isfinite(Dm) & (Dm > 0.5)
        pw = lambda m: float(bpop[m].sum())
        def wq(x, ww, q):
            o = np.argsort(x); c = np.cumsum(ww[o]); return float(x[o][np.searchsorted(c, q * c[-1])]) if len(x) else None
        out['services'][s] = dict(
            limit_min=L, RDI=round(float((w * capped).sum() / w.sum() / L), 5),
            residents_with_delay=round(pw(aff)), share_with_delay=round(pw(aff) / w.sum(), 4),
            extra_min_median_among_delayed=round(wq(Dm[aff], bpop[aff], 0.5), 2) if aff.any() else None,
            extra_min_p90_among_delayed=round(wq(Dm[aff], bpop[aff], 0.9), 2) if aff.any() else None,
            pushed_over_limit=round(pw((T0 <= L) & (T > L))), no_route=round(pw(noroute)),
            residents_beyond_search_dry=round(pw(~dry_ok)))
        extra[s] = (Dm[aff], bpop[aff], pw(noroute))
    os.makedirs(OUT, exist_ok=True); json.dump(out, open(f'{OUT}/rdi_{run}.json', 'w'), indent=1); print(json.dumps(out, indent=1))
    return out, extra


def figure(res):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.0))
    lab = {'d3_sep2023_t2': '11 Sep 2023 (calibration storm)', 'd3_sep2021_t2': '1–2 Sep 2021 (held-out storm)'}
    col = {'d3_sep2023_t2': '#2a6fb0', 'd3_sep2021_t2': '#c0602e'}
    edges = [0.5, 2, 5, 10, 20, np.inf]; names = ['0.5–2', '2–5', '5–10', '10–20', '> 20', 'no\nroute']
    for ax, s in zip(axes, ['fire_station', 'hospital', 'police']):
        x0 = np.arange(len(names)); wbar = 0.38
        for i, (run, (out, ex)) in enumerate(res.items()):
            x, w, nr = ex[s]; h = [w[(x >= edges[j]) & (x < edges[j + 1])].sum() for j in range(len(edges) - 1)] + [nr]
            ax.bar(x0 + (i - 0.5) * wbar, np.array(h) / 1000, wbar, color=col[run], label=lab[run])
        ax.set_xticks(x0, names, fontsize=9); ax.set_title(NAMES[s], fontsize=11)
        ax.set_xlabel('Extra travel minutes at the storm peak', fontsize=9); ax.spines[['top', 'right']].set_visible(False)
    axes[0].set_ylabel('Residents (thousands)'); axes[0].legend(fontsize=8, frameon=False)
    fig.suptitle('How much longer responders take to reach residents at the storm peak, District 3', fontsize=11)
    fig.text(0.01, 0.005, 'Sources: Mass Flood Watch whole-District model runs; 2020 Census residents; service limits Carr et al. 2009, NFPA 1710 (2020), '
             'Chung et al. 2024; delay as in Ganin et al. 2017.', fontsize=7, color='#555')
    fig.tight_layout(rect=(0, 0.03, 1, 0.95)); os.makedirs(f'{OUT}/fig', exist_ok=True); fig.savefig(f'{OUT}/fig/rdi_extra_minutes.png', dpi=300)


if __name__ == '__main__':
    res = {r: run(r) for r in sys.argv[1:]}
    if res: figure(res)
