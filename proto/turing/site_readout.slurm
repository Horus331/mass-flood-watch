#!/bin/bash
# Read the reported-site values out of finished runs (no model run): proto/marlborough_sites.py turing, then publish small JSON.
#   queue: {"id": "marl_readout_1", "kind": "site_readout", "env": {"NAMES": "dm_aug2023_ref,dm_aug2023b_ref"}}
#   SCRIPT=site_diag: per-site miss diagnosis (proto/site_diag.py)
#   SCRIPT=noonset_check: forecast members whose rain never reaches the onset, old vs new onset rule (NAMES=noonset_<cycle>; CHANGE_2026-12-13.md)
#   SCRIPT=top3pct_dec2026: Dec 14-15 test check 6, top 3 % ranking of the frozen District run (NAMES=top3pct_<cycle>; PREREG.md item 6)
#   SCRIPT=kofn_dump: full k-of-n of a whole-District shadow run (NAMES=kofn_<cycle>; 24 Dec PREREG Op note 34)
#   SCRIPT=dry_cycle: the same run re-read with the DRY_CYCLE1 rule (NAMES=dry_<cycle>; SWITCH_D3_PREREG.md Amendment 3)
#   SCRIPT=rank_dump: ranking score of every road in a whole-District run, D10 or a forecast_d3 cycle (NAMES=rankdump_d10,rankdump_<cycle>; D10_RANK1)
#   SCRIPT=culvert_d1: overtopping layer with v1 and D1 culvert sizes (docs/proto/culvert_sizes/PREREG_D1.md)
#SBATCH -J site_readout
#SBATCH -p short
#SBATCH -c 1
#SBATCH --mem=24G
#SBATCH -t 01:00:00
#SBATCH -o site_readout_%j.out
set -eo pipefail
source proto/turing/env.sh
[[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES must be a comma list of result folder names"; exit 2; }
case "${MODE:-turing}" in turing|crossings) ;; *) echo "MODE must be turing or crossings"; exit 2;; esac      # MODE goes into the command line: known words only
case "${SCRIPT:-marlborough_sites}" in marlborough_sites|site_diag|site_diag_raw|site_diag_cells|culvert_d1|noonset_check|top3pct_dec2026|kofn_dump|dry_cycle|rank_dump|small_rain1|open_spin1|river_base1|bridge_start1|aqueduct1_near) ;; *) echo "SCRIPT must be marlborough_sites, site_diag, site_diag_raw, site_diag_cells, culvert_d1, noonset_check, top3pct_dec2026 or kofn_dump"; exit 2;; esac
if [ "${SCRIPT}" = site_diag_raw ]; then python proto/site_diag.py rawrain ${NAMES//,/ }      # radar rain at the sites (MRMS, network)
elif [ "${SCRIPT}" = site_diag_cells ]; then python proto/site_diag.py cells                   # inputs at the site cells (NAMES=miss_cells)
elif [ "${SCRIPT}" = culvert_d1 ]; then python proto/culvert_sizes_d1.py turing ${NAMES//,/ }        # D1 overtopping layer, v1 and d1 sizes (PREREG_D1.md)
else python proto/${SCRIPT:-marlborough_sites}.py ${MODE:-turing} ${NAMES//,/ }; fi     # MODE (opt-in): another subcommand of the same script, e.g. aqueduct1_near crossings
PUBLISH_SLIM=1 bash proto/turing/publish.sh ${NAMES//,/ }
