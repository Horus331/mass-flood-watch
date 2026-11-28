#!/bin/bash
# Publish results/<NAME>/ folders that already exist on Turing (no model run), e.g. after a lost push.
#   queue: {"id": "pub_h30_1", "kind": "publish_results", "env": {"NAMES": "dm_sep2023_ref,dm_aug2021_ref", "SLIM": "1"}}
# NAMES: comma list of result folder names ([A-Za-z0-9_]+); SLIM=1 copies small JSON/MD only (as the SEGDUMP runs do).
#SBATCH -J publish_results
#SBATCH -p short
#SBATCH -c 1
#SBATCH --mem=2G
#SBATCH -t 01:30:00
#SBATCH -o publish_results_%j.out
set -eo pipefail
[[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES must be a comma list of folder names"; exit 2; }
[[ "${SLIM:-1}" =~ ^[01]$ ]] || exit 2
for N in ${NAMES//,/ }; do ls -la results/$N/h30.json results/$N/seg.json 2>&1 || true; done
PUBLISH_SLIM=${SLIM:-1} bash proto/turing/publish.sh ${NAMES//,/ }
