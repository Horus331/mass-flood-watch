"""P1 fine-grid benchmark: one-way nesting inputs and the convergence readout (docs/proto/finegrid/PREREG.md, Amendment 1).

    python proto/finegrid_nest.py flowlines --box L1                     # GitHub runner: NHDPlus HR flowlines around the run box
         -> docs/proto/finegrid/inputs/L1_flowlines.json  (w9 LF_FINE_CHAN: channels rasterised at the run grid)
         -> docs/proto/finegrid/inputs/L1_entries.json    (where mapped streams >= MIN_KM2 enter the run box)
    python proto/finegrid_nest.py gauges --storm sep2023                 # obs gauges of the storm + the entry points of its boxes
         -> docs/proto/finegrid/inputs/gauges_sep2023_nest.json           (LF_GAUGES of the 20 m District run: flow series at every entry)
    python proto/finegrid_nest.py inflows --box L1 --coarse <run out dir> --out <file>   # Turing, after the 20 m District run
    python proto/finegrid_nest.py selftest

The run box of every fine run is the lidar extent of proto/finegrid_dem.py (the PREREG box + 200 m on every side); the readouts use the
PREREG box only, so the 200 m margin keeps the edge (inflow points, free outflow) away from the roads that are scored.
"""
import os, sys, json, math, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
from finegrid_dem import BOXES, PAD
INP = os.path.join(ROOT, 'docs', 'proto', 'finegrid', 'inputs')
STORMS = {'sep2023': ['L1', 'L2'], 'aug2021': ['W1'], 'aug2023b': ['M1']}
MIN_KM2 = 0.5        # Amendment 1: streams draining >= 0.5 km2 enter as inflows (first-order streams; the box is ~2.4 km across)
DEDUPE_M = 250.0     # Amendment 1: > the 220 m block over which the 20 m run reports flow, so no two entries share a block
FETCH_PAD = 2000.0   # flowlines fetched this far beyond the run box (upstream geometry for the entries, nothing else)


def run_box(b):
    x0, y0, x1, y1 = BOXES[b]; return (x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD)


def bankfull(A):
    """Bieger et al. (2015) as sim/channels_grid.py and vt_inputs: width and depth (m) from the upstream area (km2)."""
    A = max(A, 0.01); return 2.70 * A ** 0.352 * ((A / 500.0) ** 0.15 if A > 500 else 1.0), 0.30 * A ** 0.213


def cmd_flowlines(a):
    import vt_inputs as V
    from pyproj import Transformer
    rb = run_box(a.box); x0, y0, x1, y1 = rb; fb = (x0 - FETCH_PAD, y0 - FETCH_PAD, x1 + FETCH_PAD, y1 + FETCH_PAD)
    svc = 'https://hydro.nationalmap.gov/arcgis/rest/services/NHDPlus_HR/MapServer'
    L = V.get(svc, dict(f='json')).json()['layers']
    net = [l for l in L if 'flowline' in l['name'].lower() and 'network' in l['name'].lower()]
    lid = (net or [l for l in L if 'flowline' in l['name'].lower()])[0]['id']
    w, s, e, n = V.lonlat_bbox(fb); feats = []; off = 0
    while True:
        r = V.get(f'{svc}/{lid}/query', dict(geometry=f'{w},{s},{e},{n}', geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects',
                                             outFields='*', returnGeometry='true', outSR=4326, f='geojson', resultOffset=off, resultRecordCount=2000))
        if r is None: raise SystemExit('NHDPlus HR query failed')
        q = r.json(); fs = q.get('features', []); feats += fs; off += len(fs)
        if len(fs) < 2000 and not q.get('properties', {}).get('exceededTransferLimit'): break
    if not feats: raise SystemExit('no flowlines')
    keys = {k.lower(): k for k in feats[0]['properties']}; ka = keys.get('totdasqkm'); kf = keys.get('ftype')
    to_m = Transformer.from_crs(4326, 26986, always_xy=True)
    LX = []
    for f in feats:
        g = f['geometry']; pr = f['properties']; A = float(pr.get(ka) or 0) if ka else 0.0
        parts = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
        for P in parts:
            xs, ys = to_m.transform([p[0] for p in P], [p[1] for p in P])
            LX.append(dict(a=round(A, 3), ft=int(pr.get(kf) or 0) if kf else 0, n=pr.get('GNIS_Name') or pr.get('gnis_name') or '',
                           xy=[[round(x, 1), round(y, 1)] for x, y in zip(xs, ys)]))
    E = entries(LX, rb)
    os.makedirs(INP, exist_ok=True)
    json.dump(dict(box=a.box, run_box=rb, fetch_box=fb, source=f'{svc}/{lid} (NHDPlus HR network flowlines, TotDASqKm = full upstream area)',
                   bankfull='Bieger et al. 2015: width 2.70 A^0.352, depth 0.30 A^0.213 (A km2), as channels30', lines=LX),
              open(f'{INP}/{a.box}_flowlines.json', 'w'), separators=(',', ':'))
    json.dump(dict(box=a.box, run_box=rb, min_km2=MIN_KM2, dedupe_m=DEDUPE_M, entries=E), open(f'{INP}/{a.box}_entries.json', 'w'), indent=1)
    print(a.box, len(LX), 'flowline parts;', len(E), 'entries:', [(round(e['area_km2'], 2), e['edge'], e['name']) for e in E])


