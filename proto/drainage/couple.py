"""Storm-drain coupling for LISFLOOD-FP 8.2, option (a) of docs/proto/drainage/SWMM_PLAN.md (opt-in LF_DRAINNET=<town>; off in every live run).

The solver runs in chunks of DT seconds (SWMM_PLAN.md section 2: 300 s, stated before any run).  Between chunks:
  1. capture   catch-basin cells get a sink rate in the patched 'infilfile' (mm/h): each catch basin takes at most the HEC-22 grate-in-sag
               capacity at 0.15 m ponding, clogged (sim/colab/lf_inlets.py: q_grate(D_DESIGN) x (1 - clog), the LF_INLETS constants; no
               new constant).  The solver removes it only where the cell is wet, never below zero, so what it actually removed is read
               back from the chunk's .mass file (cumulative 'Rain-(Inf+Evap)' column) and shared out over the inlets in proportion to the
               planned rates (the global balance is exact; the split between inlets of one chunk is the approximation, reported).
  2. route     proto/drainage/route.py moves the captured flow through the mapped pipes (Manning full-flow capacity, slope from the
               layer, else from the run's own lidar at the two ends, floor 0.5 %); what a node cannot pass on is surcharge.
  3. return    surcharge goes back on the street at that node's cell, and outfall flow goes back at the outfall cell, both added to the
               next chunk's rain (mm/h; rain is never clamped, so the returned volume is exact).  Outlets outside the box leave it.
Dead ends (SWMM_PLAN.md section 7, fixed before any run): a pipe end that leads nowhere is an outlet when it lies within 10 m of a channel
cell of the run (I['chan'] | I['water']) or of a point the town marks as open drainage / culvert end (optional); otherwise it surcharges.
Restarts carry depth only (startfile); momentum restarts from rest each chunk.  The development check measures what that costs (a
no-drain chunked run against the single run, same storm), before any drainage result is read.

Fine grid (SWMM_PLAN.md section 9, Amendment 3): nested inflow hydrographs (LF_INFLOW=file -> bdyfile run.bdy) are cut per chunk
(chunk.bdy holds each series at t0 and t0 + DT, times shifted to 0 and DT), so every chunk gets the inflow of its own 5 minutes; and
LF_DRAINNET_MASSDOT=1 adds MassDOT inlets (sim/colab/lf_inlets.py table; surface inlets only) that lie more than 10 m from every catch
basin of the network as inlets with no pipe: they take the same capture, and what they take leaves the domain (own line in the report).

Requirements (checked): CPU build with the mfw-drains patch (probe_sink), no scalar solver infiltration (LF_INFIL_MODE=rain / LF_PARITY=1,
as deployed), forward hourly rain records, no LF_RAIN_DT, no LF_INLETS / LF_DRAINS in the same run.

    python proto/drainage/couple.py selftest
"""
import glob, json, math, os, shutil, sys
from collections import defaultdict
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
import route as RT

DT = 300.0                 # s, coupling step (SWMM_PLAN.md section 2)
COVER_M = 1.2              # rim - invert where the layer has no invert (SWMM_PLAN.md section 4)
DEAD_END_OUTLET_M = 10.0   # SWMM_PLAN.md section 7
MASS_COL_NET = 11          # LISFLOOD-FP 8.2 .mass: 'Rain-(Inf+Evap)', cumulative m3 (proto/drains_eval.py)
MASS_COL_VOL = 5


