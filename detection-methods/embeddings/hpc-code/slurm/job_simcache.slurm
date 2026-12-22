#!/bin/bash
# ============================================================================
# SLURM job: the similarity cache (simcache.py) of a finished embedding run, then the scores (eval_aletheia.py).
#   array task I of N:  simcache.py build --shard I/N   (every N-th bundle; CPU, numpy)
#   STEP=all:           index + every bundling of $BUNDLE_PREFIXES in this one job (build, check, timing)
#   STEP=index:         simcache.py index (the package index, once, before the shards)
#   STEP=grid:          simcache.py build (writes cache.json, computes any bundle still missing), check,
#                       eval_aletheia.py (scored with Aletheia's evaluation, $ALETHEIA = Aletheia's detections folder)
# Started by slurm/run_simcache.sh. Arguments after the script name go to simcache.py build.
# ============================================================================
#SBATCH --job-name=simcache
#SBATCH --partition=sgpu_long
#SBATCH --account=ag_ifi_martini
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --signal=B:USR1@300
#SBATCH --output=simcache_%A_%a.log
#SBATCH --error=simcache_%A_%a.log

set -euo pipefail
CODE_DIR="${CODE_DIR:-$SLURM_SUBMIT_DIR}"
[[ -f "$CODE_DIR/match-and-score/simcache.py" ]] || CODE_DIR="$(dirname "$CODE_DIR")"
export EMBED_ROOT="${EMBED_ROOT:-$HOME/embed_runs}"
ENV_DIR="${ENV_DIR:-$HOME/envs/embed}"
PY="$ENV_DIR/bin/python"   # the environment's python by path ("source activate" may leave the system python first)
module load Miniforge3
source activate "$ENV_DIR"
export TMPDIR="${TMPDIR:-/tmp}"
echo "Job ${SLURM_JOB_ID} task ${SLURM_ARRAY_TASK_ID:-} on $(hostname) at $(date); root=$EMBED_ROOT args: $*"
if [[ "${STEP:-shard}" == all ]]; then
    # one job for everything: the package index (skipped if built), then every bundling in $BUNDLE_PREFIXES:
    # similarities, check, timing (no shards). 5 min before the time limit it stops and resubmits itself; the new
    # job skips the index and every finished bundle (each bundle's file is written atomically).
    ( "$PY" "$CODE_DIR/match-and-score/simcache.py" index --root "$EMBED_ROOT" "$@"
      for BP in ${BUNDLE_PREFIXES:-bundle-units}; do
          echo ">>> $BP"
          "$PY" "$CODE_DIR/match-and-score/simcache.py" build --root "$EMBED_ROOT" "$@" --bundle-prefix "$BP"
          "$PY" "$CODE_DIR/match-and-score/simcache.py" check --root "$EMBED_ROOT" "$@" --bundle-prefix "$BP"
          "$PY" "$CODE_DIR/match-and-score/simcache.py" timing --root "$EMBED_ROOT" "$@" --bundle-prefix "$BP"
      done ) &
    PID=$!
    STOP=0
    trap 'echo ">>> time limit near: stopping and resubmitting"; STOP=1; pkill -TERM -P $PID 2>/dev/null; kill -TERM $PID 2>/dev/null || true' USR1
    set +e
    wait $PID; STATUS=$?
    while kill -0 $PID 2>/dev/null; do wait $PID; STATUS=$?; done
    set -e
    if [[ $STOP -eq 1 ]]; then
        (cd "$CODE_DIR" && sbatch slurm/job_simcache.slurm "$@")
        echo ">>> resubmitted; this job stops here"
        exit 0
    fi
    [[ $STATUS -eq 0 ]] || { echo ">>> failed with exit code $STATUS"; exit $STATUS; }
elif [[ "${STEP:-shard}" == index ]]; then
    "$PY" "$CODE_DIR/match-and-score/simcache.py" index --root "$EMBED_ROOT" "$@"
elif [[ "${STEP:-shard}" == grid ]]; then
    "$PY" "$CODE_DIR/match-and-score/simcache.py" build --root "$EMBED_ROOT" "$@"
    "$PY" "$CODE_DIR/match-and-score/simcache.py" check --root "$EMBED_ROOT" "$@"
    "$PY" "$CODE_DIR/match-and-score/simcache.py" timing --root "$EMBED_ROOT" "$@"
    if [[ -n "${ALETHEIA:-}" ]]; then
        "$PY" "$CODE_DIR/match-and-score/eval_aletheia.py" --root "$EMBED_ROOT" ${PKG_PREFIX:+--pkg-prefix "$PKG_PREFIX"} \
            --aletheia "$ALETHEIA" --matched ${GRID_ARGS:-}
    fi
else
    : "${NSHARDS:?set NSHARDS}"
    "$PY" "$CODE_DIR/match-and-score/simcache.py" build --root "$EMBED_ROOT" --shard "$SLURM_ARRAY_TASK_ID/$NSHARDS" "$@"
fi
echo "finished at $(date)"
