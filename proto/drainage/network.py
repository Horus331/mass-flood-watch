"""Storm-drain networks in one schema (docs/proto/drainage/SWMM_PLAN.md section 4), from the public town layers in data/drainage/<town>/.

    python proto/drainage/network.py build marlborough    # -> data/drainage/marlborough/network.json + docs/proto/drainage/NETWORK_marlborough.md
    python proto/drainage/network.py build fitchburg
    python proto/drainage/network.py build westborough
    python proto/drainage/network.py selftest

Schema
  pipes: id, from_node, to_node, diameter_m, shape, material, length_m, inv_up_m, inv_dn_m, slope, source, filled[]
  nodes: id, type (catch_basin / manhole / outfall / junction / headwall / structure), x, y (EPSG:26986), rim_m, invert_m, source, filled[]
Rules (stated before any model use; every filled value is listed in `filled`):
  connectivity  the layer's own structure ids (Marlborough USMH/DSMH, Fitchburg usfacid/dsfacid, Westborough p_fr_struct/p_to_struct) when the id exists in a point layer;
                otherwise the pipe end is snapped to the nearest structure within SNAP_M, else to a junction shared by pipe ends within
                JOIN_M; no pipe is invented
  diameter      the layer value (inches -> m) when 4-120 in; else the median of the pipes sharing a node; else 12 in (300 mm)
  inverts       the layer value (feet -> m) when inside the plausible range for the town (rim elevations come later from 1 m lidar,
                and an invert more than 10 m from the lidar ground is dropped then); else left empty here and filled from lidar
                (rim - 1.2 m cover) in the coupling step
  direction     from the inverts when both are known and differ by > 0.01 m; else the layer's from/to order
QA (reported): pipes, nodes, share with each value from the layer, orphan nodes, connected systems, systems with an outfall, loops.
"""
import json, math, os, statistics, sys
from collections import defaultdict

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SNAP_M, JOIN_M, FT = 3.0, 1.0, 0.3048
DIAM_IN_OK = (4, 120)

TOWNS = {
    'marlborough': dict(
        pipes='8_drain_pipe.geojson', up='USMH', dn='DSMH', diam='Diameter', inv_up='UpstreamIn', inv_dn='Downstream', material='Material',
        inv_range_ft=(150, 650),
        points=[('15_catch_basin.geojson', 'FeattureID', 'catch_basin'), ('83_drain_manhole.geojson', 'FeatureID', 'manhole'),
                ('0_outfall.geojson', 'FeatureID', 'outfall'), ('4_headwall.geojson', 'FeatureID', 'headwall'),
                ('3_outlet_control_structure.geojson', 'FeatureID', 'structure')]),
    'fitchburg': dict(
        pipes='120_fitchburgma_drainpipes_7_22_2026_arcadis.geojson', up='usfacid', dn='dsfacid', diam='diameterh', diam_w='diameterw',
        inv_up='upelev', inv_dn='downelev', material='material', inv_range_ft=(250, 1400),
        points=[('112_fitchburgma_outfalls_7_22_2026_arcadis.geojson', 'assetid', 'outfall'),
                ('118_fitchburgma_drainmanholes_7_22_2026_arcadis.geojson', 'assetid', 'manhole'),
                ('111_fitchburgma_catchbasins_7_22_2026_arcadis.geojson', 'assetid', 'catch_basin')]),
    'westborough': dict(
        pipes='6_gravity_drains.geojson', up='p_fr_struct', dn='p_to_struct', diam='p_diameter', inv_up='p_upelev', inv_dn='p_downelev',
        material='p_material', inv_range_ft=(200, 800),
        points=[('25_outfall.geojson', 'p_facilityid', 'outfall'), ('29_drain_manhole.geojson', 'p_facilityid', 'manhole'),
                ('24_catchbasins.geojson', 'p_facilityid', 'catch_basin')]),
}


def proj():
    from pyproj import Transformer
    t = Transformer.from_crs('EPSG:4326', 'EPSG:26986', always_xy=True)
    return lambda lon, lat: t.transform(lon, lat)


def num(v):
    try:
        x = float(v); return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def lines_of(g):
    if not g: return []
    if g['type'] == 'LineString': return [g['coordinates']]
    if g['type'] == 'MultiLineString': return g['coordinates']
    return []


