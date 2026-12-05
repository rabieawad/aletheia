#!/bin/bash
# One command for everything on Marvin: embed every archive in $EMBED_ROOT/input/ (package units AND bundle units,
# in one run so they share the model and the vector cache), resubmitting the embedding job by itself whenever it
# stops at the time limit, then submit the matching + evaluation job when all archives are done.
#
#   cd embeddings && bash slurm/run_all.sh                       # jina-code-0.5b, run and matching "default"
#   MATCH_ARGS="--name oracle --queries originals" bash slurm/run_all.sh
#   EMBED_ARGS="--model jina-code-0.5b --run jcode" MATCH_ARGS="--name default" bash slurm/run_all.sh
#
# Follow: squeue --me ; tail -f embed_<id>.log match_<id>.log ; python embed.py status --run <run>
set -euo pipefail
cd "$(dirname "$0")/.."
EMBED_ARGS="${EMBED_ARGS:---model jina-code-0.5b}"
RUN=$(python3 - "$EMBED_ARGS" <<'PY'
import shlex, sys
a = shlex.split(sys.argv[1])
run = a[a.index("--run") + 1] if "--run" in a else a[a.index("--model") + 1]
print(run)
PY
)
export AUTO_RESUBMIT=1
export THEN_MATCH="--run $RUN ${MATCH_ARGS:-}"
# shellcheck disable=SC2086
sbatch slurm/job_embed.slurm $EMBED_ARGS
echo "Submitted: embedding run '$RUN' (resubmits itself until done), then: sbatch slurm/job_match.slurm $THEN_MATCH"
