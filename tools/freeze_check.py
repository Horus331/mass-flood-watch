"""FREEZE_OLD1 (2 Jan 2027, Mo's research protocol): the old model as it runs on the public site is frozen. This lists the files that make a
forecast (solver, inputs, closure rule, publishing job, road and crossing data) with their sha256 at the frozen commit, and checks the
working tree against them. A difference is a change to the frozen model: it must be a logged mend (docs/proto/FREEZE_OLD_MODEL.md), never silent.

    python tools/freeze_check.py write <commit>   -> docs/proto/freeze_old_model.json (run once, at the freeze)
    python tools/freeze_check.py check            -> exit 1 and list files that differ
"""
import hashlib, json, os, subprocess, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'docs', 'proto', 'freeze_old_model.json')
PATTERNS = ['sim/colab/*.py', 'sim/requirements.txt', 'proto/prototype.py', 'proto/forecast.py', 'proto/forecast_ens.py', 'proto/culvert.py', 'proto/impacts.py',
            'proto/cascade.py', 'proto/damage.py', 'proto/closure_ml.py', 'proto/build_tiled.py', 'proto/build_network.py', 'proto/usgs_api.py', 'proto/sentinel.py',
            'proto/outlook.py', 'proto/turing/forecast_d3.slurm', 'docs/graph_segments.json', 'docs/network/crossings_all.json', 'docs/network/nbi_ma.json',
            'docs/site/data/forecast_d3/network.json', 'proto/data/inlets/*.gz', 'docs/proto/forecast/qmap.json']


def files():
    return sorted({os.path.relpath(p, ROOT) for pat in PATTERNS for p in glob.glob(os.path.join(ROOT, pat))})


def sha(path, commit=None):
    b = subprocess.run(['git', '-C', ROOT, 'show', f'{commit}:{path}'], capture_output=True, check=True).stdout if commit else open(os.path.join(ROOT, path), 'rb').read()
    return hashlib.sha256(b).hexdigest()


if __name__ == '__main__':
    if sys.argv[1] == 'write':
        c = sys.argv[2]; F = {f: sha(f, c) for f in files()}
        json.dump(dict(rule=__doc__.split('\n')[0], commit=c, files=F), open(OUT, 'w'), indent=1); print(len(F), 'files frozen at', c)
    else:
        D = json.load(open(OUT)); bad = [f for f, h in D['files'].items() if not os.path.exists(os.path.join(ROOT, f)) or sha(f) != h]
        new = [f for f in files() if f not in D['files']]
        print(f"frozen at {D['commit'][:12]}: {len(D['files'])} files, {len(bad)} differ, {len(new)} new"); [print(' differs:', f) for f in bad]; [print(' new:', f) for f in new]
        sys.exit(1 if bad else 0)
