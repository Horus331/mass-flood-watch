#!/bin/bash
# Push a Turing run's results to GitHub (docs/proto/turing/<NAME>/) through the repo deploy key (ssh host alias github-mfw).
#   cd ~/mass-flood-watch && bash proto/turing/publish.sh <NAME> [<NAME> ...]
# Copies results/<NAME>/ without files over 40 MB (GitHub limit 100 MB; keeps the repo small), commits only that folder, rebases, pushes.
set -eo pipefail
cd "$(dirname "$0")/../.."
# One publish at a time: jobs share this clone, and parallel pull --rebase runs left .git/rebase-merge behind on 28 Nov 2026
# (9 re-post jobs, all pushes lost; diag/diag_h30_1.md on turing-queue). Under the lock no other publish is mid-rebase, so stale state is cleared.
exec 9>"$(git rev-parse --git-dir)/publish.lock"; flock -w 3600 9 || { echo "publish lock timeout"; exit 1; }
if [ -d "$(git rev-parse --git-dir)/rebase-merge" ] || [ -d "$(git rev-parse --git-dir)/rebase-apply" ]; then
  echo "clearing stale rebase state"; git rebase --abort 2>/dev/null || rm -rf "$(git rev-parse --git-dir)/rebase-merge" "$(git rev-parse --git-dir)/rebase-apply"; fi
for NAME in "$@"; do
  SRC=results/$NAME; DST=docs/proto/turing/$NAME
  [ -d "$SRC" ] || { echo "no $SRC"; continue; }
  mkdir -p "$DST"
  if [ "${PUBLISH_SLIM:-0}" = 1 ]; then rsync -a --delete --max-size=10m --include='*.json' --include='*.md' --exclude='*' "$SRC"/ "$DST"/   # test runs: small JSON only
  else rsync -a --delete --max-size=40m "$SRC"/ "$DST"/; fi
  git add -A "$DST"
done
for X in ${PUBLISH_EXTRA:-}; do git add -A "$X"; done     # extra paths written in place (run_forecast.slurm: viewer pack + status)
git -c user.name="Mohab Eldokla" -c user.email="Horus331@users.noreply.github.com" commit -qm "Turing results: $*" || { echo "nothing to commit"; exit 0; }
R=$(git remote get-url --push origin)     # the deploy-key ssh URL: compute nodes cannot fetch over https (queue_runner.slurm)
for i in 1 2 3 4 5; do git pull -q --rebase --autostash "$R" main && git push -q "$R" HEAD:main && echo "published: $*" && exit 0; sleep 10; done
echo "push failed"; exit 1
