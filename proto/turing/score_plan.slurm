#!/bin/bash
#SBATCH -J mfw_scoreplan
#SBATCH -p short
#SBATCH -c 8
#SBATCH --mem=96G
#SBATCH -t 12:00:00
#SBATCH -o scoreplan_%j.out
# CPU scoring of plan runs made by run_plan_display (STAGE=solve on the GPU, STAGE=post on CPU), so a scored test never holds a GPU idle
# (run_plan_gpu was retired 8 Nov 2026 for that reason). For every plan task whose display run finished ($LF_WORK/run_<STORM>_proto_<NAME>/out/
# meta.json), runs the same scoring chain run_plan_gpu ran (prototype.py -> score.py -> validate_points.py -> closure_ml.extract -> score_v2.py)
# into $LF_WORK/<results_root>/<NAME>/ (score_v2.json, score.json, points.json, flood_meta.json), the files collect_scores.slurm brings to main.
# A task already scored (score_v2.json present) is skipped; a scoring error writes SCORE_FAILED (DONE from the display run is left as is).
# First used by the recalibration H2 tier (docs/proto/recal/PREREG_RECAL1.md amendment 1, execution note).
#   queue: {"id": "recal1_h2_score", "kind": "score_plan", "env": {"PLAN": "proto/turing/plans/recal1_h2.json", "PIN": "<sha>", "IDXS": "0-45"},
#           "after": ["recal1_h2_post"], "sbatch": {"partition": "short", "time": "12:00:00"}}
set -eo pipefail
source proto/turing/env.sh
[[ "${PIN:-}" =~ ^[0-9a-f]{7,40}$ ]] || { echo "PIN must be a commit sha"; exit 2; }
[[ "${PLAN:-}" =~ ^proto/turing/plans/[A-Za-z0-9_]+\.json$ ]] || { echo "PLAN must be proto/turing/plans/<name>.json"; exit 2; }
[[ "${IDXS:-}" =~ ^[0-9]{1,3}(-[0-9]{1,3})?(,[0-9]{1,3}(-[0-9]{1,3})?)*$ ]] || { echo "IDXS must look like 0-9 or 0,3,5-7"; exit 2; }
BASEWORK=$LF_WORK; REPO=$PWD; CODE=$BASEWORK/code_$PIN
( flock 9
  if [ ! -e $CODE/.git ]; then git -C $REPO worktree add --detach -f $CODE $PIN || git -C $REPO worktree add --detach -f $CODE $(git -C $REPO rev-parse $PIN); fi
) 9>$BASEWORK/code_$PIN.lock
cd $CODE; echo "code $(git rev-parse HEAD) in $CODE"
LIST=$(python -c "
import sys
out = []
for part in sys.argv[1].split(','):
    a, _, b = part.partition('-'); out += range(int(a), int(b or a) + 1)
print(' '.join(map(str, out)))" "$IDXS")
flagged() {   # flagged.json: segment ids flagged by the published rule (p_close >= 0.5) from full/features_<storm>.csv (band coverage test, 3 Dec 2026)
  [ -f $1/flagged.json ] && return 0
  python - $1 $2 <<'PY' || true
import csv, json, os, sys
r, storm = sys.argv[1:]; f = os.path.join(r, 'full', f'features_{storm}.csv')
if os.path.exists(f):
    seg = sorted({int(x['segment']) for x in csv.DictReader(open(f)) if float(x.get('p_close') or 0) >= 0.5})
    json.dump(dict(rule='p_close >= 0.5', storm=storm, n=len(seg), segments=seg), open(os.path.join(r, 'flagged.json'), 'w'))
PY
}
score_task() {
  IDX=$1
  unset $(env | grep -oE '^(LF_[A-Z0-9_]+|PROTO_RES_CONSISTENT|PROTO_RC_START_H)' | grep -vE '^LF_WORK$') 2>/dev/null || true
  E_=$(python proto/turing/inlets_plan.py env $PLAN $IDX) || { echo "plan env failed for task $IDX"; return 2; }; eval "$E_"     # PLAN_ENV1 (2 Jan 2027): a plan error stops this task instead of passing silently
  [[ "${NAME:-}" =~ ^[a-z0-9_]{3,80}$ && "${RESULTS_ROOT:-}" =~ ^[A-Za-z0-9_]+$ && "${STORM:-}" =~ ^[a-z0-9_]+$ ]] || { echo "plan task $IDX not readable"; return 2; }
  R=$BASEWORK/$RESULTS_ROOT/$NAME; OUT=$BASEWORK/run_${STORM}_proto_${NAME}/out; mkdir -p $R
  if [ -f $R/score_v2.json ]; then flagged $R $STORM; echo "== $NAME already scored"; return 0; fi
  [ -f $OUT/meta.json ] || { echo "no_run" > $R/SCORE_FAILED; echo "== $NAME: no finished run"; return 1; }
  fail() { echo "$1" > $R/SCORE_FAILED; echo "SCORE_FAILED $NAME: $1"; exit 1; }
  echo "== task $IDX: $NAME ($STORM)  $(date -u +%FT%TZ)"
  F=$R/full; rm -rf $F; mkdir -p $F
  python proto/prototype.py --run-dir "$OUT" --storm $STORM --out $F | tail -3 || fail prototype
  cp $OUT/meta.json $F/flood_meta.json
  SCORE_WINDOWS=$R/gauge_windows.npz python proto/score.py --run-dir "$OUT" --storm $STORM --out $R/score.json | tail -8 || true
  python proto/validate_points.py --run-dir "$OUT" --storm $STORM --out $R/points.json | tail -4 || true
  LBL=$( (ls proto/data/labels_${STORM}_*.csv proto/data/labels_${STORM}_*.geojson 2>/dev/null || true) | paste -sd, -)
  [ -n "$LBL" ] && python -c "import sys; sys.path.insert(0, 'proto'); import closure_ml as C; C.extract('$OUT', '$STORM', '$LBL'.split(','), out_dir='$F')" | tail -2 || fail closure_ml
  python proto/score_v2.py --run $F --storm $STORM --out $R/score_v2.json | tail -30 || fail score_v2
  python - $OUT $R <<'PY'
import json, sys
out, r = sys.argv[1:]; m = json.load(open(f'{out}/meta.json')); m.pop('frames', None)
json.dump(m, open(f'{r}/flood_meta.json', 'w'), indent=0)
PY
  flagged $R $STORM
  rm -f $R/SCORE_FAILED; echo "scored $NAME $(date -u +%FT%TZ)"
}
NFAIL=0
for IDX in $LIST; do ( score_task $IDX ) || NFAIL=$((NFAIL + 1)); done
echo "tasks: $(echo $LIST | wc -w), score failures: $NFAIL"