def entries(LX, rb, min_km2=MIN_KM2, dedupe_m=DEDUPE_M):
    """vt_inputs.entry_points on the run box: where flowlines (digitised downstream) cross the edge from outside to inside."""
    from pyproj import Transformer
    inv = Transformer.from_crs(26986, 4326, always_xy=True); x0, y0, x1, y1 = rb; E = []
    ins = lambda p: x0 < p[0] < x1 and y0 < p[1] < y1
    for L in LX:
        if L['a'] < min_km2: continue
        P = L['xy']
        for a_, b_ in zip(P[:-1], P[1:]):
            if ins(a_) or not ins(b_): continue
            best = None
            for edge, v, ax in (('W', x0, 0), ('E', x1, 0), ('S', y0, 1), ('N', y1, 1)):
                if (a_[ax] - v) * (b_[ax] - v) > 0 or a_[ax] == b_[ax]: continue
                t = (v - a_[ax]) / (b_[ax] - a_[ax]); q = (a_[0] + t * (b_[0] - a_[0]), a_[1] + t * (b_[1] - a_[1]))
                if x0 - 1 <= q[0] <= x1 + 1 and y0 - 1 <= q[1] <= y1 + 1 and (best is None or t > best[0]): best = (t, q, edge)
            if best: E.append(dict(x=best[1][0], y=best[1][1], edge=best[2], area_km2=L['a'], name=L['n']))
    E.sort(key=lambda e: -e['area_km2']); keep = []
    for e in E:
        if all(math.hypot(e['x'] - k['x'], e['y'] - k['y']) > dedupe_m for k in keep): keep.append(e)
    return keep


def site_ids(box, E):
    out = []
    for i, e in enumerate(E):
        lo, la = __import__('pyproj').Transformer.from_crs(26986, 4326, always_xy=True).transform(e['x'], e['y'])
        out.append(dict(e, site=f'IN{box}{i + 1:02d}', lon=round(lo, 6), lat=round(la, 6), x=round(e['x'], 1), y=round(e['y'], 1),
                        name=f"inflow IN{box}{i + 1:02d}: {e['name'] or 'stream'} ({e['area_km2']:.1f} km2, {e['edge']} edge of {box})"))
    return out


def cmd_gauges(a):
    src = os.path.join(ROOT, 'docs', 'proto', 'obs', f'gauges_{a.storm}.json')
    G = json.load(open(src)) if os.path.exists(src) else dict(gauges=[])
    G['gauges'] = [g for g in G['gauges'] if not str(g['site']).startswith('IN')]; n0 = len(G['gauges'])
    for b in STORMS[a.storm]:
        for p in site_ids(b, json.load(open(f'{INP}/{b}_entries.json'))['entries']): G['gauges'].append(dict(site=p['site'], name=p['name'], lon=p['lon'], lat=p['lat']))
    G['note'] = f'{src} + the P1 nesting entry points of {STORMS[a.storm]} (docs/proto/finegrid/PREREG.md Amendment 1); IN* have no observations'
    out = f'{INP}/gauges_{a.storm}_nest.json'; json.dump(G, open(out, 'w'), indent=0); print(out, n0, 'gauges +', len(G['gauges']) - n0, 'entries')


