"""One score for every model: of the places where water was reported on a road, how many are inside the top 3 % of roads?

A model is a dict: storm -> {road id: number}. Higher = more likely to flood. Nothing else is needed.

Three scores are always shown. The headline takes the top 3 % of all roads. The traffic-fair score splits roads into ten groups by cars a day and
takes the top 3 % of each group. Busy roads get reported more, so a list of busy roads does well on the headline without knowing anything
about water; on the traffic-fair score it does no better than chance. A long road also gets more reports than a short one, so the third score takes
roads from the top of the list until they add up to 3 % of all road length: picking long roads then costs what it should.

    python -m flood.score old_model open            score one model on one test set
    python -m flood.score old_model open other      compare two models on the same storms
"""
import json, sys, datetime as dt
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
SHARE, SEEDS, DRAWS = 0.03, 5, 4000


def truth(name, why=None):
    """Load a test set. A sealed set opens only with a written reason, and every opening is logged."""
    t = json.loads((HERE / 'truth' / f'{name}.json').read_text())
    if t['sealed']:
        if not why: raise PermissionError(f'{name} is sealed. Give a reason; the opening is logged in truth/openings.csv')
        with open(HERE / 'truth' / 'openings.csv', 'a') as f: f.write(f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ},{name},"{why}"\n')
    return t


def traffic_groups():
    g = json.loads((HERE / 'truth' / 'traffic_groups.json').read_text())['groups']; return {r: i for i, x in enumerate(g) for r in x}


def lengths(): return load_model('length', {'storms': {}}, whole=True)


def hits(values, storm, share=SHARE, groups=None, length=None):
    """One number per site: 1 = inside the top share of roads, 0 = missed. Ties are broken at random, five times, and averaged.
    groups: {road: group}; the top share is then taken inside each group.
    length: {road: metres}; the top share is then of road length, not of the number of roads."""
    roads = storm['roads']; n = len(roads); at = {r: i for i, r in enumerate(roads)}
    missing = [r for r in roads if r not in values]
    if missing: raise ValueError(f'{len(missing)} of {n} roads have no value')
    v = np.array([values[r] for r in roads], float)
    if not np.isfinite(v).all(): raise ValueError('a road value is not a number')
    G = np.array([groups.get(r, 0) for r in roads]) if groups else np.zeros(n, int); out = np.zeros(len(storm['sites']))
    for s in range(SEEDS):
        top = np.zeros(n, bool); order = np.lexsort((np.random.default_rng(s).random(n), -v))
        for g in np.unique(G):
            q = order[G[order] == g]; far = np.cumsum([length[roads[i]] for i in q]) if length else None
            top[q[:max(1, int((far <= share * far[-1]).sum()) if length else round(share * len(q)))]] = True
        out += [top[[at[r] for r in x['roads']]].any() for x in storm['sites']]
    return out / SEEDS


def score(model, t, share=SHARE, who=None, groups=None, length=None):
    """{storm: hits per site}, only sites of one kind of reporter when `who` is given."""
    out = {}
    for s, storm in t['storms'].items():
        h = hits(model[s], storm, share, groups, length); keep = [who is None or x['who'] == who for x in storm['sites']]
        if any(keep): out[s] = h[np.array(keep)]
    return out


def total(h): return float(sum(x.sum() for x in h.values())), int(sum(len(x) for x in h.values()))


def interval(h, base=None):
    """95 % range from redrawing whole storms (roads in one storm are not independent)."""
    S = list(h); a = np.array([h[s].sum() - (base[s].sum() if base else 0) for s in S]); n = np.array([len(h[s]) for s in S])
    i = np.random.default_rng(0).integers(0, len(S), (DRAWS, len(S)))
    return tuple(np.percentile(100 * a[i].sum(1) / np.maximum(n[i].sum(1), 1), [2.5, 97.5]))


def verdict(new, base):
    lo, hi = interval(new, base); d = 100 * (total(new)[0] - total(base)[0]) / total(new)[1]
    return ('HELPED' if lo > 0 else 'HURT' if hi < 0 else "CAN'T TELL"), d, lo, hi


def load_model(name, t, whole=False):
    """A saved model. One stored under 'all' has the same value in every storm (a map); a road it does not know gets 0."""
    z = np.load(HERE / 'baselines' / f'{name}.npz'); get = lambda s: dict(zip(z[f'{s}/road'].tolist(), z[f'{s}/value'].tolist()))
    if 'all/road' not in z.files: return {s: get(s) for s in t['storms']}
    m = get('all')
    return m if whole else {s: {r: m.get(r, 0.0) for r in x['roads']} for s, x in t['storms'].items()}


def look(name, t):
    """Every scoring of an unsealed set is one more look at the same few sites. The count is written down and shown: with many looks, the best one is partly luck."""
    f = HERE / 'truth' / 'looks.csv'; L = f.read_text().splitlines() if f.exists() else ['set,model,when']
    if not any(x.startswith(f'{t["name"]},{name},') for x in L[1:]): L.append(f'{t["name"]},{name},{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ}'); f.write_text('\n'.join(L) + '\n')
    return sum(x.startswith(t['name'] + ',') for x in L[1:])


def report(name, t, model, base=None):
    L = [f'{name} on {t["name"]}: {len(t["storms"])} storms. Look number {look(name, t)} at this set']
    for title, groups, length in (('Headline: top 3 % of all roads', None, None), ('Traffic-fair: top 3 % among roads with similar traffic', traffic_groups(), None),
                                  ('Length-fair: top roads up to 3 % of all road length', None, lengths())):
        L.append(title)
        for who in (None, 'official', 'crowd'):
            h = score(model, t, who=who, groups=groups, length=length)
            if not h: continue
            g, n = total(h); lo, hi = interval(h); line = f'  {who or "all":9s}{g:6.1f} of {n:4d} = {100 * g / n:5.1f} %  ({lo:.0f} to {hi:.0f})'
            if base: v, d, a, b = verdict(h, score(base, t, who=who, groups=groups, length=length)); line += f'   against base {d:+.1f} points ({a:+.1f} to {b:+.1f})  {v}'
            L.append(line)
    return '\n'.join(L)


if __name__ == '__main__':
    a = sys.argv[1:]; t = truth(a[1]); print(report(a[0], t, load_model(a[0], t), load_model(a[2], t) if len(a) > 2 else None))
