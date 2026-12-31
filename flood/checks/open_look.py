"""The open storms on the old key and on the key read again (truth/RULE_OPEN.md), same tables as the sealed look. python -m flood.checks.open_look"""
import json
from flood import core, score as F
from flood.checks.second_look import water
from flood.checks.sealed_look import PATHS, answers, diff, table, without


def main():
    W, D = water(['flood/results/open_stored']), water(['flood/results/design_stored'])['design10']; out = {}
    for n, k in (('old key', 'open'), ('key read again', 'open_clean')):
        t = F.truth(k); print('look', F.look('OPEN_LOOK: all lists, ' + n, dict(t, name='open'))); q = without(t, PATHS); A, H, out[n] = table(q, W, D, n); out[n].update(answers(q, A, H)); G = 'G length x cars'; out[n]['D minus length x cars'] = {c: diff(H['D ranking, fixed 10-year water'][c], H[G][c]) for c in H[G]}; print('D minus length x cars', out[n]['D minus length x cars'])
    (core.HERE / 'results/open_look.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