class Coupler:
    def __init__(self, N, Z, BOX, RES, chan=None, open_pts=None, inlet_q=None, valid=None, log=print, engine='simple', workdir=None, hours=48,
                 free_inlets=None):
        x0, y0, x1, y1 = BOX; ny, nx = Z.shape; self.RES, self.A, self.log = RES, RES * RES, log
        self.valid = np.ones((ny, nx), bool) if valid is None else valid
        cell = {}
        for n in N['nodes']:
            c, r = int((n['x'] - x0) // RES), int((y1 - n['y']) // RES)
            cell[n['id']] = (r, c) if 0 <= r < ny and 0 <= c < nx and self.valid[r, c] else None
        # pipes: both ends in the box, or the upstream end in the box (the downstream end then leaves the box: an outlet)
        nodes = {n['id']: dict(n) for n in N['nodes']}; pipes, edge_out = [], set()
        for p in N['pipes']:
            if cell.get(p['from_node']) is None: continue
            if cell.get(p['to_node']) is None: edge_out.add(p['to_node'])
            pipes.append(dict(p))
        keep = {p['from_node'] for p in pipes} | {p['to_node'] for p in pipes}
        for k in edge_out: nodes[k]['type'] = 'box_edge'
        self.cell = {k: cell[k] for k in keep}

        def zat(k):
            rc = cell.get(k); return float(Z[rc]) if rc is not None and np.isfinite(Z[rc]) else None

        def slope_fill(p):     # lidar at both ends, rim - cover on both sides (the cover cancels); None -> floor
            za, zb = zat(p['from_node']), zat(p['to_node']); L = p.get('length_m') or 0
            return (za - zb) / L if za is not None and zb is not None and L > 1 else None
        self.net = RT.Network(dict(nodes=[nodes[k] for k in keep], pipes=pipes), slope_fill=slope_fill)
        for k in edge_out: self.net.outlets.add(k); self.net.dead_ends.discard(k)
        # dead ends near open water -> outlets (SWMM_PLAN.md section 7)
        W = np.zeros((ny, nx), bool) if chan is None else chan
        rad = int(math.ceil(DEAD_END_OUTLET_M / RES)) + 1; to_out = set()
        P = np.asarray(open_pts or [], float).reshape(-1, 2)
        for k in list(self.net.dead_ends):
            n = nodes[k]; r, c = self.cell[k]
            near = False
            for rr in range(max(0, r - rad), min(ny, r + rad + 1)):
                for cc in range(max(0, c - rad), min(nx, c + rad + 1)):
                    if not W[rr, cc]: continue
                    cx0, cy1 = x0 + cc * RES, y1 - rr * RES          # cell square [cx0, cx0+RES] x [cy1-RES, cy1]
                    dx = max(cx0 - n['x'], 0, n['x'] - cx0 - RES); dy = max(cy1 - RES - n['y'], 0, n['y'] - cy1)
                    if math.hypot(dx, dy) <= DEAD_END_OUTLET_M: near = True; break
                if near: break
            if not near and len(P): near = bool((np.hypot(P[:, 0] - n['x'], P[:, 1] - n['y']) <= DEAD_END_OUTLET_M).any())
            if near: to_out.add(k)
        for k in to_out: self.net.outlets.add(k); self.net.dead_ends.discard(k)
        # inlets: catch basins in the box, HEC-22 capacity (lf_inlets constants)
        q1 = inlet_q if inlet_q is not None else _hec22_q()
        self.inlets = [k for k in keep if nodes[k].get('type') == 'catch_basin']
        self.inlet_q = {k: q1 for k in self.inlets}
        # inlets with no pipe (LF_DRAINNET_MASSDOT): captured water leaves the domain; never routed
        self.free = []
        for k, fx, fy in (free_inlets or []):
            c, r = int((fx - x0) // RES), int((y1 - fy) // RES)
            if 0 <= r < ny and 0 <= c < nx and self.valid[r, c]: self.cell[k] = (r, c); self.free.append(k); self.inlet_q[k] = q1
        self.counts = dict(nodes=len(keep), pipes=len(pipes), inlets=len(self.inlets), free_inlets=len(self.free), inlet_q_m3s=round(q1, 4),
                           outlets_mapped=sum(1 for k in self.net.outlets if nodes[k].get('type') in ('outfall', 'headwall')),
                           outlets_dead_end_near_water=len(to_out), outlets_box_edge=len(edge_out), dead_ends_surcharging=len(self.net.dead_ends),
                           network=self.net.summary())
        # SWMM_PLAN.md Amendment 4 (LF_DRAINNET_A4=1): no re-capture of returned water, capture limited to the cell's own water, dead ends store
        self.a4 = os.environ.get('LF_DRAINNET_A4') == '1'
        self.dead_cap = defaultdict(float); self.dead_store = defaultdict(float)
        if self.a4:
            for p in pipes:
                if p['to_node'] in self.net.dead_ends:
                    D = p.get('diameter_m') or 0.305; self.dead_cap[p['to_node']] += math.pi * D * D / 4 * (p.get('length_m') or 0.0)
            self.counts['amendment4'] = dict(dead_end_capacity_m3=round(sum(self.dead_cap.values()), 1))
        # engine: 'simple' = route.py (option a); 'swmm' = EPA SWMM dynamic wave (option b, swmm_engine.py), same outlets and inlets
        self.engine = engine; self.eng = None
        if engine == 'swmm':
            import swmm_engine as SE
            self.eng = SE.SwmmEngine({k: nodes[k] for k in keep}, pipes, self.net.outlets, zat, workdir or 'swmm_work', hours=hours)
        self.counts['engine'] = engine
        # running totals (m3) and the per-node record
        self.T = defaultdict(float); self.first_sur = {}; self.max_sur = defaultdict(float); self.chunks = []
        self.ret = np.zeros((ny, nx), np.float64)            # mm/h to add to the next chunk's rain
        self.free_set = set(self.free)

    def plan(self, h0, rain_mmh):
        """Sink raster (mm/h) for the next chunk, and the planned capture per inlet (m3/s).  An inlet plans its full capacity when its cell is
        wet at the start of the chunk or gets rain during it; the solver takes no more than is there."""
        S = np.zeros(h0.shape, np.float64); plan = {}
        for k in self.inlets + self.free:
            rc = self.cell[k]
            if self.a4:      # Amendment 4: no capture on cells receiving returned water; at most the cell's own water over the chunk
                if self.ret[rc] > 0: continue
                own = (max(float(h0[rc]), 0.0) * self.A + float(rain_mmh[rc]) / 3.6e6 * DT * self.A) / DT
                q = min(self.inlet_q[k], own)
                if q > 0: plan[k] = q; S[rc] += q / self.A * 3.6e6
                continue
            if h0[rc] > 0.001 or rain_mmh[rc] + self.ret[rc] > 0: plan[k] = self.inlet_q[k]; S[rc] += self.inlet_q[k] / self.A * 3.6e6
        return S, plan

    def after(self, t0_s, plan, removed_m3, dt=DT):
        """The solver removed removed_m3 in [t0, t0 + dt): share it over the planned inlets, route it, and set the return raster."""
        tot_plan = sum(plan.values()) * dt
        f = min(1.0, max(0.0, removed_m3 / tot_plan)) if tot_plan > 0 else 0.0
        q_free = sum(q * f for k, q in plan.items() if k in self.free_set)
        q_in = {k: q * f for k, q in plan.items() if k not in self.free_set}
        R = (self.eng or self.net).step(q_in, dt); self.storage_m3 = R.get('storage_m3', 0.0)
        self.ret[:] = 0.0; out_box = 0.0
        stored = 0.0
        for k, q in R['surcharge'].items():
            if self.a4 and k in self.dead_cap:        # Amendment 4: a dead end fills its own pipes first
                take = min(q * dt, max(self.dead_cap[k] - self.dead_store[k], 0.0)); self.dead_store[k] += take; stored += take
                q = q - take / dt
                if q <= 1e-12: continue
            self.ret[self.cell[k]] += q / self.A * 3.6e6
            self.first_sur.setdefault(k, t0_s + dt); self.max_sur[k] = max(self.max_sur[k], q)
        for k, q in R['outfall'].items():
            if self.cell.get(k) is not None: self.ret[self.cell[k]] += q / self.A * 3.6e6
            else: out_box += q
        T = self.T
        T['planned_m3'] += tot_plan; T['captured_m3'] += R['inflow'] * dt; T['solver_removed_m3'] += removed_m3
        T['dead_end_storage_m3'] += stored
        T['surcharge_m3'] += sum(R['surcharge'].values()) * dt - stored; T['outfall_m3'] += sum(R['outfall'].values()) * dt; T['left_box_m3'] += out_box * dt
        T['route_balance_m3'] += R['balance_m3s'] * dt; T['free_inlets_left_m3'] += q_free * dt
        self.chunks.append(dict(t_s=t0_s, removed_m3=round(removed_m3, 2), share=round(f, 4), surcharge_m3=round(sum(R['surcharge'].values()) * dt, 2),
                                surcharging_nodes=len(R['surcharge'])))
        return R

    def report(self):
        T = {k: round(v, 1) for k, v in self.T.items()}
        cap = self.T['captured_m3'] + self.T['free_inlets_left_m3']; pend = float(self.ret.sum()) / 3.6e6 * self.A * DT     # returned in a chunk that never ran
        st = getattr(self, 'storage_m3', 0.0)      # water still in the pipes at the end (SWMM); 0 for the simple router
        bal = self.T['solver_removed_m3'] - (self.T['surcharge_m3'] + self.T['outfall_m3'] + st + self.T['free_inlets_left_m3'] + self.T['dead_end_storage_m3'])
        err = self.eng.close() if self.eng is not None else None
        first = sorted(self.first_sur.items(), key=lambda kv: kv[1])
        return dict(counts=self.counts, totals_m3=T, pending_return_m3=round(pend, 1), storage_end_m3=round(st, 1), swmm=err,
                    mass_balance=dict(removed_minus_routed_m3=round(bal, 3), rel=round(abs(bal) / cap, 6) if cap > 0 else 0.0, pass_rule='< 0.01 of captured'),
                    first_overflowing_nodes=[dict(id=k, t_h=round(t / 3600, 3), max_m3s=round(self.max_sur[k], 4), cell=list(self.cell[k])) for k, t in first[:50]],
                    nodes_overflowing=len(first))


def _hec22_q():
    import lf_inlets
    clog, _ = lf_inlets.clog_for(None, leaf=False)
    return lf_inlets.q_grate(lf_inlets.D_DESIGN) * (1 - clog)


def last_mass_row(path):
    rows = [l.split() for l in open(path) if l.strip() and not l.startswith('Time')]
    return [float(x) for x in rows[-1]] if rows else None


def read_bdy(path):
    """LISFLOOD-FP .bdy (w9 LF_INFLOW): first line a comment, then per source: name, '<n> seconds', n lines 'value time'.
    -> list of (name, t_s array, value array)."""
    L = [l.strip() for l in open(path).read().splitlines()][1:]; out = []; i = 0
    while i < len(L):
        if not L[i]: i += 1; continue
        name = L[i]; n, unit = L[i + 1].split()[:2]
        if unit != 'seconds': raise SystemExit(f'LF_DRAINNET: bdy series {name} in {unit}, only seconds supported')
        rows = [[float(v) for v in L[i + 2 + j].split()[:2]] for j in range(int(n))]
        out.append((name, np.array([r[1] for r in rows]), np.array([r[0] for r in rows]))); i += 2 + int(n)
    return out


def bdy_chunk(B, t0, dt):
    """The inflow of [t0, t0 + dt) as its own two-point series at 0 and dt (linear interpolation, as LISFLOOD-FP does; held at the ends)."""
    T = ['# couple.py: run.bdy cut to one chunk']
    for name, ts, vs in B:
        a, b = np.interp([t0, t0 + dt], ts, vs)
        T += [name, '2 seconds', f'{a:.5f} 0', f'{b:.5f} {dt:.0f}']
    return '\n'.join(T) + '\n'


def massdot_free_inlets(N, BOX, dedup_m=10.0, path=None, log=print):
    """MassDOT surface inlets in BOX more than dedup_m from every catch basin of the network N -> [(id, x, y)] (section 9)."""
    import lf_inlets as LI
    from pyproj import Transformer
    path = path or os.path.join(ROOT, 'proto', 'data', 'inlets', 'massdot_inlets.csv.gz')
    x0, y0, x1, y1 = BOX; M = LI.read_massdot(path); tr = Transformer.from_crs(4326, 26986, always_xy=True)
    mx, my = tr.transform(np.array([m[0] for m in M]), np.array([m[1] for m in M]))
    cb = np.array([(n['x'], n['y']) for n in N['nodes'] if n.get('type') == 'catch_basin'], float).reshape(-1, 2)
    out, st = [], dict(in_box=0, status_dropped=0, not_inlet=0, near_network_cb=0)
    for i, ((lo, la, t, s_), x, y) in enumerate(zip(M, mx, my)):
        if not (x0 <= x < x1 and y0 <= y < y1): continue
        st['in_box'] += 1
        if LI.DROP_STATUS.search(s_ or ''): st['status_dropped'] += 1; continue
        if LI.inlet_kind(t)[0] is None: st['not_inlet'] += 1; continue
        if len(cb) and float(np.hypot(cb[:, 0] - x, cb[:, 1] - y).min()) <= dedup_m: st['near_network_cb'] += 1; continue
        out.append((f'mdot{i}', float(x), float(y)))
    st['used'] = len(out); log('LF_DRAINNET_MASSDOT:', json.dumps(st)); return out


def run_coupled(W, exe, wd, net_json, Z, BOX, RES, rain_hourly, hours, saveint, par_kw, chan=None, valid=None, open_pts=None,
                flips=(False, False), scale=1.0, start=None, log=print, run_chunk=None):
    """Replace the single solver call of w9_lisflood.main().  W = the w9_lisflood module (write_asc, read_asc, write_rain_nc, write_par,
    run_lisflood).  Writes results/res-NNNN.wd at saveint, results/res.max and results/res.mass (time-shifted, net column accumulated),
    and returns the coupling report."""
    x0, y0, x1, y1 = BOX; ny, nx = Z.shape
    if saveint % DT: raise SystemExit(f'LF_DRAINNET: LF_SAVEINT {saveint} must be a multiple of the coupling step {DT:g} s')
    N = json.load(open(net_json)) if net_json else dict(nodes=[], pipes=[])     # None: LF_DRAINNET=none, the restarts alone
    eng = os.environ.get('LF_DRAINNET_ENGINE', 'simple')
    free = massdot_free_inlets(N, BOX, log=log) if os.environ.get('LF_DRAINNET_MASSDOT') == '1' else None
    C = Coupler(N, Z, BOX, RES, chan=chan, open_pts=open_pts, valid=valid, log=log, engine=eng, workdir=os.path.join(wd, 'swmm'), hours=hours + 1,
                free_inlets=free)
    BDY = None
    if any(str(e).strip() == 'bdyfile run.bdy' for e in (par_kw.get('extra') or [])):      # nested inflows: cut per chunk (section 9)
        BDY = read_bdy(f'{wd}/run.bdy'); log('LF_DRAINNET: inflow series cut per chunk:', len(BDY), 'sources')
    log('LF_DRAINNET coupling:', json.dumps(C.counts))
    cdir = f'{wd}/chunk'; rdir = f'{wd}/results'; os.makedirs(rdir, exist_ok=True)
    nch = int(round(hours * 3600 / DT)); h = np.zeros((ny, nx)) if start is None else np.nan_to_num(W.read_asc(f'{wd}/{start}')[0])
    hmax = h.copy(); W.write_asc(f'{rdir}/res-0000.wd', h, x0, y0, RES); mass_out = []; tshift = 0.0; net_acc = 0.0
    rain_tot = 0.0; inflow_tot = 0.0      # Amendment 5: water entering the box (rain falling on the cells + river inflow)
    run_chunk = run_chunk or (lambda: W.run_lisflood(exe, wd, 'chunk.par', timeout=3600))
    vcount = float(valid.sum()) if valid is not None else float(ny * nx)
    for k in range(nch):
        t0 = k * DT; hr = min(int(t0 // 3600), len(rain_hourly) - 1) if len(rain_hourly) else 0
        rain = np.asarray(rain_hourly[hr], np.float64) if len(rain_hourly) and t0 < len(rain_hourly) * 3600 else np.zeros((ny, nx))
        S, plan = C.plan(h, rain)
        tot = rain + C.ret                                    # mm/h, held for the chunk
        W.write_asc(f'{wd}/chunk_start.wd', h, x0, y0, RES)
        W.write_asc(f'{wd}/chunk_sink.asc', S, x0, y0, RES, fmt='%.3f')
        W.write_rain_nc(f'{wd}/chunk_rain.nc', np.stack([tot / scale, np.zeros_like(tot)]).astype(np.float32), x0, y0, RES, [0.0, 1.0],
                        flip_y=flips[0], flip_x=flips[1])
        ex = list(par_kw.get('extra') or [])
        if BDY is not None:
            open(f'{wd}/chunk.bdy', 'w').write(bdy_chunk(BDY, t0, DT)); ex = ['bdyfile chunk.bdy' if str(e).strip() == 'bdyfile run.bdy' else e for e in ex]
        kw = dict(par_kw); kw.update(rain='chunk_rain.nc', start='chunk_start.wd', dirroot='chunk', extra=ex + ['infilfile chunk_sink.asc'])
        shutil.rmtree(cdir, ignore_errors=True); os.makedirs(cdir)
        W.write_par(f'{wd}/chunk.par', 'c', DT, saveint=DT, massint=60, **kw)
        run_chunk()
        h1 = np.nan_to_num(W.read_asc(f'{cdir}/c-0001.wd')[0])
        mx = f'{cdir}/c.max'; hmax = np.fmax(hmax, np.nan_to_num(W.read_asc(mx)[0]) if os.path.exists(mx) else h1)
        m = last_mass_row(f'{cdir}/c.mass')
        rain_in = float(tot.sum()) / 3.6e6 * DT * C.A          # rain falls on every DEM cell (walls of a domain run too)
        removed = max(0.0, rain_in - m[MASS_COL_NET]) if m else 0.0
        rain_tot += rain_in
        if os.path.exists(f'{cdir}/c.mass'):    # inflow volume = sum of Qin (column 7, m3/s) over the 60 s mass intervals of the chunk
            for l in open(f'{cdir}/c.mass').read().splitlines()[1:]:
                v = l.split()
                if len(v) > 6: inflow_tot += float(v[6]) * 60.0
        C.after(t0, plan, removed)
        for l in (open(f'{cdir}/c.mass').read().splitlines() if os.path.exists(f'{cdir}/c.mass') else []):
            if not l.strip() or l.startswith('Time'):
                if k == 0 and l.startswith('Time'): mass_out.append(l)
                continue
            v = l.split(); v[0] = f'{float(v[0]) + tshift:.3f}'; v[MASS_COL_NET] = f'{float(v[MASS_COL_NET]) + net_acc:.4f}'; mass_out.append('  '.join(v))
        if m: net_acc += m[MASS_COL_NET]
        tshift += DT; h = h1
        t1 = (k + 1) * DT
        if t1 % saveint == 0:
            j = int(t1 // saveint)
            for f in glob.glob(f'{cdir}/c-0001.*'):
                shutil.copy(f, f'{rdir}/res-{j:04d}{os.path.splitext(f)[1]}')
        if k % 12 == 11: log(f'LF_DRAINNET chunk {k + 1}/{nch}: removed {C.T["solver_removed_m3"]:.0f} m3, surcharge {C.T["surcharge_m3"]:.0f} m3, '
                             f'nodes overflowing {len(C.first_sur)}')
    W.write_asc(f'{rdir}/res.max', hmax, x0, y0, RES)
    open(f'{rdir}/res.mass', 'w').write('\n'.join(mass_out) + '\n')
    rep = C.report(); rep.update(dt_s=DT, chunks=nch, restart='depth only (startfile)', rain_in_cells=vcount,
                                 inflow_series='cut per chunk' if BDY is not None else 'none')
    rep['inputs_m3'] = dict(rain=round(rain_tot, 1), inflow=round(inflow_tot, 1))
    if os.environ.get('LF_DRAINNET_A5') == '1':    # SWMM_PLAN Amendment 5: balance judged as a share of all water entering the box
        tot_in = rain_tot + inflow_tot; mb = rep['mass_balance']
        mb.update(rel_captured=mb['rel'], rel=round(abs(mb['removed_minus_routed_m3']) / tot_in, 6) if tot_in > 0 else 0.0,
                  pass_rule='< 0.01 of water entering the box (rain + river inflow), Amendment 5')
    rel = rep['mass_balance']['rel']
    if rel >= 0.01: log(f'LF_DRAINNET: mass balance FAILED ({rel:.4f}; {rep["mass_balance"]["pass_rule"]})'); rep['failed'] = 'mass balance'
    return rep


# ---------------------------------------------------------------------------------------------------------------- selftest (no solver)
class _FakeW:
    """Stand-in for w9_lisflood: grids in memory, and a 'solver' that adds the rain, then removes the sink, never below zero (no flow)."""
    def __init__(self): self.fs = {}
    def write_asc(self, p, a, *a_, **k_): self.fs[p] = np.array(a, np.float64)
    def read_asc(self, p): return (self.fs[p],)
    def write_rain_nc(self, p, r, *a_, flip_y=False, flip_x=False): self.fs[p] = np.array(r[0], np.float64)
    def write_par(self, p, resroot, sim, **kw): self.fs[p] = dict(kw, sim=sim)


def selftest():
    import tempfile
    q1 = 0.05
    # 6 x 6 grid, 10 m cells; CB at (1,1) -> MH (3,3) -> OUT at (5,5); CB2 at (1,4) dead end far from water
    N = dict(nodes=[dict(id='CB', type='catch_basin', x=15, y=45), dict(id='MH', type='manhole', x=35, y=25),
                    dict(id='OUT', type='outfall', x=55, y=5), dict(id='CB2', type='catch_basin', x=45, y=45), dict(id='J2', type='junction', x=45, y=35)],
             pipes=[dict(from_node='CB', to_node='MH', diameter_m=0.3, length_m=30, slope=0.01),
                    dict(from_node='MH', to_node='OUT', diameter_m=0.15, length_m=30, slope=0.01),
                    dict(from_node='CB2', to_node='J2', diameter_m=0.3, length_m=10, slope=0.01)])
    Z = np.full((6, 6), 10.0); BOX = (0, 0, 60, 60)
    C = Coupler(N, Z, BOX, 10, chan=np.zeros((6, 6), bool), inlet_q=q1, log=lambda *a: None)
    assert C.cell['CB'] == (1, 1) and C.cell['OUT'] == (5, 5) and C.counts['inlets'] == 2 and 'J2' in C.net.dead_ends, C.counts
    chan = np.zeros((6, 6), bool); chan[3, 5] = True                       # J2 at (45,35): cell (2,4); channel cell (3,5) is [50,60]x[20,30] -> 5.0 m away
    C2 = Coupler(N, Z, BOX, 10, chan=chan, inlet_q=q1, log=lambda *a: None)
    assert 'J2' in C2.net.outlets and C2.counts['outlets_dead_end_near_water'] == 1, C2.counts
    # run the loop with a fake solver
    W = _FakeW(); wd = tempfile.mkdtemp()
    def fake_run():
        par = W.fs[f'{wd}/chunk.par']; h0 = W.fs[f'{wd}/chunk_start.wd']; r = W.fs[f'{wd}/chunk_rain.nc']; s = W.fs[f'{wd}/chunk_sink.asc']
        h = h0 + r / 3.6e6 * DT; rem = np.minimum(h, s / 3.6e6 * DT); h1 = h - rem
        W.fs[f'{wd}/chunk/c-0001.wd'] = h1; os.makedirs(f'{wd}/chunk', exist_ok=True); open(f'{wd}/chunk/c-0001.wd', 'w').write('x')
        net = float((r / 3.6e6 * DT * 100).sum() - (rem * 100).sum())
        open(f'{wd}/chunk/c.mass', 'w').write('Time a b c d Vol f g h i j Rain-(Inf+Evap)\n' + f'300 0 0 0 0 {h1.sum() * 100:.6f} 0 0 0 0 0 {net:.6f}\n')
    net_p = os.path.join(wd, 'net.json'); json.dump(N, open(net_p, 'w'))
    rain = np.zeros((2, 6, 6)); rain[0] = 50.0                              # 50 mm/h for 1 h, then dry
    rep = run_coupled(W, None, wd, net_p, Z, BOX, 10, rain, 2, 600, {}, chan=np.zeros((6, 6), bool), log=lambda *a: None, run_chunk=fake_run)
    # capture per CB cell per chunk <= q1 * DT; rain per cell per chunk = 50 mm/h * 100 m2 * 300 s = 0.4167 m3 < 15 m3: all rain on the CB cell is taken
    T = rep['totals_m3']
    assert rep['mass_balance']['rel'] < 1e-9 and T['captured_m3'] > 0, rep
    # J2 (dead end below CB2) surcharges everything CB2 takes onto its cell; MH->OUT (0.15 m pipe, ~0.015 m3/s) passes what CB delivers
    assert any(n['id'] == 'J2' for n in rep['first_overflowing_nodes']), rep['first_overflowing_nodes']
    # surcharge returned at the dead end is captured again by CB2 next chunk (closed loop): volume conserved in the fake grid
    assert len(rep['first_overflowing_nodes']) >= 1 and os.path.exists(f'{wd}/results/res-0002.wd') and f'{wd}/results/res.max' in W.fs
    # outfall water is returned at OUT's cell (5,5): it holds water after the storm although it has no inlet
    assert W.fs[f'{wd}/results/res.max'][5, 5] > 0
    # free inlet (no pipe): its capture leaves the domain and closes the balance
    rain2 = np.zeros((1, 6, 6)); rain2[0] = 50.0; W2 = _FakeW(); W = W2
    rep2 = run_coupled(W2, None, wd, net_p, Z, BOX, 10, rain2, 1, 600, {}, chan=np.zeros((6, 6), bool), log=lambda *a: None, run_chunk=fake_run)
    C3 = Coupler(N, Z, BOX, 10, chan=np.zeros((6, 6), bool), inlet_q=q1, log=lambda *a: None, free_inlets=[('F1', 25, 15), ('Fout', 99, 99)])
    assert C3.free == ['F1'] and C3.cell['F1'] == (4, 2), (C3.free, C3.cell.get('F1'))
    Sx, plan = C3.plan(np.zeros((6, 6)), np.full((6, 6), 10.0)); assert 'F1' in plan and Sx[4, 2] > 0
    C3.after(0, plan, sum(plan.values()) * DT); r3 = C3.report()
    assert abs(C3.T['free_inlets_left_m3'] - q1 * DT) < 1e-9 and r3['mass_balance']['rel'] < 1e-9, (dict(C3.T), r3['mass_balance'])
    # bdy cut per chunk: a ramp 0 -> 3600 s, values 0 -> 36; chunk at t0 = 600 holds 6 and 9
    bp = os.path.join(wd, 'run.bdy'); open(bp, 'w').write('# x\nin1\n2 seconds\n0.0 0\n36.0 3600\n')
    B = read_bdy(bp); txt = bdy_chunk(B, 600.0, DT).splitlines()
    assert txt[1:] == ['in1', '2 seconds', '6.00000 0', '9.00000 300'], txt
    # Amendment 4 (LF_DRAINNET_A4=1): same storm; the dead end J2 stores its pipe volume first, a cell with returned water plans no capture,
    # and no inlet plans more than its cell's own water; the balance still closes
    os.environ['LF_DRAINNET_A4'] = '1'
    try:
        W = _FakeW()
        rep4 = run_coupled(W, None, wd, net_p, Z, BOX, 10, rain, 2, 600, {}, chan=np.zeros((6, 6), bool), log=lambda *a: None, run_chunk=fake_run)
        T4 = rep4['totals_m3']; cap_j2 = math.pi * 0.3 * 0.3 / 4 * 10
        assert rep4['mass_balance']['rel'] < 1e-9, rep4['mass_balance']
        assert abs(T4['dead_end_storage_m3'] - min(cap_j2, T4['dead_end_storage_m3'])) < 0.1 and T4['dead_end_storage_m3'] > 0, T4
        assert T4['captured_m3'] <= T['captured_m3'] + 1e-6, (T4, T)
        C4 = Coupler(N, Z, BOX, 10, chan=np.zeros((6, 6), bool), inlet_q=q1, log=lambda *a: None)
        C4.ret[1, 4] = 5.0                                              # returned water on CB2's cell
        S4, p4 = C4.plan(np.full((6, 6), 0.001), np.zeros((6, 6)))
        assert 'CB2' not in p4 and abs(p4['CB'] - 0.001 * 100 / DT) < 1e-12, p4     # CB: only its own 1 mm over the chunk
    finally:
        os.environ.pop('LF_DRAINNET_A4', None)
    shutil.rmtree(wd, ignore_errors=True)
    print('selftest ok', json.dumps(dict(totals=T, balance=rep['mass_balance'], a4=rep4['totals_m3'])))


if __name__ == '__main__':
    selftest()