def build(town, tr=None):
    C = TOWNS[town]; d = os.path.join(ROOT, 'data', 'drainage', town); tr = tr or proj()
    nodes = {}
    for fn, key, typ in C['points']:
        p = os.path.join(d, fn)
        if not os.path.exists(p): continue
        for f in json.load(open(p))['features']:
            pid = str((f['properties'] or {}).get(key) or '').strip(); g = f.get('geometry')
            if not pid or not g or g['type'] != 'Point': continue
            x, y = tr(*g['coordinates'][:2])
            nodes.setdefault(pid, dict(id=pid, type=typ, x=round(x, 2), y=round(y, 2), rim_m=None, invert_m=None, source=town, filled=[]))
    # spatial index of structures
    cell = 25.0; grid = defaultdict(list)
    for n in nodes.values(): grid[(int(n['x'] // cell), int(n['y'] // cell))].append(n['id'])

    def nearest(x, y, r):
        best = (r + 1e-9, None)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for nid in grid.get((int(x // cell) + i, int(y // cell) + j), []):
                    n = nodes[nid]; dd = math.hypot(n['x'] - x, n['y'] - y)
                    if dd < best[0]: best = (dd, nid)
        return best[1]

    junctions = {}
    def junction(x, y):
        k = (round(x / JOIN_M), round(y / JOIN_M))
        if k not in junctions:
            jid = f'J{len(junctions) + 1}'; junctions[k] = jid
            nodes[jid] = dict(id=jid, type='junction', x=round(x, 2), y=round(y, 2), rim_m=None, invert_m=None, source='pipe ends', filled=['node created at a pipe end'])
        return junctions[k]

    pipes = []; lo, hi = C['inv_range_ft']; stats = defaultdict(int)
    for f in json.load(open(os.path.join(d, C['pipes'])))['features']:
        pr = f['properties'] or {}; L = lines_of(f.get('geometry'))
        if not L or len(L[0]) < 2: stats['no_geometry'] += 1; continue
        pts = [tr(*c[:2]) for part in L for c in part]
        length = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
        filled = []
        def end(idkey, pt):
            v = str(pr.get(idkey) or '').strip()
            if v and v in nodes: stats['end_by_id'] += 1; return v
            nid = nearest(pt[0], pt[1], SNAP_M)
            if nid: stats['end_by_snap'] += 1; filled.append(f'{idkey}: snapped to {nid}'); return nid
            stats['end_by_junction'] += 1; return junction(*pt)
        a, b = end(C['up'], pts[0]), end(C['dn'], pts[-1])
        dia = num(pr.get(C['diam']))
        dia_m = round(dia * 0.0254, 3) if dia and DIAM_IN_OK[0] <= dia <= DIAM_IN_OK[1] else None
        w = num(pr.get(C.get('diam_w'))) if C.get('diam_w') else None
        shape = 'box' if (dia_m and w and DIAM_IN_OK[0] <= w <= DIAM_IN_OK[1] and abs(w - dia) > 0.5) else 'circular'
        iu, idn = num(pr.get(C['inv_up'])), num(pr.get(C['inv_dn']))
        iu = round(iu * FT, 2) if iu and lo <= iu <= hi else None; idn = round(idn * FT, 2) if idn and lo <= idn <= hi else None
        if iu is not None and idn is not None and idn - iu > 0.01:
            a, b, iu, idn = b, a, idn, iu; filled.append('direction reversed by inverts')
        pipes.append(dict(id=str(pr.get('PIPE_ID') or pr.get('assetid') or pr.get('OBJECTID') or len(pipes)), from_node=a, to_node=b,
                          diameter_m=dia_m, shape=shape, width_m=round(w * 0.0254, 3) if shape == 'box' else None,
                          material=(str(pr.get(C['material']) or '').strip() or None), length_m=round(length, 2),
                          inv_up_m=iu, inv_dn_m=idn, slope=round((iu - idn) / length, 5) if iu is not None and idn is not None and length > 1 else None,
                          source=town, filled=filled))
    # diameter fill: median of pipes sharing a node, else 12 in
    by_node = defaultdict(list)
    for p in pipes:
        by_node[p['from_node']].append(p); by_node[p['to_node']].append(p)
    for p in pipes:
        if p['diameter_m'] is None:
            nb = [q['diameter_m'] for n in (p['from_node'], p['to_node']) for q in by_node[n] if q is not p and q['diameter_m']]
            if nb: p['diameter_m'] = round(statistics.median(nb), 3); p['filled'].append('diameter: median of connected pipes')
            else: p['diameter_m'] = 0.305; p['filled'].append('diameter: 12 in default')
    # QA
    used = {p['from_node'] for p in pipes} | {p['to_node'] for p in pipes}
    adj = defaultdict(set)
    for p in pipes: adj[p['from_node']].add(p['to_node']); adj[p['to_node']].add(p['from_node'])
    seen, comps = set(), []
    for n in used:
        if n in seen: continue
        st, comp = [n], []
        seen.add(n)
        while st:
            u = st.pop(); comp.append(u)
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        comps.append(comp)
    with_out = sum(1 for c in comps if any(nodes[x]['type'] in ('outfall', 'headwall') for x in c))
    # directed cycles (iterative DFS colouring)
    out = defaultdict(list)
    for p in pipes: out[p['from_node']].append(p['to_node'])
    color, loops = {}, 0
    for s in used:
        if color.get(s): continue
        stack = [(s, iter(out[s]))]; color[s] = 1
        while stack:
            u, it = stack[-1]
            nxt = next(it, None)
            if nxt is None: color[u] = 2; stack.pop(); continue
            c = color.get(nxt, 0)
            if c == 1: loops += 1
            elif c == 0: color[nxt] = 1; stack.append((nxt, iter(out[nxt])))
    n_p = len(pipes)
    qa = dict(town=town, pipes=n_p, nodes_used=len(used), structures=sum(1 for n in nodes.values() if n['type'] != 'junction'),
              junctions_created=len(junctions), orphan_structures=sum(1 for n in nodes.values() if n['type'] != 'junction' and n['id'] not in used),
              ends_by_id=stats['end_by_id'], ends_by_snap=stats['end_by_snap'], ends_by_junction=stats['end_by_junction'],
              no_geometry=stats['no_geometry'],
              diameter_from_layer=round(sum(1 for p in pipes if not any(s.startswith('diameter') for s in p['filled'])) / n_p, 3),
              both_inverts_from_layer=round(sum(1 for p in pipes if p['inv_up_m'] is not None and p['inv_dn_m'] is not None) / n_p, 3),
              systems=len(comps), systems_with_outfall=with_out, pipes_in_systems_with_outfall=None, directed_loops=loops,
              length_km=round(sum(p['length_m'] for p in pipes) / 1000, 1))
    inc = {x for c in comps if any(nodes[y]['type'] in ('outfall', 'headwall') for y in c) for x in c}
    qa['pipes_in_systems_with_outfall'] = round(sum(1 for p in pipes if p['from_node'] in inc) / n_p, 3)
    return dict(about='Storm-drain network in the SWMM_PLAN.md schema; built by proto/drainage/network.py from the public town layers '
                      '(provenance.json in the same folder). Not used by the model until a pre-registered test.',
                town=town, crs='EPSG:26986', qa=qa, nodes=[nodes[n] for n in sorted(used)], pipes=pipes)


def cmd_build(town):
    N = build(town); d = os.path.join(ROOT, 'data', 'drainage', town)
    json.dump(N, open(os.path.join(d, 'network.json'), 'w'), separators=(',', ':'))
    q = N['qa']; md = os.path.join(ROOT, 'docs', 'proto', 'drainage', f'NETWORK_{town}.md')
    L = [f'# Storm-drain network: {town} (built {__import__("datetime").date.today()})', '', 'Built by `proto/drainage/network.py` (rules in its header). Not used by the model.', '',
         '| Check | Value |', '|---|---|'] + [f'| {k} | {v} |' for k, v in q.items()]
    open(md, 'w').write('\n'.join(L) + '\n'); print(json.dumps(q, indent=1))


def cmd_selftest():
    tr = lambda lon, lat: (lon * 1000.0, lat * 1000.0)
    import tempfile
    t = tempfile.mkdtemp(); d = os.path.join(t, 'data', 'drainage', 'tst'); os.makedirs(d)
    pts = dict(type='FeatureCollection', features=[dict(geometry=dict(type='Point', coordinates=c), properties=dict(ID=i)) for i, c in
                                                     (('CB1', [0, 0]), ('MH1', [0.1, 0]), ('OUT1', [0.2, 0]))])
    json.dump(pts, open(os.path.join(d, 'p.geojson'), 'w'))
    pipes = dict(type='FeatureCollection', features=[
        dict(geometry=dict(type='LineString', coordinates=[[0, 0], [0.1, 0]]), properties=dict(U='CB1', D='MH1', DI=12, IU=300, ID=299)),
        dict(geometry=dict(type='LineString', coordinates=[[0.1, 0], [0.2, 0.0001]]), properties=dict(U='', D='', DI=None, IU=290, ID=295))])
    json.dump(pipes, open(os.path.join(d, 'q.geojson'), 'w'))
    global ROOT
    old = ROOT; ROOT = t
    TOWNS['tst'] = dict(pipes='q.geojson', up='U', dn='D', diam='DI', inv_up='IU', inv_dn='ID', material='M', inv_range_ft=(100, 500),
                        points=[('p.geojson', 'ID', 'manhole')])
    try:
        N = build('tst', tr)
    finally:
        ROOT = old
    P = N['pipes']
    assert P[0]['from_node'] == 'CB1' and P[0]['to_node'] == 'MH1' and P[0]['diameter_m'] == 0.305
    assert P[1]['from_node'] == 'OUT1' and 'direction reversed by inverts' in P[1]['filled'], P[1]       # 290 -> 295 ft runs uphill: reversed
    assert P[1]['diameter_m'] == 0.305 and 'diameter: median of connected pipes' in P[1]['filled']
    assert N['qa']['systems'] == 1 and N['qa']['ends_by_snap'] == 2
    print('selftest ok')


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    cmd_build(sys.argv[2]) if c == 'build' else cmd_selftest()
