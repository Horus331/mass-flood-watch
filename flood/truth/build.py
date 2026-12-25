"""Makes the test sets once, from the old project's label files. Run from the repository root: python -m flood.truth.build

Every site = reports within 150 m of each other, tied to roads within 30 m, exactly as the old scorer did, so old and new scores compare.
readings.csv holds the answer for each city-app report: does its text say that water was on a public street (see RULE.md)."""
import csv, json, re
from pathlib import Path
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).parent; DATA = ROOT / 'proto' / 'data'
XY = Transformer.from_crs(4326, 26986, always_xy=True).transform
TUNING = ('sep2023', 'aug2021')


def labels(names):
    return {f'{n}:{r["id"]}': r for n in names if (DATA / n).exists() for r in csv.DictReader(open(DATA / n))}


def one(run, extra=(), clean=None):
    """-> roads, value per road, sites of one old run. clean: drop city-app reports that do not say water on a street."""
    d = json.loads((run / 'segpd.json').read_text()); s = d['storm']; at = set(d['segment'])
    L = labels([p.name for p in sorted(DATA.glob(f'labels_{s}_*.csv'))] + list(extra)); keys = [k for k, v in d['matches'].items() if v and k in L]
    if clean is not None:
        keys = [k for k in keys if not (m := re.search(r'issues/(\d+)', L[k].get('source_url') or '')) or clean.get(m.group(1)) == 'yes']
    sites = []
    if keys:
        xy = np.array([XY(float(L[k]['lon']), float(L[k]['lat'])) for k in keys]); p = cKDTree(xy).query_pairs(150, output_type='ndarray').reshape(-1, 2)
        c = connected_components(coo_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), shape=(len(keys),) * 2), directed=False)[1]
        for g in np.unique(c):
            ks = [k for k, x in zip(keys, c) if x == g]
            sites.append(dict(id=ks[0].split(':')[1], roads=sorted({r for k in ks for r in d['matches'][k]} & at),
                              who='official' if any((L[k].get('src_class') or 'official') == 'official' for k in ks) else 'crowd'))
    # same order as the old scorer: closing chance to 3 decimals, then depth
    value = np.round(d['p'], 3) * 1e4 + np.clip(d['depth'], 0, 9.99) / 10
    return s, d['segment'], value, sites


def write(name, storms, sealed, about):
    J = dict(name=name, sealed=sealed, about=about, storms={s: dict(roads=r, sites=x) for s, r, _, x in storms if x})
    (HERE / f'{name}.json').write_text(json.dumps(J, separators=(',', ':')))
    print(name, len(J['storms']), 'storms', sum(len(x['sites']) for x in J['storms'].values()), 'sites')


def main():
    read = {r['id']: r['answer'] for r in csv.DictReader(open(HERE / 'readings.csv'))}
    held = [one(p, [f'audit_{p.name.split("_")[1]}.csv']) for p in sorted((ROOT / 'docs/proto/lit/segpd').iterdir()) if p.is_dir()]
    openr = [p for d in ('base_v1', 'a2_v1') for p in sorted((ROOT / 'docs/proto/events_open' / d).iterdir()) if (p / 'segpd.json').exists()]
    write('held23', [x for x in held if x[0] not in TUNING], True, '23 storms, official and written records. Opened once more, near the end.')
    if any(x[0] in TUNING for x in held): write('tuning', [x for x in held if x[0] in TUNING], False, 'September 2023 and August 2021.')
    raw = [one(p) for p in openr]; write('open_raw', raw, False, 'Open storms with every city-app report, as the old project scored them.')
    write('open', [one(p, clean=read) for p in openr], False, 'Open storms. City-app reports count only when the text says water on a street.')
    np.savez_compressed(HERE.parent / 'baselines' / 'old_model.npz', **{f'{s}/{k}': v for s, r, val, _ in held + raw for k, v in (('road', np.array(r, np.int32)), ('value', val.astype(np.float64)))})


if __name__ == '__main__': main()