def cmd_inflows(a):
    import vt_inputs as V
    P = site_ids(a.box, json.load(open(f'{INP}/{a.box}_entries.json'))['entries'])
    pts = os.path.join(os.path.dirname(os.path.abspath(a.out)), f'{a.box}_points.json'); os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(P, open(pts, 'w')); n = V.make_inflows(os.path.join(a.coarse, 'xings.json'), os.path.join(a.coarse, 'meta.json'), pts, a.out)
    J = json.load(open(a.out))
    print(a.box, n, 'of', len(P), 'entries with a flow series;', [(p['name'], p['area_km2'], p['peak_m3s']) for p in J['points']])
    if n < len(P): raise SystemExit(f'{len(P) - n} entries have no flow series in {a.coarse}/xings.json (was the 20 m run made with LF_GAUGES=gauges_<storm>_nest.json?)')



# ---------------------------------------------------------------- readout (PREREG §4, Amendment 1 C) ---------------------------------
STEP_M = 10.0


def wet_stats(da, db, wet=0.05):
    """Reported only (PREREG execution note 2, not part of the decision rule): the same |dd| over road points wet (>= 5 cm) in either run."""
    w = (da >= wet) | (db >= wet); dd = np.abs(da[w] - db[w])
    return dict(wet_points=int(w.sum()), median_abs_dd_wet_cm=round(float(np.median(dd)) * 100, 2) if w.any() else None,
                p90_abs_dd_wet_cm=round(float(np.percentile(dd, 90)) * 100, 2) if w.any() else None)


def readout(box, runs, out):
    """runs: [(label, run out dir, seg.json path)] coarse -> fine.  Fixed road points every 10 m inside the PREREG box (the same points for
    every grid), depth = the deployed closure depth grid (PROTO_RES_CONSISTENT, start-up at rain onset removed) at the cell holding the
    point; closure decisions from each run's seg.json (P >= 0.5) on segments wholly inside the run box with a point in the PREREG box."""
    import impacts as IM, prototype as PT
    from pyproj import Transformer
    os.environ.setdefault('PROTO_RC_START_H', 'rain')
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[box]; rb = run_box(box)
    nb = dict(box=[x0, y0, x1, y1], res_m=STEP_M, shape=[int((y1 - y0) / STEP_M), int((x1 - x0) / STEP_M)])
    P = IM.road_points(S, nb, step=STEP_M); px, py, ps = P['x'], P['y'], P['seg']
    tr = Transformer.from_crs(4326, 26986, always_xy=True); inside = {}; want = set(ps.tolist())
    for sg, lon, lat in IM.decode_segments(S):
        if sg not in want: continue
        X, Y = tr.transform(lon, lat); ok = bool((X >= rb[0]).all() and (X <= rb[2]).all() and (Y >= rb[1]).all() and (Y <= rb[3]).all())
        inside[sg] = inside.get(sg, True) and ok
    segs = sorted(s for s in set(ps.tolist()) if inside.get(s))
    R = []
    for label, od, sj in runs:
        Rn = IM.load_run(os.path.basename(od.rstrip('/')), local=od); m = Rn['meta']; He, info = PT.res_consistent_depth(Rn['H'], od)
        bx0, by0, bx1, by1 = m['box']; res = m['res_m']; ny, nx = He.shape
        r = np.floor((by1 - py) / res).astype(int); c = np.floor((px - bx0) / res).astype(int); ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx)
        d = np.full(len(px), np.nan, np.float32); d[ok] = He[r[ok], c[ok]]
        D = json.load(open(sj)); pd_ = dict(zip(D['inbox'], D['p_depth']))
        dec = np.array([pd_.get(s, 0.0) >= 0.5 for s in segs])
        R.append(dict(label=label, res_m=res, cells=int(ny * nx), runtime_s=m.get('runtime_s'), total_s=m.get('total_s'), mass_tail=m.get('mass_tail'),
                      rc=info, depth=d, dec=dec, n_closed=int(dec.sum())))
    pairs = []
    for a, b in zip(R[:-1], R[1:]):
        v = np.isfinite(a['depth']) & np.isfinite(b['depth']); dd = np.abs(a['depth'][v] - b['depth'][v])
        pairs.append(dict(coarse=a['label'], fine=b['label'], points=int(v.sum()), median_abs_dd_cm=round(float(np.median(dd)) * 100, 2) if v.any() else None,
                          p90_abs_dd_cm=round(float(np.percentile(dd, 90)) * 100, 2) if v.any() else None,
                          same_closure_share=round(float((a['dec'] == b['dec']).mean()), 4) if len(segs) else None,
                          meets_depth=bool(v.any() and np.median(dd) <= 0.03), meets_closure=bool(len(segs) == 0 or (a['dec'] == b['dec']).mean() >= 0.95),
                          **wet_stats(a['depth'][v], b['depth'][v])))
    J = dict(box=box, prereg_box=[x0, y0, x1, y1], run_box=list(rb), road_points=int(len(px)), segments_scored=len(segs),
             runs=[{k: v for k, v in r_.items() if k not in ('depth', 'dec')} for r_ in R], pairs=pairs,
             note='peak GPU memory not recorded by the solver; runtime_s = solver wall time on the A100 (meta.json)')
    json.dump(J, open(out, 'w'), indent=1, default=float); print(json.dumps(pairs, indent=1)); return J


