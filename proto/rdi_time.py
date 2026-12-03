"""Responder-delay index over the whole storm (docs/proto/network/RDI_DEFINITION.md addendum 1, fixed before any number).

    python proto/rdi_time.py d3_sep2023_t2 d3_sep2021_t2   # -> docs/proto/network/rdi_time_<run>.json, fig/rdi_time.png
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE)
import resilience as RS
import split_net as SN_
OUT = os.path.join(ROOT, 'docs', 'proto', 'network'); SEGS = os.path.join(ROOT, 'docs', 'graph_segments.json')
SV = ('fire_station', 'hospital', 'police')


def run(name):
    d = os.path.join(ROOT, 'docs', 'proto', 'turing', name)
    summ, S, inbox, hours, D, props, P = RS.load_inputs(d, SEGS); D[:, ~inbox] = 0; hours = np.asarray(hours, float); T = len(hours)
    dt = np.gradient(hours) if T > 1 else np.full(T, 0.5)
    if T > 1: dt[0] = (hours[1] - hours[0]) / 2; dt[-1] = (hours[-1] - hours[-2]) / 2
    net = RS.Net(S); geom = RS.seg_geometry(S); n = net.n
    fac = json.load(open(os.path.join(ROOT, 'docs', 'network', 'facilities.json')))['facilities']; FS = RS.snap_facilities(fac, geom)
    bseg, _, bpop, _, _ = RS.assign_blocks(RS.BLOCKS, P, summ['box_epsg26986'])
    ctx = SN_.setup(S, P, D, inbox, np.load(os.path.join(d, 'hmax_cm.npz'))['hmax_cm']); bpt = SN_.block_points(P, summ['box_epsg26986'])
    G0 = net.graph(np.ones(n)); T0 = {s: RS.access_minutes(net, G0, FS[s])[bseg] for s in SV}
    ser = {s: dict(rdi=np.zeros(T), delayed=np.zeros(T), exposure=np.zeros(T)) for s in SV}; ncl = np.zeros(T, int); key0 = None
    for k in range(T):
        mult, _ = RS.speed_mult(D[k].astype(float), RS.CLOSE_CM); closed = inbox & ~np.isfinite(mult); ncl[k] = closed.sum()
        key = np.round(np.where(np.isfinite(mult), mult, -1), 2).tobytes()
        if key != key0:
            SNet, GS, multS, bn, onst = SN_.frame(net, ctx, closed, mult, bpt); cur = {}
            for s in SV:
                L = RS.ACCESS_MIN[s]; T1 = RS.access_minutes(SNet, GS, [j for j in FS[s] if np.isfinite(multS[j])])[bn]
                T1 = np.where(onst, np.inf, T1); dry_ok = np.isfinite(T0[s]); noroute = dry_ok & ~np.isfinite(T1)
                Dm = np.where(dry_ok & np.isfinite(T1), T1 - T0[s], 0.0); cap = np.where(noroute, 3 * L, np.minimum(Dm, 3 * L))
                w = np.where(dry_ok, bpop, 0.0); dl = noroute | (Dm > 0.5)
                cur[s] = (float((w * cap).sum() / w.sum() / L), float(w[dl].sum()), float((w * cap).sum()))
            key0 = key
        for s in SV: ser[s]['rdi'][k], ser[s]['delayed'][k], ser[s]['exposure'][k] = cur[s]
    wet = ncl > 0; out = dict(definition='docs/proto/network/RDI_DEFINITION.md addendum 1', access_closure='split at the flooded stretch', run=name, frames=T, hours_with_closures=float(dt[wet].sum()), services={})
    for s in SV:
        r = ser[s]; H = float((r['delayed'] * dt).sum()); X = float((r['exposure'] * dt).sum())
        out['services'][s] = dict(limit_min=RS.ACCESS_MIN[s], rdi_peak=round(float(r['rdi'].max()), 4), rdi_peak_h=round(float(hours[int(np.argmax(r['rdi']))]), 2),
                                  hours_rdi_ge_0_01=round(float(dt[r['rdi'] >= 0.01].sum()), 1),
                                  rdi_mean_over_hours_with_closures=round(float((r['rdi'] * dt)[wet].sum() / max(dt[wet].sum(), 1e-9)), 4),
                                  delayed_person_hours=round(H), exposure_person_minute_hours=round(X), avg_extra_min_of_delayed=round(X / max(H, 1e-9), 2))
    out['series'] = dict(t_h=[round(float(h), 2) for h in hours], **{s: [round(float(v), 4) for v in ser[s]['rdi']] for s in SV})
    json.dump(out, open(f'{OUT}/rdi_time_{name}.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'series'}, indent=1)); return out


def figure(res):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    lab = {'d3_sep2023_t2': '11 Sep 2023 (calibration storm)', 'd3_sep2021_t2': '1–2 Sep 2021 (held-out storm)'}
    col = {'fire_station': '#c0602e', 'hospital': '#2a6fb0', 'police': '#5b8c3a'}; nm = {'fire_station': 'Fire (8 min)', 'hospital': 'Hospital (30 min)', 'police': 'Police (4 min)'}
    fig, axes = plt.subplots(1, len(res), figsize=(12, 3.8), sharey=True)
    for ax, (run, o) in zip(np.atleast_1d(axes), res.items()):
        t = np.asarray(o['series']['t_h'])
        for s in SV: ax.plot(t, o['series'][s], color=col[s], lw=2, label=nm[s])
        ax.set_title(lab[run], fontsize=11); ax.set_xlabel('Hours from the start of the model window', fontsize=9); ax.spines[['top', 'right']].set_visible(False)
        ax.set_xlim(0, 48); ax.grid(axis='y', color='#e6e4df', lw=0.8)
    np.atleast_1d(axes)[0].set_ylabel('Responder-delay index'); np.atleast_1d(axes)[0].legend(fontsize=8, frameon=False)
    fig.suptitle('How long responders are delayed during the storm, District 3 (0 = no delay; 1 = a full time limit added per resident)', fontsize=11)
    fig.text(0.01, 0.005, 'Sources: Mass Flood Watch whole-District model runs; 2020 Census residents; limits Carr et al. 2009, NFPA 1710 (2020), Chung et al. 2024; delay as in Ganin et al. 2017.',
             fontsize=7, color='#555')
    fig.tight_layout(rect=(0, 0.03, 1, 0.94)); os.makedirs(f'{OUT}/fig', exist_ok=True); fig.savefig(f'{OUT}/fig/rdi_time.png', dpi=300)


if __name__ == '__main__':
    res = {r: run(r) for r in sys.argv[1:]}
    if res: figure(res)
