#!/bin/bash
# ============================================================================
# SLURM job: match the bundle units against the package units of a finished embedding run, identify the
# packages and versions of every bundle and evaluate against the ground truth (match.py, now archived: match-and-score/archive/match__archive.py; not part of the final results).
#
# SUBMIT FROM THE embeddings/hpc-code/ FOLDER (everything after the script name goes to match__archive.py):
#   sbatch slurm/job_match.slurm --run jina-code-0.5b
#   sbatch slurm/job_match.slurm --run jina-code-0.5b --name oracle --queries originals
#   sbatch slurm/job_match.slurm --run jina-code-0.5b --name t90 --tau 0.90 --neighbors-from default
#   sbatch slurm/job_match.slurm --run jina-code-0.5b --name sweep --sweep --neighbors-from default   # many thresholds
#
# Needs: $EMBED_ROOT/input/units-part*.tgz + bundle-units-part*.tgz and their *.embeddings.tgz in
# $EMBED_ROOT/output/<run>/ (all archives "done" in: python embed.py status --run <run>).
# Results: $EMBED_ROOT/match/<name>/ (eval/report.md first). The package index is built once per run
# in $EMBED_ROOT/match/_index/ and reused.
# ============================================================================
#SBATCH --job-name=match
#SBATCH --partition=sgpu_long
#SBATCH --account=ag_ifi_martini
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=128G
#SBATCH --time=01:00:00
#SBATCH --output=match_%j.log
#SBATCH --error=match_%j.log

set -euo pipefail
CODE_DIR="${CODE_DIR:-$SLURM_SUBMIT_DIR}"
[[ -f "$CODE_DIR/match-and-score/archive/match__archive.py" ]] || CODE_DIR="$(dirname "$CODE_DIR")"
export EMBED_ROOT="${EMBED_ROOT:-$HOME/embed_runs}"
ENV_DIR="${ENV_DIR:-$HOME/envs/embed}"
ENV_PY="$ENV_DIR/bin/python"
echo "Job $SLURM_JOB_ID on $(hostname) at $(date)"
echo ">>> root=$EMBED_ROOT  args: $*"
test -x "$ENV_PY"             || { echo "ERROR: no environment at $ENV_DIR. Create it once with: bash slurm/setup_env.sh"; exit 1; }
test -f "$CODE_DIR/match-and-score/archive/match__archive.py"  || { echo "ERROR: match-and-score/archive/match__archive.py not found in $CODE_DIR; submit from the embeddings/hpc-code/ folder"; exit 1; }
module load Miniforge3
source activate "$ENV_DIR"
WORK_DIR="${TMPDIR:-/tmp}/match_$SLURM_JOB_ID"   # node-local: archives are unpacked here
mkdir -p "$WORK_DIR"
nvidia-smi || true
set +e
"$ENV_PY" "$CODE_DIR/match-and-score/archive/match__archive.py" --workdir "$WORK_DIR" "$@"
STATUS=$?
set -e
rm -rf "$WORK_DIR"
echo "Job $SLURM_JOB_ID finished at $(date) with exit code $STATUS"
exit $STATUS
