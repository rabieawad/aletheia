#!/bin/bash
# Is a file or folder still needed? Hide it (rename to <path>.__hidden__), run the smoke test, and ALWAYS put it back,
# also if the test fails or you press Ctrl-C. Nothing is deleted.
#
#   tests/smoke/without.sh detection-methods/aletheia/indexes/top-50/pseudobundles
#   tests/smoke/without.sh path/a path/b -- --only jsnorm-eval,debun-eval     (several paths; options for smoke.py after --)
#
# Verdict: "not needed by any smoke step" (exit 0) or the steps that failed without it (exit 1).
set -u
cd "$(dirname "$0")/../.." || exit 2
paths=() args=()
while [[ $# -gt 0 ]]; do
  if [[ $1 == -- ]]; then shift; args=("$@"); break; fi
  paths+=("$1"); shift
done
[[ ${#paths[@]} -gt 0 ]] || { echo "usage: $0 <path> [<path> ...] [-- smoke.py options]"; exit 2; }
for p in "${paths[@]}"; do
  [[ -e $p || -L $p ]] || { echo "not found: $p"; exit 2; }
  [[ -e $p.__hidden__ || -L $p.__hidden__ ]] && { echo "already exists: $p.__hidden__ (restore it first)"; exit 2; }
done

hidden=()
restore() {
  for p in "${hidden[@]}"; do
    mv -- "$p.__hidden__" "$p" && echo "restored: $p"
  done
  hidden=()
}
trap restore EXIT
trap 'echo; echo "interrupted"; exit 130' INT TERM

for p in "${paths[@]}"; do
  mv -- "$p" "$p.__hidden__" && hidden+=("$p") && echo "hidden:   $p"
done
echo
.venv/bin/python tests/smoke/smoke.py "${args[@]}"
rc=$?
echo
if [[ $rc -eq 0 ]]; then
  echo "VERDICT: not needed by any smoke step: ${paths[*]}"
else
  echo "VERDICT: needed: the steps marked FAIL above broke without: ${paths[*]}"
fi
exit $rc
