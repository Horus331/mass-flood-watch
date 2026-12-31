#!/bin/bash
#SBATCH -J mfw_repost
#SBATCH -p short
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 12:00:00
#SBATCH -o repost_%j.out
# Re-post the KEPT runs of a plan with other post-processing settings: CPU, no solver, no new run (PRERAIN_PEAK1, 30 Dec 2026).
# PLAN names a plan whose 'source_root' holds the kept runs ($LF_WORK/<source_root>/work_<name>/run_<storm>_proto_<name>/out) and whose
# 'results_root' / 'dest' / 'common' are the new ones. Per task: prototype.py -> <results_root>/<name>/full, closure_ml extract,
# score_v2.json, segpd.json (proto/lit/segpd_dump.py sparse format), DONE or FAILED. The kept runs are only read.
#   queue: {"id": "prerain_peak1_repost", "kind": "repost_plan", "env": {"PLAN": "proto/turing/plans/open_base_v1_rcpeak.json"},
#           "sbatch": {"partition": "short", "time": "12:00:00"}}
# Then collect_scores with the same PLAN (WAIT_H=0, after this job) brings score_v2.json and segpd.json to <dest>/<name>/ on main.
set -eo pipefail
source proto/turing/env.sh >/dev/null 2>&1 || true
[[ "${PLAN:-}" =~ ^proto/turing/plans/[A-Za-z0-9_]+\.json$ ]] || { echo "PLAN must be proto/turing/plans/<name>.json"; exit 2; }
N=$(python -c "import json,sys; print(len(json.load(open(sys.argv[1]))['tasks']))" $PLAN)
SRC=$(python -c "import json,sys,re; s=json.load(open(sys.argv[1]))['source_root']; assert re.fullmatch(r'[A-Za-z0-9_]+', s); print(s)" $PLAN)
NFAIL=$(mktemp); NKEPT=$(mktemp); export NFAIL NKEPT      # no_kept_run (old gap, nothing to re-post) is listed but does not fail the job
for i in $(seq 0 $((N - 1))); do
  ( E=$(python proto/turing/inlets_plan.py env $PLAN $i) || { echo "plan env failed for task $i: nothing re-posted"; exit 3; }; eval "$E"      # a plan error stops the job, non-zero (31 Dec)
    R=$LF_WORK/$RESULTS_ROOT/$NAME; OUT=$LF_WORK/$SRC/work_$NAME/run_${STORM}_proto_${NAME}/out; mkdir -p $R; rm -f $R/DONE $R/FAILED
    fail() { echo "$1" > $R/FAILED; echo "$NAME FAILED: $1"; if [ "$1" = no_kept_run ]; then echo "$NAME" >> $NKEPT; else echo "$NAME ($1)" >> $NFAIL; fi; exit 0; }
    [ -f $OUT/meta.json ] || fail no_kept_run
    F=$R/full; mkdir -p $F
    python proto/prototype.py --run-dir "$OUT" --storm $STORM --out $F > $R/prototype_log.txt 2>&1 || fail prototype
    cp $OUT/meta.json $F/flood_meta.json
    python -c "import json,sys; d=json.load(open(sys.argv[1])); 'chan_crest' in d and json.dump(d['chan_crest'], open(sys.argv[2], 'w'))" $F/summary.json $R/chan_crest.json || true   # PROTO_CHAN_CREST readout
    LBL=$( (ls proto/data/labels_${STORM}_*.csv proto/data/labels_${STORM}_*.geojson 2>/dev/null || true) | paste -sd, -)
    [ -n "$LBL" ] && { python -c "import sys; sys.path.insert(0, 'proto'); import closure_ml as C; C.extract('$OUT', '$STORM', '$LBL'.split(','), out_dir='$F')" | tail -2 || fail closure_ml; }
    python proto/score_v2.py --run $F --storm $STORM --out $R/score_v2.json | tail -3 || fail score_v2
    python - $F $STORM $NAME $R <<'PY' || fail segpd
import json, os, sys
sys.path.insert(0, 'proto'); sys.path.insert(0, 'proto/lit'); import score_v2 as S, segpd_dump as D
F, storm, name, R = sys.argv[1:]; Rn = S.load_run(F, storm); o = D.sparse(Rn['seg'], Rn['p'], Rn['depth'], len(Rn['seg']))
o.update(run=name, storm=storm, universe=Rn['universe'], made_by='proto/turing/repost_plan.slurm (segpd_dump format)', **D.geometry(Rn))
json.dump(o, open(os.path.join(R, 'segpd.json'), 'w'), separators=(',', ':'))
PY
    grep -h "rc_peak\|cells_peak_before_onset" $R/prototype_log.txt | head -2 || true
    echo ok > $R/DONE; echo "$NAME ok" )
done
echo "re-posted $N tasks of $PLAN"
[ -s $NKEPT ] && echo "$(wc -l < $NKEPT) task(s) had no kept run (not counted as failures): $(paste -sd, $NKEPT)"
[ -s $NFAIL ] && { echo "$(wc -l < $NFAIL) task(s) FAILED: $(paste -sd, $NFAIL)"; exit 1; }      # the queue then shows failed, not completed
echo "all $N tasks re-posted"
