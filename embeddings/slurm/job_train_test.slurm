#!/bin/bash
# Quick sanity check of the whole fine-tuning path on the devel queue (A100, max 1 h), on a SMALL training set
# (~/contrastive/dataset-test, 10,673 functions of 6 packages). Nothing else is started.
#   1 train 20 steps, stop (as at a time limit)   2 resume from the checkpoint to 60 steps, merge, save the model
#   3 sanity.py: the saved model loads as embed.py loads it; retrieval mangled->JSNorm, base vs fine-tuned
#   cd ~/embedding-jsnorm && sbatch slurm/job_train_test.slurm        (partition name: check with  sinfo)
#SBATCH --job-name=train-test
#SBATCH --partition=sgpu_devel
#SBATCH --account=ag_ifi_martini
#SBATCH --gpus=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=00:45:00
#SBATCH --output=train_test_%j.log
#SBATCH --error=train_test_%j.log
set -euo pipefail
CODE_DIR="${CODE_DIR:-$SLURM_SUBMIT_DIR}"
[[ -f "$CODE_DIR/embed.py" ]] || CODE_DIR="$(dirname "$CODE_DIR")"
ENV_DIR="${ENV_DIR:-$HOME/envs/embed}"
PY="$ENV_DIR/bin/python"
module load Miniforge3
source activate "$ENV_DIR"
export TMPDIR="${TMPDIR:-/tmp}"
DATA="${TEST_DATA:-$HOME/contrastive/dataset-test}"
OUT="$HOME/contrastive/test-$SLURM_JOB_ID"
ARGS=(--data "$DATA" --out "$OUT" --workdir "$TMPDIR/ct_$SLURM_JOB_ID" --val-packages 1 --save-every 20)
"$PY" -c "import peft, torch; print('peft', peft.__version__, 'torch', torch.__version__, 'gpu', torch.cuda.get_device_name(0))"
echo ">>> 1: 20 steps"
"$PY" "$CODE_DIR/contrastive/train.py" "${ARGS[@]}" --max-steps 20 || true   # max-steps 20 = the whole run: it merges
rm -rf "$OUT/model"                                                           # forget the merge; resume from ckpt
echo ">>> 2: resume to 60 steps"
"$PY" "$CODE_DIR/contrastive/train.py" "${ARGS[@]}" --max-steps 60
echo ">>> 3: sanity"
"$PY" "$CODE_DIR/contrastive/sanity.py" --data "$DATA" --model "$OUT/model"
echo ">>> test finished at $(date); output in $OUT (delete it afterwards)"
