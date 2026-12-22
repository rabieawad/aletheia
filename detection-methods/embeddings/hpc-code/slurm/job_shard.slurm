#!/bin/bash
# ============================================================================
# SLURM job ARRAY: N GPUs embed one run in parallel. Task I embeds the texts of shard I of N (embed.py run
# --shard I/N) into <run>/_cache/shard-I-of-N/. A task that reaches the time limit saves and resubmits itself.
# The task that finds all N shards DONE submits job_embed.slurm once: it reads all shard vectors (no new
# embedding) and writes the outputs, then (THEN_MATCH) the matching job.
#
# Started by slurm/run_all.sh (SHARDS=8 by default), which sets NSHARDS, RUN_NAME, AUTO_RESUBMIT, THEN_MATCH.
# By hand:  NSHARDS=8 RUN_NAME=jina-code-0.5b sbatch --array=0-7 slurm/job_shard.slurm --model jina-code-0.5b
# MONITOR:  squeue --me    and    tail -f shard_<jobid>_<task>.log
# Later sets of shards in the same run (delta archives, slurm/run_delta.sh): SHARD_TAG=<tag> gives them their own
# folders _cache/shard-<tag>-I-of-N/ and their own "all done" check; ASSEMBLE_ARGS (if set) are the arguments of
# the job_embed.slurm job submitted at the end, instead of this job's arguments.
# ============================================================================
#SBATCH --job-name=embed-shard
#SBATCH --partition=sgpu_long
#SBATCH --account=ag_ifi_martini
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --signal=B:USR1@300
#SBATCH --output=shard_%A_%a.log
#SBATCH --error=shard_%A_%a.log

set -euo pipefail
export SLURM_EXPORT_ENV=ALL

# Where the code is: the folder you submitted from (embeddings/), or its parent if you submitted from slurm/
CODE_DIR="${CODE_DIR:-$SLURM_SUBMIT_DIR}"
[[ -f "$CODE_DIR/embed.py" ]] || CODE_DIR="$(dirname "$CODE_DIR")"
export EMBED_ROOT="${EMBED_ROOT:-$HOME/embed_runs}"
ENV_DIR="${ENV_DIR:-$HOME/envs/embed}"
ENV_PY="$ENV_DIR/bin/python"

echo "Job $SLURM_JOB_ID on $(hostname) at $(date)"
echo ">>> root=$EMBED_ROOT  args: $*"

echo ">>> Preflight checks"
test -x "$ENV_PY"            || { echo "ERROR: no environment at $ENV_DIR. Create it once with: bash slurm/setup_env.sh"; exit 1; }
test -f "$CODE_DIR/embed.py" || { echo "ERROR: embed.py not found in $CODE_DIR; submit from the embeddings/hpc-code/ folder"; exit 1; }
test -d "$EMBED_ROOT/input"  || { echo "ERROR: input folder $EMBED_ROOT/input does not exist; create it and put your .tgz files there"; exit 1; }

module load Miniforge3
source activate "$ENV_DIR"
export HF_HUB_DISABLE_XET=1
export HF_HOME="${HF_HOME_DIR:-${TMPDIR:-/tmp}/hf_cache_$SLURM_JOB_ID}"   # set HF_HOME_DIR to keep downloads
export TOKENIZERS_PARALLELISM=true
WORK_DIR="${TMPDIR:-/tmp}/embed_$SLURM_JOB_ID"   # node-local: archives are extracted here
mkdir -p "$HF_HOME" "$WORK_DIR"

"$ENV_PY" -c "import torch, transformers, numpy; assert torch.cuda.is_available(), 'no GPU visible'; print('torch', torch.__version__, 'transformers', transformers.__version__, 'gpu', torch.cuda.get_device_name(0))" \
    || { echo "ERROR: environment or GPU check failed"; exit 1; }
echo ">>> Preflight OK"
nvidia-smi
: "${NSHARDS:?set NSHARDS (number of shards)}"
: "${RUN_NAME:?set RUN_NAME (the run name)}"
TASK="${SLURM_ARRAY_TASK_ID:?submit as an array: sbatch --array=0-$((NSHARDS-1))}"

"$ENV_PY" "$CODE_DIR/embed.py" run --workdir "$WORK_DIR" --shard "$TASK/$NSHARDS" ${SHARD_TAG:+--shard-tag "$SHARD_TAG"} "$@" &
PID=$!
trap 'echo ">>> time limit near: asking embed.py to save and stop"; kill -USR1 $PID 2>/dev/null || true' USR1
set +e
wait $PID; STATUS=$?
while kill -0 $PID 2>/dev/null; do wait $PID; STATUS=$?; done
set -e
rm -rf "$WORK_DIR"

CACHE="$EMBED_ROOT/output/$RUN_NAME/_cache"
if [[ $STATUS -eq 3 ]]; then
    echo ">>> Shard $TASK stopped before the end: resubmitting it"
    (cd "$CODE_DIR" && sbatch --array="$TASK" slurm/job_shard.slurm "$@")
elif [[ $STATUS -ne 0 ]]; then
    echo ">>> embed.py failed with exit code $STATUS (resubmit by hand: sbatch --array=$TASK slurm/job_shard.slurm $*)"
else
    N_DONE=$(ls "$CACHE"/shard-${SHARD_TAG:+$SHARD_TAG-}[0-9][0-9][0-9]-of-$(printf %03d "$NSHARDS")/DONE 2>/dev/null | wc -l)
    echo ">>> Shard $TASK done; $N_DONE of $NSHARDS shards done"
    if [[ $N_DONE -eq $NSHARDS ]] && mkdir "$CACHE/assemble${SHARD_TAG:+-$SHARD_TAG}.submitted" 2>/dev/null; then
        echo ">>> All shards done: submitting the job that writes the outputs (and then matching)"
        if [[ -n "${ASSEMBLE_ARGS:-}" ]]; then
            # shellcheck disable=SC2086
            (cd "$CODE_DIR" && sbatch slurm/job_embed.slurm $ASSEMBLE_ARGS)
        else
            (cd "$CODE_DIR" && sbatch slurm/job_embed.slurm "$@")
        fi
    fi
fi
echo "Job $SLURM_JOB_ID ($TASK) finished at $(date)"
exit $STATUS
