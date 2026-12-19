#!/bin/bash
# Contrastive fine-tuning (contrastive/train.py), then AUTOMATICALLY the standard runs with the fine-tuned model:
# embeddings of every archive + package index + similarity cache, for DEBUN and top-50 (all 8 bundlings).
#
#   cd ~/embedding-jsnorm && sbatch slurm/job_train.slurm
#
# Training data: $TRAIN_DATA (default ~/contrastive/dataset: contrastive-part*.tgz + manifest.json). The parts are
# unpacked one at a time into the node's $TMPDIR and deleted after reading: nothing loose on the home file system.
# 24 h per job (checkpoint every 500 steps); 5 min before the limit train.py saves a checkpoint and the job resubmits itself (resumes there).
# Output: $FT_DIR (default ~/contrastive/jina-code-0.5b-ft): ckpt/, model/ (merged model + training.json), logs.
# When training is done, the inputs stay where they are; NEW run folders (input/ = a link to the old input):
#   ~/embed_runs_jsnorm_debun_ft   ~/embed_runs_jsnorm_top50_ft     run name: jina-code-0.5b-ft
# Each: SHARDS (default 2) embedding jobs -> assembly -> one simcache job (index + similarities + timing).
# Test first: NO_CHAIN=1 FT_DIR=~/contrastive/test TRAIN_ARGS="--max-steps 30 --save-every 10" sbatch slurm/job_train.slurm
# TRAIN_ARGS: extra train.py options, e.g. TRAIN_ARGS="--epochs 0.5 --batch 48"
#SBATCH --job-name=train-ft
#SBATCH --partition=sgpu_long
#SBATCH --account=ag_ifi_martini
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH --time=24:00:00
#SBATCH --signal=B:USR1@300
#SBATCH --output=train_%j.log
#SBATCH --error=train_%j.log
set -uo pipefail
CODE_DIR="${CODE_DIR:-$SLURM_SUBMIT_DIR}"
[[ -f "$CODE_DIR/embed.py" ]] || CODE_DIR="$(dirname "$CODE_DIR")"
export CODE_DIR
ENV_DIR="${ENV_DIR:-$HOME/envs/embed}"
PY="$ENV_DIR/bin/python"
module load Miniforge3
source activate "$ENV_DIR"
export TMPDIR="${TMPDIR:-/tmp}"
TRAIN_DATA="${TRAIN_DATA:-$HOME/contrastive/dataset}"
FT_DIR="${FT_DIR:-$HOME/contrastive/jina-code-0.5b-ft}"
FT_RUN="${FT_RUN:-jina-code-0.5b-ft}"
MODEL_PATH="${MODEL_PATH:-jinaai/jina-code-embeddings-0.5b}"
echo "Job $SLURM_JOB_ID on $(hostname) at $(date); data=$TRAIN_DATA out=$FT_DIR"
"$PY" -c "import peft" 2>/dev/null || { echo "ERROR: peft missing: $ENV_DIR/bin/pip install peft"; exit 1; }

if [[ ! -f "$FT_DIR/model/training.json" ]]; then
    # shellcheck disable=SC2086
    "$PY" "$CODE_DIR/contrastive/train.py" --data "$TRAIN_DATA" --out "$FT_DIR" --model "$MODEL_PATH" \
        --workdir "$TMPDIR/contrastive_$SLURM_JOB_ID" ${TRAIN_ARGS:-} &
    PID=$!
    trap 'echo ">>> time limit near: saving a checkpoint"; kill -USR1 $PID 2>/dev/null' USR1
    wait $PID; STATUS=$?
    while kill -0 $PID 2>/dev/null; do wait $PID; STATUS=$?; done   # wait again after the trap interrupted it
    rm -rf "$TMPDIR/contrastive_$SLURM_JOB_ID"
    if [[ $STATUS -eq 99 ]]; then
        echo ">>> not finished: resubmitting"
        (cd "$CODE_DIR" && sbatch slurm/job_train.slurm)
        exit 0
    elif [[ $STATUS -ne 0 ]]; then
        echo ">>> train.py failed with exit code $STATUS (fix, then: sbatch slurm/job_train.slurm; it resumes)"
        exit $STATUS
    fi
fi

[[ "${NO_CHAIN:-0}" == 1 ]] && { echo ">>> fine-tuned model ready: $FT_DIR/model (NO_CHAIN=1: no runs started)"; exit 0; }
echo ">>> fine-tuned model ready: $FT_DIR/model; starting the embedding + similarity-cache runs"
start_run() {   # <old root> <new root> <bundle prefixes>
    mkdir -p "$2"
    [[ -e "$2/input" ]] || ln -s "$1/input" "$2/input"
    (cd "$CODE_DIR" && EMBED_ROOT="$2" THEN_SIMCACHE=1 SHARDS="${SHARDS:-2}" BUNDLE_PREFIXES="$3" \
        EMBED_ARGS="--model jina-code-0.5b --run $FT_RUN --model-path $FT_DIR/model" bash slurm/run_all.sh)
}
start_run "$HOME/embed_runs_jsnorm_debun" "$HOME/embed_runs_jsnorm_debun_ft" "bundle-units"
start_run "$HOME/embed_runs_jsnorm_top50" "$HOME/embed_runs_jsnorm_top50_ft" \
    "bundle-units bundle-units-webpack-orig bundle-units-webpack-hoist bundle-units-webpack-nomin bundle-units-rollup-min bundle-units-rollup-nomin bundle-units-esbuild-min bundle-units-esbuild-nomin"
echo "Job $SLURM_JOB_ID finished at $(date)"
