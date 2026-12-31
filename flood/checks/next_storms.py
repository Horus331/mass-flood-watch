"""rules/when.md, marks 4a and 4b: the two building storms, a new version against the one on the page. python -m flood.checks.next_storms tuning_next dec28_next (4c: checks/two_storms.py)"""
import json, sys
import numpy as np
from flood import core, score as F
from flood.checks.closed_check import closures
from flood.site import base


def ordinary(name): q = np.load(core.HERE / f'results/trial/{name}_usual.npz'); return {b: q[b] for b in q.files}


def main(new, usual, old='tuning_stored', old_usual='dec28_stored'):
    t = F.truth('tuning'); R = core.HERE / 'results'; foot = base.paths(); out = {}; C = {v: closures(R / f, ordinary(u)) for v, f, u in (('page', old, old_usual), ('new', new, usual))}
    for s, X in t['storms'].items():
        told = {r for x in X['sites'] for r in x['roads']}; hit = {v: [any(r in C[v][s][1] - foot for r in x['roads']) for x in X['sites']] for v in C}
        out[s] = dict(reported=len(X['sites']), page=sum(hit['page']), new=sum(hit['new']), kept=sum(a and b for a, b in zip(hit['page'], hit['new'])), others_page=len(C['page'][s][1] - told - foot), others_new=len(C['new'][s][1] - told - foot)); print(s, out[s])
    a = {k: sum(o[k] for o in out.values()) for k in next(iter(out.values()))}; keep, less = a['kept'] / max(a['page'], 1), 1 - a['others_new'] / max(a['others_page'], 1); out['marks'] = {'4a': keep >= .9, '4b': less >= .2}
    print(f'4a. {a["kept"]} of {a["page"]} reported places still close ({keep:.0%}, mark 90 %); in all {a["new"]}\n4b. closed roads without a report {a["others_page"]} -> {a["others_new"]} ({less:.0%} fewer, mark 20 %)', out['marks']); (R / 'next_storms.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