def cmd_readout(a):
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood')); runs = []
    for nm in a.names.split(','):
        st = a.storm; runs.append((nm, os.path.join(work, f'run_{st}_proto_{nm}', 'out'), os.path.join(a.results, nm, 'seg.json')))
    readout(a.box, runs, a.out)

def mass_removed(mass_path, rain_gross):
    """Water the inlet sink took out of one run, from its LISFLOOD-FP .mass file (cumulative columns sampled every massint):
    removed = gross rain + boundary inflow - outflow - storage change.  The CPU solver books the sink in Rain-(Inf+Evap), the patched CUDA
    kernel books it nowhere (w9_lisflood.py), so the gross rain of both arms is the GPU arm's Rain-(Inf+Evap) column (same rain.nc, LF_PARITY:
    CN losses are already out of the rain).  Qin / Qout are rates (m3/s), integrated by the trapezoid rule over the mass samples."""
    L = [l.split() for l in open(mass_path) if l.strip()]; hdr = L[0]; c = {k: i for i, k in enumerate(hdr)}
    a = np.array([[float(v) for v in r] for r in L[1:] if len(r) == len(hdr)])
    t = a[:, c['Time']]; rc = [k for k in hdr if k.startswith('Rain')][0]
    tz = getattr(np, 'trapezoid', None) or np.trapz
    qin = float(tz(a[:, c['Qin']], t)) if 'Qin' in c else 0.0; qout = float(tz(a[:, c['Qout']], t))
    dvol = float(a[-1, c['Vol']] - a[0, c['Vol']]); rain_net = float(a[-1, c[rc]])
    rg = rain_net if rain_gross is None else rain_gross
    return dict(rain_column_m3=round(rain_net), qin_m3=round(qin), qout_m3=round(qout), dvol_m3=round(dvol), removed_m3=round(rg + qin - qout - dvol),
                booked_m3=None if rain_gross is None else round(rain_gross - rain_net), samples=int(len(t)))


def sink_counter(run_out):
    """mfw_sink.txt (LF_PATCH_SINK_COUNT builds, w9_lisflood.patch_sink_count): cumulative m3 removed by the inlet sink at each mass time.
    The file sits in the solver's working folder (run_out or its parent).  None if absent; the CPU file is used only with solver
    infiltration off (infilrate=0, LF_PARITY=1), when InfilTotalLoss is the sink alone."""
    for d in (run_out, os.path.dirname(run_out.rstrip('/'))):
        f = os.path.join(d, 'mfw_sink.txt')
        if not os.path.exists(f): continue
        L = [l.split() for l in open(f) if l.strip()]; hdr = ' '.join(L[0])
        if 'infilrate=' in hdr and float(hdr.split('infilrate=')[1].split()[0]) != 0: return None
        a = np.array([[float(x) for x in r[:2]] for r in L[1:] if len(r) >= 2])
        if not len(a): return None
        return dict(file=f, header=hdr, t=a[:, 0].tolist(), v=a[:, 1].tolist(), final_m3=round(float(a[-1, 1])))
    return None


