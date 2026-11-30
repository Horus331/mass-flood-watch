"""Option (a) of docs/proto/drainage/SWMM_PLAN.md: capacity-limited routing of storm-drain inflow through a mapped network, with surcharge.

Used by the solver coupling (one call per exchange step dt); nothing here changes the live model.

    import route as RT
    net = RT.Network.load('data/drainage/marlborough/network.json', slope_fill=fn_or_None)
    out = net.step(inlet_inflow_m3s={node_id: q}, dt=300)   # -> dict(surcharge={node: m3/s}, outfall={node: m3/s}, routed={pipe: m3/s}, balance)
    python proto/drainage/route.py selftest

Rules (stated before any run; constants are from the sources named, not tuned):
  pipe capacity   Manning full flow, Q = (1/n) A R^(2/3) S^(1/2); circular A = pi D^2/4, R = D/4; box A = W H, R = A / (2(W+H));
                  n by material: concrete / RCP / clay 0.013, PVC / HDPE / plastic 0.011, corrugated metal 0.024, other 0.013
                  (FHWA HEC-22, 3rd ed., Table 6-14 typical values); slope = the pipe's own (inverts), else slope_fill(pipe) (lidar), floored at
                  0.5 % (SWMM_PLAN.md section 4)
  routing         each node passes on at most the summed capacity of its outgoing pipes, split in proportion to capacity; the rest is
                  surcharge at that node (returned to the surface by the coupling).  Instant within a step (dt = 5 min is longer than the
                  travel time of most town systems; travel time is option (b)'s job).  Directed loops are broken by dropping the back edge
                  found by a depth-first search from the outfalls (reported)
  outlets         nodes with no outgoing pipe: outfalls / headwalls discharge; any other dead end (junction, catch basin) is a surcharge
                  point (water has nowhere to go) and is reported
  balance         inflow = outfall + surcharge, to rounding, every step (checked)
"""
import json, math, os, sys
from collections import defaultdict, deque

N_BY_MATERIAL = [(('pvc', 'hdpe', 'plastic', 'poly'), 0.011), (('cmp', 'corrugated', 'metal'), 0.024)]
N_DEFAULT, S_MIN = 0.013, 0.005


def manning_n(material):
    m = (material or '').lower()
    for keys, n in N_BY_MATERIAL:
        if any(k in m for k in keys): return n
    return N_DEFAULT


def capacity(p, slope):
    D = p.get('diameter_m') or 0.305
    if p.get('shape') == 'box' and p.get('width_m'):
        W, H = p['width_m'], D; A = W * H; R = A / (2 * (W + H))
    else:
        A = math.pi * D * D / 4; R = D / 4
    return (1.0 / manning_n(p.get('material'))) * A * R ** (2.0 / 3.0) * math.sqrt(max(slope, S_MIN))


