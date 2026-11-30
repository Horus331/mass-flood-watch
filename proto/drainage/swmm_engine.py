"""Option (b) of docs/proto/drainage/SWMM_PLAN.md: the mapped network in EPA SWMM 5.2 (PySWMM 2.2, BSD-2-Clause; engine public domain),
dynamic wave, with the same step() interface as route.Network so proto/drainage/couple.py can use either (LF_DRAINNET_ENGINE=swmm).

    eng = SwmmEngine(nodes, pipes, outlets, rim_of, workdir)       # writes and opens the .inp
    R = eng.step({node: q_m3s}, dt=300)                             # -> surcharge {node: m3/s}, outfall {node: m3/s}, inflow, balance_m3s
    eng.close()
    python proto/drainage/swmm_engine.py selftest

Rules (stated before any run; nothing tuned):
  junction invert  min(rim - 1.2 m cover, the layer inverts of its pipes); rim = lidar ground at the node (rim_of); max depth = rim - invert;
                   a layer invert above the rim or more than 10 m below it is dropped (network.py rule; a fake-rim check gave a 7 % SWMM
                   continuity error from such mismatches, 0.8 % without them)
  conduits         circular (diameter) or closed rectangle (H x W); Manning n by material as route.py (HEC-22); offsets = layer invert -
                   node invert where the layer has an invert, else 0; length >= 1 m
  outfalls         the coupler's outlets (mapped outfalls / headwalls, dead ends within 10 m of open water, pipes leaving the box): each
                   stays a junction and drains through a 1 m, 2 x 2 m open link to its own FREE outfall node (SWMM: one link per outfall)
  dead ends        other nodes with no outgoing pipe stay junctions: when full they flood (returned to the surface by the coupler)
  surface          no ponding in SWMM (ALLOW_PONDING NO): flooded volume leaves SWMM and goes back to the 2D model at that node's cell
  options          FLOW_UNITS CMS, DYNWAVE, ROUTING_STEP 2 s, variable step 0.75, min surface area 1.167 m2 (SWMM default), INERTIAL_DAMPING PARTIAL
Per step: flooding (node statistics) and outfall (cumulative inflow) volumes are differences of SWMM's own cumulative counters, so the volumes returned are exact; the
lateral inflow is held for the step; balance_m3s = inflow - outfall - flooding - storage change (SWMM's own continuity error is reported).
"""
import datetime as dt, math, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import route as RT

COVER_M = 1.2


def _sid(k): return 'N' + ''.join(c if c.isalnum() else '_' for c in str(k))[:60]