def sinkcheck(box, storm, cpu, gpu, out, results='results', work=None):
    """PREREG Amendment 2 step 3: the same run (buildings + inlets) on the CPU build and on the patched GPU build.  The GPU build is used
    for inlet runs only if all three hold: removed volume within 1 %, median |dd| <= 1 cm on the fixed road points, >= 99 % same closures."""
    work = work or os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = lambda n: os.path.join(work, f'run_{storm}_proto_{n}', 'out')
    R = readout(box, [(cpu, od(cpu), os.path.join(results, cpu, 'seg.json')), (gpu, od(gpu), os.path.join(results, gpu, 'seg.json'))], out)
    Mg = mass_removed(os.path.join(od(gpu), 'lisflood.mass'), None); Mc = mass_removed(os.path.join(od(cpu), 'lisflood.mass'), Mg['rain_column_m3'])
    Mg = mass_removed(os.path.join(od(gpu), 'lisflood.mass'), Mg['rain_column_m3'])
    Cc, Cg = sink_counter(od(cpu)), sink_counter(od(gpu))
    if Cc and Cg:   # LF_PATCH_SINK_COUNT builds: each solver's own count of the water the sink removed, at the last common mass time
        Mc = dict(Mc, counter=Cc); Mg = dict(Mg, counter=Cg)
        t = min(Cc['t'][-1], Cg['t'][-1]); vc = float(np.interp(t, Cc['t'], Cc['v'])); vg = float(np.interp(t, Cg['t'], Cg['v']))
        Mc['removed_m3'], Mg['removed_m3'] = round(vc), round(vg); Mc['removed_source'] = Mg['removed_source'] = f'mfw_sink.txt at t = {t:.0f} s'
    P = R['pairs'][0]; dv = abs(Mg['removed_m3'] - Mc['removed_m3']) / max(abs(Mc['removed_m3']), 1.0)
    chk = dict(volume_rel_diff=round(dv, 4), volume_ok=bool(dv <= 0.01),
               depth_ok=bool(P['median_abs_dd_cm'] is not None and P['median_abs_dd_cm'] <= 1.0),
               closure_ok=bool(P['same_closure_share'] is None or P['same_closure_share'] >= 0.99))
    chk['use_gpu_for_inlet_runs'] = chk['volume_ok'] and chk['depth_ok'] and chk['closure_ok']
    R.update(sinkcheck=dict(cpu=cpu, gpu=gpu, mass_cpu=Mc, mass_gpu=Mg, **chk,
                            rule='PREREG Amendment 2 step 3: volume within 1 %, median |dd| <= 1 cm, >= 99 % same closures'))
    json.dump(R, open(out, 'w'), indent=1, default=float); print(json.dumps(R['sinkcheck'], indent=1)); return R


def cmd_sinkcheck(a):
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))   # impacts.py, as cmd_readout
    sinkcheck(a.box, a.storm, a.cpu, a.gpu, a.out, a.results)


def bldcheck(box, storm, ref, bld, out, results='results', work=None):
    """P1.3 (docs/proto/finegrid/PREREG_P13_BUILDINGS.md section 4): the reference run vs the same run with buildings raised.
    1. mass-balance error (water-balance residual of the .mass file / water in, %) no worse than the reference's by > 0.5 points;
    2. <= 1 % of the readout road points on raised cells;  3. no raised cell with peak depth (raw hmax) >= 0.30 m."""
    import impacts as IM
    work = work or os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = lambda n: os.path.join(work, f'run_{storm}_proto_{n}', 'out')
    R = readout(box, [(ref, od(ref), os.path.join(results, ref, 'seg.json')), (bld, od(bld), os.path.join(results, bld, 'seg.json'))], out)
    def merr(n):
        M = mass_removed(os.path.join(od(n), 'lisflood.mass'), None); w = M['rain_column_m3'] + M['qin_m3']
        return dict(M, mass_error_pct=round(100.0 * abs(M['removed_m3']) / max(w, 1.0), 3))
    Mr, Mb = merr(ref), merr(bld)
    B = np.load(os.path.join(od(bld), 'buildings.npy')).astype(bool); Rn = IM.load_run(bld, local=od(bld)); m = Rn['meta']
    bx0, by0, bx1, by1 = m['box']; res = m['res_m']; ny, nx = B.shape
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[box]
    nb = dict(box=[x0, y0, x1, y1], res_m=STEP_M, shape=[int((y1 - y0) / STEP_M), int((x1 - x0) / STEP_M)])
    P = IM.road_points(S, nb, step=STEP_M); px, py = P['x'], P['y']
    r = np.floor((by1 - py) / res).astype(int); c = np.floor((px - bx0) / res).astype(int); ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx)
    on = int(B[r[ok], c[ok]].sum()); H = Rn['H']; hb = H[B] if B.any() else np.zeros(0)
    chk = dict(mass_error_ref_pct=Mr['mass_error_pct'], mass_error_bld_pct=Mb['mass_error_pct'],
               check1_mass_ok=bool(Mb['mass_error_pct'] - Mr['mass_error_pct'] <= 0.5),
               road_points=int(ok.sum()), road_points_on_raised=on, road_points_on_raised_share=round(on / max(int(ok.sum()), 1), 4),
               check2_points_ok=bool(on <= 0.01 * max(int(ok.sum()), 1)),
               raised_cells=int(B.sum()), raised_cells_peak_ge_030=int((hb >= 0.30).sum()), raised_cells_peak_max_m=round(float(hb.max()), 3) if hb.size else None,
               check3_roof_ok=bool(not (hb >= 0.30).any()))
    chk['all_checks_pass'] = chk['check1_mass_ok'] and chk['check2_points_ok'] and chk['check3_roof_ok']
    R.update(bldcheck=dict(ref=ref, bld=bld, mass_ref=Mr, mass_bld=Mb, **chk, rule='PREREG_P13_BUILDINGS.md section 4'))
    json.dump(R, open(out, 'w'), indent=1, default=float); print(json.dumps(R['bldcheck'], indent=1)); return R


