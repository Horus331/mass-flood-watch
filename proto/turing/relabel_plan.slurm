#!/bin/bash
#SBATCH -J mfw_relabel
#SBATCH -p short
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 04:00:00
#SBATCH -o relabel_%j.out
# Data reassessment (14 Dec 2026, docs/proto/audit/DATA_REASSESS.md): score finished plan runs again with the extra label rows from
# proto/labels_audit.py, without touching the published score_v2.json. CPU only, no solver.
# For each plan task (optionally only arm $ARM) whose scored folder <results_root>/<name>/full has the run's features, writes
#   score_v2_audit0.json (labels as published: must equal score_v2.json), score_v2_audit1.json (+ audit_), score_v2_audit2.json (+ audit311_)
#   queue: {"id": "audit1_relabel", "kind": "relabel_plan", "env": {"PLAN": "proto/turing/plans/inflow_v1.json", "ARM": "base"}}
# Then collect_scores (WAIT_H=0) brings the files to main.
set -eo pipefail
source proto/turing/env.sh >/dev/null 2>&1 || true
[[ "${PLAN:-}" =~ ^proto/turing/plans/[A-Za-z0-9_]+\.json$ ]] || { echo "PLAN must be proto/turing/plans/<name>.json"; exit 2; }
[[ "${ARM:-}" =~ ^[a-z0-9_]*$ ]] || { echo "ARM must be a plain arm name"; exit 2; }
echo "code $(git rev-parse --short HEAD)"
python - $PLAN "${ARM:-}" <<'PY'
import json, os, subprocess, sys
P = json.load(open(sys.argv[1])); arm = sys.argv[2]; root = os.path.join(os.environ['LF_WORK'], P['results_root']); n = ok = 0
for t in P['tasks']:
    if arm and t.get('arm') != arm: continue
    R = os.path.join(root, t['name']); F = os.path.join(R, 'full')
    if not (os.path.exists(os.path.join(F, f"features_{t['storm']}.csv")) or os.path.exists(os.path.join(F, 'segments.geojson'))):
        print('no scored run folder:', t['name']); continue
    n += 1
    for a in ('0', '1', '2'):
        env = dict(os.environ, SCORE_AUDIT=a); out = os.path.join(R, f'score_v2_audit{a}.json')
        p = subprocess.run([sys.executable, 'proto/score_v2.py', '--run', F, '--storm', t['storm'], '--out', out], capture_output=True, text=True, env=env)
        print(t['name'], 'audit', a, 'ok' if p.returncode == 0 and os.path.exists(out) else 'FAILED ' + p.stderr[-300:])
        ok += p.returncode == 0
print(f'{n} runs, {ok} of {3 * n} scorings ok')
PY