class Network:
    def __init__(self, N, slope_fill=None):
        self.nodes = {n['id']: n for n in N['nodes']}; self.pipes = N['pipes']
        self.slope_src = defaultdict(int); out = defaultdict(list); inn = defaultdict(list)
        for i, p in enumerate(self.pipes):
            s = p.get('slope')
            if s is not None and s > 0: self.slope_src['layer'] += 1
            else:
                s = slope_fill(p) if slope_fill else None
                self.slope_src['filled' if s is not None else 'floor'] += 1
            p['_s'] = max(s or 0.0, S_MIN); p['_q'] = capacity(p, p['_s'])
            out[p['from_node']].append(i); inn[p['to_node']].append(i)
        # break directed loops: DFS colouring, drop back edges
        color, dropped = {}, set()
        for s0 in list(self.nodes):
            if color.get(s0): continue
            stack = [(s0, iter(out[s0]))]; color[s0] = 1
            while stack:
                u, it = stack[-1]; e = next(it, None)
                if e is None: color[u] = 2; stack.pop(); continue
                v = self.pipes[e]['to_node']
                if color.get(v) == 1: dropped.add(e)
                elif not color.get(v): color[v] = 1; stack.append((v, iter(out[v])))
        self.dropped = dropped
        self.out = {u: [e for e in es if e not in dropped] for u, es in out.items()}
        indeg = defaultdict(int)
        for u, es in self.out.items():
            for e in es: indeg[self.pipes[e]['to_node']] += 1
        q = deque(n for n in self.nodes if indeg[n] == 0); order = []
        while q:
            u = q.popleft(); order.append(u)
            for e in self.out.get(u, []):
                v = self.pipes[e]['to_node']; indeg[v] -= 1
                if indeg[v] == 0: q.append(v)
        self.order = order
        self.outlets = {n for n, x in self.nodes.items() if not self.out.get(n) and x['type'] in ('outfall', 'headwall')}
        self.dead_ends = {n for n in self.nodes if not self.out.get(n) and n not in self.outlets}

    @classmethod
    def load(cls, path, slope_fill=None):
        return cls(json.load(open(path)), slope_fill)

    def step(self, inlet_inflow_m3s, dt=300.0):
        flow = defaultdict(float)
        for n, q in inlet_inflow_m3s.items():
            if n in self.nodes and q > 0: flow[n] += q
        tot_in = sum(flow.values()); sur, outf, routed = defaultdict(float), defaultdict(float), {}
        for u in self.order:
            q = flow.get(u, 0.0)
            if q <= 0: continue
            es = self.out.get(u, [])
            if not es:
                (outf if u in self.outlets else sur)[u] += q; continue
            cap = sum(self.pipes[e]['_q'] for e in es); pas = min(q, cap)
            if q > cap: sur[u] += q - cap
            for e in es:
                f = pas * self.pipes[e]['_q'] / cap; routed[e] = f; flow[self.pipes[e]['to_node']] += f
        bal = tot_in - sum(outf.values()) - sum(sur.values())
        return dict(surcharge=dict(sur), outfall=dict(outf), routed=routed, inflow=tot_in, balance_m3s=bal,
                    balance_rel=abs(bal) / tot_in if tot_in > 0 else 0.0)

    def summary(self):
        caps = sorted(p['_q'] for p in self.pipes) or [0.0]
        return dict(pipes=len(self.pipes), dropped_loop_edges=len(self.dropped), outlets=len(self.outlets), dead_ends=len(self.dead_ends),
                    slope_source=dict(self.slope_src), capacity_m3s_p10_p50_p90=[round(caps[int(f * (len(caps) - 1))], 3) for f in (0.1, 0.5, 0.9)])


def selftest():
    # CB1 -> MH1 -> OUT1, CB2 -> MH1; small pipe MH1->OUT1 surcharges
    N = dict(nodes=[dict(id='CB1', type='catch_basin'), dict(id='CB2', type='catch_basin'), dict(id='MH1', type='manhole'),
                    dict(id='OUT1', type='outfall'), dict(id='J', type='junction')],
             pipes=[dict(from_node='CB1', to_node='MH1', diameter_m=0.3, slope=0.01, material='RCP'),
                    dict(from_node='CB2', to_node='MH1', diameter_m=0.3, slope=0.01, material='RCP'),
                    dict(from_node='MH1', to_node='OUT1', diameter_m=0.3, slope=0.01, material='RCP'),
                    dict(from_node='J', to_node='CB1', diameter_m=0.3, slope=0.01)])
    net = Network(N)
    q1 = capacity(N['pipes'][2], 0.01)
    assert abs(q1 - (1 / 0.013) * (math.pi * 0.09 / 4) * (0.075 ** (2 / 3)) * 0.1) < 1e-9 and 0.09 < q1 < 0.1, q1   # ~0.096 m3/s
    r = net.step({'CB1': q1 * 0.8, 'CB2': q1 * 0.8})
    assert abs(r['outfall']['OUT1'] - q1) < 1e-9 and abs(r['surcharge']['MH1'] - 0.6 * q1) < 1e-9 and r['balance_rel'] < 1e-12, r
    r2 = net.step({'CB1': q1 * 0.3})
    assert not r2['surcharge'] and abs(r2['outfall']['OUT1'] - 0.3 * q1) < 1e-12
    # a loop is broken and a dead end surcharges
    N2 = dict(nodes=[dict(id='A', type='manhole'), dict(id='B', type='manhole'), dict(id='C', type='junction')],
              pipes=[dict(from_node='A', to_node='B', diameter_m=0.3, slope=0.01), dict(from_node='B', to_node='A', diameter_m=0.3, slope=0.01),
                     dict(from_node='B', to_node='C', diameter_m=0.3, slope=0.01)])
    n2 = Network(N2); r3 = n2.step({'A': 0.01})
    assert len(n2.dropped) == 1 and abs(sum(r3['surcharge'].values()) - 0.01) < 1e-12 and 'C' in n2.dead_ends, (n2.dropped, r3)
    assert manning_n('Corrugated Metal Pipe') == 0.024 and manning_n('PVC') == 0.011 and manning_n('RCP') == 0.013
    print('selftest ok')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'summary':
        print(json.dumps(Network.load(sys.argv[2]).summary(), indent=1))
    else:
        selftest()