def cmd_bldcheck(a):
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))   # impacts.py, as cmd_readout
    bldcheck(a.box, a.storm, a.ref, a.bld, a.out, a.results)


def curbcheck(box, storm, ref, cur, out, results='results', work=None):
    """docs/proto/curbs/PREREG_CURBS1.md section 4: reference vs the same run with LF_CURBS=1.
    1. solver volume error sum and end volume within 2.5 % of the reference;  2. <= 1 % of the readout road points on walled cells;
    3. >= 80 % of segments whose closure changes have a walled cell within 15 m."""
    import impacts as IM
    from scipy import ndimage
    work = work or os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = lambda n: os.path.join(work, f'run_{storm}_proto_{n}', 'out')
    R = readout(box, [(ref, od(ref), os.path.join(results, ref, 'seg.json')), (cur, od(cur), os.path.join(results, cur, 'seg.json'))], out)
    def vol(n):
        L = [l.split() for l in open(os.path.join(od(n), 'lisflood.mass')) if l.strip()]; hdr = L[0]; c = {k: i for i, k in enumerate(hdr)}
        a = np.array([[float(v) for v in r] for r in L[1:] if len(r) == len(hdr)])
        return dict(verror_abs_sum_m3=round(float(np.abs(a[:, c['Verror']]).sum())), end_vol_m3=round(float(a[-1, c['Vol']])))
    Vr, Vc = vol(ref), vol(cur)
    rel = lambda a, b: abs(a - b) / max(abs(b), 1.0)
    C = np.load(os.path.join(od(cur), 'curbs.npy')).astype(bool); Rn = IM.load_run(cur, local=od(cur)); m = Rn['meta']
    bx0, by0, bx1, by1 = m['box']; res = m['res_m']; ny, nx = C.shape
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[box]
    nb = dict(box=[x0, y0, x1, y1], res_m=STEP_M, shape=[int((y1 - y0) / STEP_M), int((x1 - x0) / STEP_M)])
    P = IM.road_points(S, nb, step=STEP_M); px, py, ps = P['x'], P['y'], P['seg']
    r = np.floor((by1 - py) / res).astype(int); c = np.floor((px - bx0) / res).astype(int); ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx)
    on = int(C[r[ok], c[ok]].sum())
    k = int(round(15.0 / res)); yy, xx = np.mgrid[-k:k + 1, -k:k + 1]; NEAR = ndimage.binary_dilation(C, structure=(xx * xx + yy * yy) <= k * k)
    near_pt = np.zeros(len(px), bool); near_pt[ok] = NEAR[r[ok], c[ok]]
    dec = {}
    for n in (ref, cur):
        D = json.load(open(os.path.join(results, n, 'seg.json'))); dec[n] = {s: p_ >= 0.5 for s, p_ in zip(D['inbox'], D['p_depth'])}
    segs = sorted(set(ps.tolist())); changed = [s for s in segs if dec[ref].get(s, False) != dec[cur].get(s, False)]
    near_seg = [s for s in changed if near_pt[ps == s].any()]
    chk = dict(vol_ref=Vr, vol_curb=Vc, check1_volume_ok=bool(rel(Vc['verror_abs_sum_m3'], Vr['verror_abs_sum_m3']) <= 0.025 and rel(Vc['end_vol_m3'], Vr['end_vol_m3']) <= 0.025),
               road_points=int(ok.sum()), road_points_on_wall=on, road_points_on_wall_share=round(on / max(int(ok.sum()), 1), 4), check2_points_ok=bool(on <= 0.01 * max(int(ok.sum()), 1)),
               wall_cells=int(C.sum()), segments_changed=len(changed), segments_changed_near_wall=len(near_seg),
               opened=[s for s in changed if dec[ref].get(s, False)], closed=[s for s in changed if dec[cur].get(s, False)],
               check3_near_ok=bool(len(changed) == 0 or len(near_seg) >= 0.8 * len(changed)))
    chk['all_checks_pass'] = chk['check1_volume_ok'] and chk['check2_points_ok'] and chk['check3_near_ok']
    R.update(curbcheck=dict(ref=ref, curb=cur, **chk, rule='docs/proto/curbs/PREREG_CURBS1.md section 4'))
    json.dump(R, open(out, 'w'), indent=1, default=float); print(json.dumps(R['curbcheck'], indent=1, default=float)); return R


