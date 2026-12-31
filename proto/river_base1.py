"""RIVER_BASE1 step 0 (docs/proto/calib/PREREG_RIVER_BASE1.md): count the cells whose start water LF_BASEFLOW_WATER=0 removes, split by
drainage area, from two finished zero-rain runs of the same box that differ only in that setting (START_POOL1 arms 1 and 1b).  No model run.

    python proto/river_base1.py turing <NAME>      # on Turing: results/<NAME>/river_base1.json (reads $LF_WORK run folders and channels30)
    python proto/river_base1.py selftest
"""
import gzip, json, os, sys
import numpy as np

ARMS = dict(with_water='run_ev20150531_proto_start_pool1_arm1', without='run_ev20150531_proto_start_pool1_arm1b')


def read_asc(p):
    if not os.path.exists(p) and os.path.exists(p + '.gz'): p = p + '.gz'
    op = gzip.open if p.endswith('.gz') else open
    with op(p, 'rt') as f: lines = f.read().splitlines()
    hdr = {}; i = 0
    while i < len(lines) and lines[i].split() and lines[i].split()[0].lower() in ('ncols', 'nrows', 'xllcorner', 'yllcorner', 'cellsize', 'nodata_value'):
        k, v = lines[i].split()[:2]; hdr[k.lower()] = float(v); i += 1
    a = np.array([[float(x) for x in l.split()] for l in lines[i:] if l.strip()], np.float32)
    if 'nodata_value' in hdr: a[a == hdr['nodata_value']] = np.nan
    return a, hdr


def split(st1, st0, area, width, res):
    """Cells with start water in the 'with' arm and none in the 'without' arm, by drainage area and by modelled channel width."""
    rem = (np.nan_to_num(st1) > 0) & (np.nan_to_num(st0) <= 0)
    big = rem & (area > 50); small = rem & ~(area > 50)
    return dict(removed=int(rem.sum()), area_over_50km2=int(big.sum()), area_50km2_or_less=int(small.sum()),
                of_which_wider_than_cell=int((small & (width > res)).sum()), channel_cells_with_water=int((np.nan_to_num(st1) > 0).sum()),
                removed_volume_m3=round(float(np.nan_to_num(st1)[rem].sum() * res * res), 0),
                removed_volume_over_50km2_m3=round(float(np.nan_to_num(st1)[big].sum() * res * res), 0))


def turing(name):
    from huggingface_hub import hf_hub_download
    W = os.environ['LF_WORK']; REPO = 'mohabeldokla/mass-flood-watch-tiles'; TOK = os.environ.get('HF_TOKEN')
    st1, h = read_asc(os.path.join(W, ARMS['with_water'], 'start.wd')); st0, _ = read_asc(os.path.join(W, ARMS['without'], 'start.wd'))
    D = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=TOK))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=TOK)))
    res = h['cellsize']; ny, nx = st1.shape; x0, y0 = h['xllcorner'], h['yllcorner']; y1 = y0 + ny * res
    sx0, sy0, sx1, sy1 = M['box']; sres = M['res_m']
    rr = np.clip(((sy1 - (y1 - (np.arange(ny) + 0.5) * res)) / sres).astype(int), 0, M['shape'][0] - 1)
    cc = np.clip(((x0 + (np.arange(nx) + 0.5) * res - sx0) / sres).astype(int), 0, M['shape'][1] - 1)
    area = D['area'][rr][:, cc].astype(np.float32); width = D['width'][rr][:, cc].astype(np.float32)
    out = dict(rule='RIVER_BASE1 step 0 (proto/river_base1.py)', box=[x0, y0, x0 + nx * res, y1], res_m=res, arms=ARMS,
               lake_polygons='not used: no NHDPlus HR waterbody layer on this path; cells 50 km2 or less are lakes, ponds or wide-water buffers',
               **split(st1, st0, area, width, res))
    R = os.path.join('results', name); os.makedirs(R, exist_ok=True); json.dump(out, open(os.path.join(R, 'river_base1.json'), 'w'), indent=1)
    print(json.dumps(out))


def selftest():
    st1 = np.array([[0.3, 0.3, 0], [0.2, 0.1, 0]], np.float32); st0 = np.array([[0, 0.3, 0], [0, 0.1, 0]], np.float32)
    area = np.array([[60, 60, 0], [10, 10, 0]], np.float32); width = np.array([[30, 30, 0], [25, 5, 0]], np.float32)
    s = split(st1, st0, area, width, 20.0)
    assert s['removed'] == 2 and s['area_over_50km2'] == 1 and s['area_50km2_or_less'] == 1 and s['of_which_wider_than_cell'] == 1, s
    assert s['channel_cells_with_water'] == 4 and s['removed_volume_m3'] == round(0.5 * 400, 0), s
    print('selftest ok')


if __name__ == '__main__':
    turing(sys.argv[2]) if sys.argv[1] == 'turing' else selftest()
