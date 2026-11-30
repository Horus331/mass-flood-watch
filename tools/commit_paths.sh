#!/bin/bash
# Commit only the given paths (as they are in this worktree) on top of the fresh GitHub main, and push. No rebase of local history:
# a stale unpushed local commit in the shared Turing clone blocked every pull --rebase on 28 Nov 2026 (diag/diag_h30_2.md on turing-queue).
#   bash tools/commit_paths.sh "<message>" <path> [<path> ...]
set -eo pipefail
cd "$(git rev-parse --show-toplevel)"
MSG=$1; shift; [ $# -gt 0 ] || { echo "no paths"; exit 2; }
R=$(git remote get-url --push origin); IDX="$(git rev-parse --git-dir)/commit_paths.$$.index"
for i in 1 2 3 4 5; do
  git fetch -q "$R" main || { sleep 15; continue; }
  BASE=$(git rev-parse FETCH_HEAD); rm -f "$IDX"
  GIT_INDEX_FILE="$IDX" git read-tree "$BASE"
  GIT_INDEX_FILE="$IDX" git add -A -- "$@"
  TREE=$(GIT_INDEX_FILE="$IDX" git write-tree); rm -f "$IDX"
  [ "$TREE" = "$(git rev-parse "$BASE^{tree}")" ] && { echo "nothing to commit"; exit 0; }
  C=$(git -c user.name="Mohab Eldokla" -c user.email="Horus331@users.noreply.github.com" commit-tree "$TREE" -p "$BASE" -m "$MSG")
  git push -q "$R" "$C:refs/heads/main" && echo "published: $MSG" && exit 0
  sleep 15
done
echo "push failed"; exit 1
