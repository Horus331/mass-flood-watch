"""The rivers below flood-control dams, by rules/second.md: highest storm flow within half to twice of the river in 70 % of the usable runs (river up 1 mm or more). python -m flood.checks.dams_read <folder> ..."""
import glob, json, sys, numpy as np


def main(folders):
    for d in folders:
        R = {(f.split('/')[-1][:8], s): v for f in sorted(glob.glob(d + '/*.json')) for s, v in json.load(open(f)).items()}; U = {k: v for k, v in R.items() if v['river_mm'] >= 1}; q = np.array([v['model'] / v['river'] for v in U.values()]); h = np.array([abs(v['model_hour'] - v['river_hour']) for v in U.values()]); m = np.array([(v['model_mm'], v['river_mm']) for v in U.values()])
        print(f"{d}: {len(R)} runs, {len(U)} usable; within half to twice {100 * ((q >= .5) & (q <= 2)).mean():.0f} % ({((q >= .5) & (q <= 2)).sum()} of {len(q)}); middle model / river {np.median(q):.2f}; middle error {np.exp(np.median(abs(np.log(np.maximum(q, 1e-3))))):.2f} times; hour within 6: {100 * (h <= 6).mean():.0f} %; water in all {m[:, 0].sum() / m[:, 1].sum():.2f}; river did not rise, model did: {sum(v['model_mm'] >= 1 for v in R.values() if v['river_mm'] < 1)} of {len(R) - len(U)}")
        for k, v in U.items(): print('  ', *k, 'model', v['model'], 'river', v['river'], 'hour', v['model_hour'], v['river_hour'], 'mm', v['model_mm'], v['river_mm'], 'elsewhere', v.get('elsewhere'))


if __name__ == '__main__': main(sys.argv[1:])
