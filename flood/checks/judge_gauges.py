"""Marks for a set of gauge runs, by rules/rivers.md. python -m flood.checks.judge_gauges flood/results/gauges_judge"""
import json, sys
from pathlib import Path
import numpy as np

A = [(f.stem, s, r) for f in sorted(Path(sys.argv[1]).glob('*.json')) for s, r in json.loads(f.read_text()).items()]
use = [a for a in A if a[2]['river_mm'] >= 1]; ratio = np.array([r['model'] / r['river'] for _, _, r in use]); late = np.array([r['model_hour'] - r['river_hour'] for _, _, r in use]); near = np.array([abs(r['model_hour'] - r['river_hour']) <= max(3, r['river_hour'] / 5) for _, _, r in use])
for g, s, r in A: print(g, f'{s:11s}', 'model / river: highest', f'{r["model"]:7.1f} / {r["river"]:6.1f}', ' hour', f'{r["model_hour"]:3d} / {r["river_hour"]:3d}', ' mm', f'{r["model_mm"]:5.1f} / {r["river_mm"]:5.1f}', '' if r['river_mm'] >= 1 else ('river did not rise: ' + ('right' if r['model_mm'] <= 1 else 'model rose')))
ok = (ratio >= .5) & (ratio <= 2); mid = np.median(ratio)
print(f'usable {len(use)} of {len(A)}\n1. highest flow within half to twice: {ok.mean():.0%} (mark 70 %)\n2. hour near enough: {near.mean():.0%} (mark 70 %)\n3. middle of model / river: {mid:.2f} (mark 0.75 to 1.33); middle half {np.quantile(ratio, .25):.2f} to {np.quantile(ratio, .75):.2f}; middle hours late {np.median(late):.0f}')
flat = [r for _, _, r in A if r['river_mm'] < 1]; print(f'rivers that did not rise: {len(flat)}; the model rose by more than 1 mm in {sum(r["model_mm"] > 1 for r in flat)} of them (shown, no mark)')
cold = json.loads((Path(__file__).parents[1] / 'data/frozen.json').read_text()); f = np.array([cold.get(s, 0) > .25 for _, s, _ in use]); print(f'without the {f.sum()} runs where a quarter of the rain fell below 1.5 C (shown, no mark): height {ok[~f].mean():.0%}, hour {near[~f].mean():.0%}, middle {np.median(ratio[~f]):.2f}')
print('PASSED' if ok.mean() >= .7 and near.mean() >= .7 and .75 <= mid <= 1.33 else 'NOT PASSED')
