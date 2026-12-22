"""Rivers that enter the District 3 shadow-run box with no upstream water (24 Dec 2026 forward test, PREREG Amendment 4).

The District shadow runs (proto/turing/forecast_d3.slurm, BOX 128000,856000,206000,946000, EPSG:26986) set no LF_INFLOW, so a river
that enters the box brings none of the water from its basin outside the box. This lists:
  1. every river entering the box with at least 10 km2 upstream (sim/colab/lf_inflow.py grid_entries on the channels30 grid), and
  2. every District 3 USGS gauge in the box (docs/site/data/live/gauges.json) with its NLDI basin, the share of the basin inside the box,
     and the tag "edge-starved" when more than 20 % of the basin lies outside the box (all of that area reaches the gauge only through
     entries that get no inflow), plus the entries whose water the gauge would have received.
Runs on GitHub Actions (channels30 is on Hugging Face, NLDI is a USGS web service). No model change.

    python proto/edge_inflow.py --out docs/proto/prospective/dec2026_24
"""
import argparse, csv, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
DBOX = (128000.0, 856000.0, 206000.0, 946000.0)
MIN_KM2 = 10.0
STARVED = 0.20


def log(*a): print(*a, flush=True, file=sys.stderr)


def main(a):
    import lf_inflow as LI
    from huggingface_hub import hf_hub_download
    from pyproj import Transformer
    REPO = os.environ.get('HF_REPO', 'Horus331/mass-flood-watch-data')
    tok = os.environ.get('HF_TOKEN')
    try:
        import w9_lisflood as W; REPO = W.REPO
    except Exception as e: log('w9 import (repo name):', repr(e)[:120])
    D = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=tok))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=tok)))
    E0 = LI.grid_entries(D['area'], D['chan'], M['box'], M['res_m'], DBOX, MIN_KM2)
    log(len(E0), 'crossings >=', MIN_KM2, 'km2 before the direction test')
    tf = Transformer.from_crs(4326, 26986, always_xy=True); back = Transformer.from_crs(26986, 4326, always_xy=True)
    # EDGE1 (22 Dec 2026): every crossing's direction from the river's downstream main stem (NLDI), the grid's own reading beside it
    E, EX = [], []
    for e in E0:
        c = None
        for (x, y) in e['cand'][:1] + e['cand'][1:]:
            c = LI.comid_at(x, y, log=log)
            if c: break
        fin = LI.flows_into_box(c, DBOX, tf, log=log) if c else None
        e.update(comid=c, direction='entry' if fin else ('exit' if fin is False else 'unknown'),
                 direction_source='NLDI downstream main stem, end of the first 10 km' if fin is not None else 'none (NLDI no answer)')
        (E if e['direction'] != 'exit' else EX).append(e); log(e['edge'], e['up_km2_grid'], e['dir_grid'], e['direction'], c)
    G = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'live', 'gauges.json')))['gauges']
    rows = []
    for g in G:
        x, y = tf.transform(g['lon'], g['lat'])
        if not (DBOX[0] <= x < DBOX[2] and DBOX[1] <= y < DBOX[3]): continue
        r = dict(site=g['site'], name=g.get('name'), drain_km2_usgs=round((g.get('drain_mi2') or 0) * 2.58999, 1), x=round(x), y=round(y))
        try:
            B = None
            for split in ('true', 'false'):
                try: B = LI.nldi(f"nwissite/USGS-{g['site']}/basin", dict(splitCatchment=split, simplified='false'))
                except Exception as e: log('  basin', g['site'], split, repr(e)[:100])
                if B and B.get('features'): break
            R = [(LI.project(tf, o), [LI.project(tf, h) for h in hs]) for f in B['features'] for o, hs in LI.poly_rings(f['geometry'])]
            tot, ins = LI.poly_area_in_box(R, DBOX)
            share = ins / tot if tot else None
            fed = [i for i, e in enumerate(E) if any(LI.point_in_ring(c[0], c[1], o) for c in e['cand'] for o, _ in R)]
            r.update(basin_km2=round(tot, 1), in_box_km2=round(ins, 1), share_in_box=round(share, 3) if share is not None else None,
                     outside_km2=round(tot - ins, 1), edge_starved=bool(share is not None and 1 - share > STARVED),
                     entries=';'.join(f"E{i + 1}" for i in fed), entries_up_km2=round(sum(E[i]['up_km2_grid'] for i in fed), 1))
        except Exception as e:
            r['error'] = repr(e)[:200]
        rows.append(r); log(r)
    # per entry: the gauges whose basin contains it; the nearest downstream gauge inside the box = the smallest such basin
    for i, e in enumerate(EX):
        lo, la = back.transform(e['x'], e['y']); e.update(id=f'X{i + 1}', lon=round(lo, 5), lat=round(la, 5))
    for i, e in enumerate(E):
        lo, la = back.transform(e['x'], e['y'])
        hit = [r for r in rows if f'E{i + 1}' in (r.get('entries') or '').split(';')]
        hit.sort(key=lambda r: r.get('basin_km2') or 1e12)
        e.update(id=f'E{i + 1}', lon=round(lo, 5), lat=round(la, 5), gauges_downstream=';'.join(r['site'] for r in hit),
                 nearest_gauge=hit[0]['site'] if hit else '', nearest_gauge_name=(hit[0].get('name') or '') if hit else '')
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'EDGE_INFLOW.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['entry', 'edge', 'x', 'y', 'lon', 'lat', 'up_km2', 'direction', 'direction_source', 'grid_reading', 'comid', 'nearest_gauge', 'nearest_gauge_name', 'gauges_downstream'])
        for e in E: w.writerow([e['id'], e['edge'], e['x'], e['y'], e['lon'], e['lat'], e['up_km2_grid'], e['direction'], e['direction_source'], e['dir_grid'], e['comid'], e['nearest_gauge'], e['nearest_gauge_name'], e['gauges_downstream']])
        for e in EX: w.writerow([e['id'], e['edge'], e['x'], e['y'], e['lon'], e['lat'], e['up_km2_grid'], 'exit (not an entry)', e['direction_source'], e['dir_grid'], e['comid'], '', '', ''])
    with open(os.path.join(a.out, 'EDGE_GAUGES.csv'), 'w', newline='') as f:
        k = ['site', 'name', 'drain_km2_usgs', 'basin_km2', 'in_box_km2', 'outside_km2', 'share_in_box', 'edge_starved', 'entries', 'entries_up_km2', 'error']
        w = csv.DictWriter(f, fieldnames=k, extrasaction='ignore'); w.writeheader(); [w.writerow(r) for r in rows]
    json.dump(dict(box=DBOX, min_km2=MIN_KM2, crossings_before=len(E0), entries_after=len(E), exits=[{k: v for k, v in e.items() if k != 'cand'} for e in EX],
                   method='EDGE1: direction from the NLDI downstream main stem of each crossing (5 km); exits listed apart', starved_if_outside_share_over=STARVED, entries=[{k: v for k, v in e.items() if k != 'cand'} for e in E], gauges=rows),
              open(os.path.join(a.out, 'EDGE_INFLOW.json'), 'w'), indent=1)
    print(json.dumps(dict(crossings=len(E0), entries=len(E), exits=len(EX), gauges=len(rows), edge_starved=[r['site'] for r in rows if r.get('edge_starved')])))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); main(ap.parse_args())
