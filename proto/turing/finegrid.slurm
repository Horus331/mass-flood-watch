#!/bin/bash
# P1 fine-grid benchmark helpers (docs/proto/finegrid/PREREG.md Amendment 1); no model run here.
#   STEP=inflows BOXES=L1,L2 COARSE=fg_sep2023_20m STORM=sep2023 : entry flows from the 20 m District run -> ~/scratch/finegrid/<box>_inflows.json
#   queue: {"id": "fg_inflows_sep2023", "kind": "finegrid", "env": {"STEP": "inflows", "BOXES": "L1,L2", "COARSE": "fg_sep2023_20m", "STORM": "sep2023"}}
#SBATCH -J finegrid
#SBATCH -p short
#SBATCH -c 1
#SBATCH --mem=16G
#SBATCH -t 00:30:00
#SBATCH -o finegrid_%j.out
set -eo pipefail
source proto/turing/env.sh
[[ "${BOXES:-}" =~ ^(L1|L2|W1|M1)(,(L1|L2|W1|M1))*$ ]] || { echo "BOXES must be a comma list of L1, L2, W1, M1"; exit 2; }
[[ "${COARSE:-}" =~ ^[A-Za-z0-9_]+$ && "${STORM:-}" =~ ^[a-z0-9]+$ ]] || { echo "COARSE and STORM required"; exit 2; }
FG=$HOME/scratch/finegrid; mkdir -p $FG results/finegrid
case "${STEP:-}" in
  inflows)
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py inflows --box $B --coarse $LF_WORK/run_${STORM}_proto_${COARSE}/out --out $FG/${B}_inflows.json
      python -c "import json,sys;J=json.load(open(sys.argv[1]));json.dump(dict(source=J['source'],points=[{k:p[k] for k in ('name','x','y','edge','area_km2','peak_m3s')} for p in J['points']]),open(sys.argv[2],'w'),indent=1)" $FG/${B}_inflows.json results/finegrid/${B}_inflows_summary.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  *) echo "STEP must be inflows"; exit 2 ;;
esac