def cmd_curbcheck(a):
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
    curbcheck(a.box, a.storm, a.ref, a.curb, a.out, a.results)


def selftest():
    rb = (0.0, 0.0, 1000.0, 1000.0)
    LX = [dict(a=5.0, n='A', xy=[[-100, 500], [100, 500], [500, 400]]), dict(a=0.2, n='tiny', xy=[[500, 1100], [500, 900]]),
          dict(a=3.0, n='B', xy=[[-100, 600], [50, 600]]), dict(a=1.0, n='out', xy=[[500, 500], [1100, 500]])]
    E = entries(LX, rb)
    assert [e['name'] for e in E] == ['A'] and E[0]['edge'] == 'W' and abs(E[0]['y'] - 500) < 1e-6, E      # B within 250 m of A: deduped; tiny < 0.5 km2; 'out' leaves
    w, d = bankfull(10.0); assert abs(w - 2.70 * 10 ** 0.352) < 1e-9 and abs(d - 0.30 * 10 ** 0.213) < 1e-9
    assert run_box('L1') == (176600, 918400, 179000, 920800)
    import tempfile      # mass_removed: 1000 m3 of rain, 100 s of 1 m3/s out, 600 m3 stored -> 300 m3 removed (CPU: 200 m3 booked in the rain column)
    mp = os.path.join(tempfile.mkdtemp(), 'm.mass')
    open(mp, 'w').write('Time Tstep MinTstep NumTsteps Area Vol Qin Hds Qout Qerror Verror Rain-(Inf+Evap)\n'
                        '0 1 1 0 1 0 0 0 1 0 0 0\n100 1 1 100 1 600 0 0 1 0 0 800\n')
    m = mass_removed(mp, 1000.0); assert m['removed_m3'] == 300 and m['booked_m3'] == 200 and m['qout_m3'] == 100, m
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('flowlines'); p.add_argument('--box', choices=sorted(BOXES), required=True)
    p = sp.add_parser('gauges'); p.add_argument('--storm', choices=sorted(STORMS), required=True)
    p = sp.add_parser('inflows'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--coarse', required=True); p.add_argument('--out', required=True)
    p = sp.add_parser('readout'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--storm', required=True)
    p.add_argument('--names', required=True, help='coarse -> fine, e.g. fg_sep2023_20m,fg_L1_10m,fg_L1_5m'); p.add_argument('--results', default='results'); p.add_argument('--out', required=True)
    p = sp.add_parser('sinkcheck'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--storm', required=True)
    p.add_argument('--cpu', required=True); p.add_argument('--gpu', required=True); p.add_argument('--out', required=True); p.add_argument('--results', default='results')
    p = sp.add_parser('curbcheck'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--storm', required=True)
    p.add_argument('--ref', required=True); p.add_argument('--curb', required=True); p.add_argument('--out', required=True); p.add_argument('--results', default='results')
    p = sp.add_parser('bldcheck'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--storm', required=True)
    p.add_argument('--ref', required=True); p.add_argument('--bld', required=True); p.add_argument('--out', required=True); p.add_argument('--results', default='results')
    sp.add_parser('selftest'); a = ap.parse_args()
    {'flowlines': cmd_flowlines, 'gauges': cmd_gauges, 'inflows': cmd_inflows, 'readout': cmd_readout, 'sinkcheck': cmd_sinkcheck, 'bldcheck': cmd_bldcheck, 'curbcheck': cmd_curbcheck, 'selftest': lambda a: selftest()}[a.cmd](a)