class SwmmEngine:
    def __init__(self, nodes, pipes, outlets, rim_of, workdir, hours=48):
        from pyswmm import Simulation, Nodes, Links
        os.makedirs(workdir, exist_ok=True); self.inp = os.path.join(workdir, 'net.inp')
        self.ids = {k: _sid(k) for k in nodes}; inv = {}
        rim = {k: rim_of(k) for k in nodes}
        pin = defaultdict(list)       # layer inverts of the pipes at each node (one pass, not per node)
        ok = lambda k, v: v is not None and (rim[k] is None or rim[k] - 10.0 <= v <= rim[k])   # network.py rule: > 10 m from the lidar ground, or above it -> dropped
        pipes = [dict(p, inv_up_m=p.get('inv_up_m') if ok(p['from_node'], p.get('inv_up_m')) else None,
                      inv_dn_m=p.get('inv_dn_m') if ok(p['to_node'], p.get('inv_dn_m')) else None) for p in pipes if p['from_node'] in nodes and p['to_node'] in nodes]
        self.inverts_dropped = sum(1 for p in pipes for e in ('inv_up_m', 'inv_dn_m') if p.get(e) is None)
        for p in pipes:
            if p.get('inv_up_m') is not None: pin[p['from_node']].append(p['inv_up_m'])
            if p.get('inv_dn_m') is not None: pin[p['to_node']].append(p['inv_dn_m'])
        for k in nodes:
            r = rim[k] if rim[k] is not None else (min(pin[k]) + COVER_M if pin[k] else 0.0)
            inv[k] = min([r - COVER_M] + pin[k])
        self.inv = inv; self.outlets = set(outlets)
        t0 = dt.datetime(2000, 1, 1); t1 = t0 + dt.timedelta(hours=hours)
        L = ['[TITLE]', 'mass-flood-watch drainage option (b)', '[OPTIONS]', 'FLOW_UNITS CMS', 'INFILTRATION HORTON', 'FLOW_ROUTING DYNWAVE',
             f'START_DATE {t0:%m/%d/%Y}', 'START_TIME 00:00:00', f'END_DATE {t1:%m/%d/%Y}', f'END_TIME {t1:%H:%M:%S}',
             'REPORT_STEP 01:00:00', 'ROUTING_STEP 2', 'VARIABLE_STEP 0.75', 'ALLOW_PONDING NO', 'INERTIAL_DAMPING PARTIAL',
             'NORMAL_FLOW_LIMITED BOTH', 'MIN_SURFAREA 1.167', 'SKIP_STEADY_STATE NO', '[REPORT]', 'INPUT NO', 'CONTROLS NO', 'NODES NONE', 'LINKS NONE',
             '[JUNCTIONS]']
        # every outlet stays a junction and drains through a 1 m, 2 m wide link to its own FREE outfall node (SWMM allows one link per
        # outfall; mapped outfalls can have several pipes); the outfall's cumulative inflow is the volume leaving the network there
        for k in nodes:
            r = rim[k] if rim[k] is not None else inv[k] + COVER_M
            L.append(f'{self.ids[k]} {inv[k]:.3f} {max(r - inv[k], 0.3):.3f} 0 0 0')
        L.append('[OUTFALLS]')
        self.oid = {k: self.ids[k] + '_O' for k in self.outlets if k in nodes}
        for k, o in self.oid.items(): L.append(f'{o} {inv[k] - 0.01:.3f} FREE NO')
        L += ['[CONDUITS]']; xs = ['[XSECTIONS]']; seen = set()
        for k, o in self.oid.items():
            L.append(f'{o}L {self.ids[k]} {o} 1.0 0.013 0 0 0 0'); xs.append(f'{o}L RECT_OPEN 2.0 2.0 0 0 1')
        for i, p in enumerate(pipes):
            a, b = p['from_node'], p['to_node']
            if a not in nodes or b not in nodes or a == b: continue
            cid = f'C{i}'; seen.add(cid)
            ln = max(p.get('length_m') or 1.0, 1.0); n = RT.manning_n(p.get('material'))
            o1 = max((p['inv_up_m'] - inv[a]) if p.get('inv_up_m') is not None else 0.0, 0.0)
            o2 = max((p['inv_dn_m'] - inv[b]) if p.get('inv_dn_m') is not None else 0.0, 0.0)
            L.append(f'{cid} {self.ids[a]} {self.ids[b]} {ln:.2f} {n} {o1:.3f} {o2:.3f} 0 0')
            D = p.get('diameter_m') or 0.305
            xs.append(f'{cid} RECT_CLOSED {D:.3f} {p["width_m"]:.3f} 0 0 1' if p.get('shape') == 'box' and p.get('width_m') else f'{cid} CIRCULAR {D:.3f} 0 0 0 1')
        L += xs; L += ['[COORDINATES]'] + [f'{self.ids[k]} {v["x"]:.2f} {v["y"]:.2f}' for k, v in nodes.items()]
        open(self.inp, 'w').write('\n'.join(L) + '\n')
        self.sim = Simulation(self.inp); self.sim.start(); NN = Nodes(self.sim)
        by = {n.nodeid: n for n in NN}      # one pass (Nodes[...] scans the list each time: 199 s on Marlborough)
        self.N = {k: by[self.ids[k]] for k in nodes}; self.O = {k: by[o] for k, o in self.oid.items()}; self.L = list(Links(self.sim))
        self.prev_flood = defaultdict(float); self.prev_out = defaultdict(float); self.prev_vol = self._volume(); self.t = 0.0

    def _volume(self):     # water in the network: junctions + conduits
        return sum(n.volume for n in self.N.values()) + sum(l.volume for l in self.L)

    def step(self, inlet_inflow_m3s, dt=300.0):
        for k, n in self.N.items(): n.generated_inflow(0.0)
        tot = 0.0
        for k, q in inlet_inflow_m3s.items():
            if k in self.N and q > 0: self.N[k].generated_inflow(q); tot += q
        self.sim.step_advance(int(round(dt))); self.sim.__next__(); self.t += dt
        sur, outf = {}, {}
        for k, n in self.O.items():
            v = n.cumulative_inflow; d = v - self.prev_out[k]; self.prev_out[k] = v   # an outfall's cumulative inflow = its outflow (m3)
            if d > 0: outf[k] = d / dt
        for k, n in self.N.items():
            v = n.statistics['flooding_volume']; d = v - self.prev_flood[k]; self.prev_flood[k] = v
            if d > 0: sur[k] = d / dt
        vol = self._volume(); dvol = vol - self.prev_vol; self.prev_vol = vol
        bal = tot - sum(outf.values()) - sum(sur.values()) - dvol / dt
        return dict(surcharge=sur, outfall=outf, routed={}, inflow=tot, balance_m3s=bal, balance_rel=abs(bal) / tot if tot > 0 else 0.0,
                    storage_m3=vol)

    def close(self):
        err = dict(routing_error_pct=self.sim.flow_routing_error)
        self.sim.report(); self.sim.close(); return err


def selftest():
    import tempfile
    nodes = {'CB1': dict(x=0, y=0, type='catch_basin'), 'MH': dict(x=30, y=0, type='manhole'), 'OUT': dict(x=60, y=0, type='outfall')}
    pipes = [dict(from_node='CB1', to_node='MH', diameter_m=0.3, length_m=30), dict(from_node='MH', to_node='OUT', diameter_m=0.15, length_m=30)]
    rim = {'CB1': 10.0, 'MH': 9.7, 'OUT': 9.0}
    E = SwmmEngine(nodes, pipes, {'OUT'}, rim.get, tempfile.mkdtemp(), hours=2)
    tin = tout = tsur = 0.0
    for k in range(12):
        R = E.step({'CB1': 0.08 if k < 6 else 0.0}, 300)
        tin += R['inflow'] * 300; tout += sum(R['outfall'].values()) * 300; tsur += sum(R['surcharge'].values()) * 300
    err = E.close(); left = E.prev_vol
    print(f'in {tin:.1f} m3, out {tout:.1f}, flooded {tsur:.1f}, stored {left:.2f}, SWMM routing error {err["routing_error_pct"]:.3f} %')
    assert tsur > 0, 'the 0.15 m pipe must surcharge 0.08 m3/s'
    assert abs(tin - tout - tsur - left) / tin < 0.02, (tin, tout, tsur, left)
    print('selftest ok')


if __name__ == '__main__':
    selftest()
