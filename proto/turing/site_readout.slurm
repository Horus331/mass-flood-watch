#!/bin/bash
# Read the reported-site values out of finished runs (no model run): proto/marlborough_sites.py turing, then publish small JSON.
#   queue: {"id": "marl_readout_1", "kind": "site_readout", "env": {"NAMES": "dm_aug2023_ref,dm_aug2023b_ref"}}
#SBATCH -J site_readout
#SBATCH -p short
#SBATCH -c 1
#SBATCH --mem=24G
#SBATCH -t 01:00:00
#SBATCH -o site_readout_%j.out
set -eo pipefail
source proto/turing/env.sh
[[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES must be a comma list of result folder names"; exit 2; }
python proto/marlborough_sites.py turing ${NAMES//,/ }
PUBLISH_SLIM=1 bash proto/turing/publish.sh ${NAMES//,/ }
