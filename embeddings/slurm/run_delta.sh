#!/bin/bash
# Add a new set of units to the EXISTING embedding run, embedding only texts never embedded before
# (archives from delta_units.py, copied to $EMBED_ROOT/input/):
#   1. SHARDS parallel GPU jobs embed delta-<TAG>-part*.tgz into the run's vector cache
#      (_cache/shard-<TAG>-I-of-N/; the run's earlier shard folders are not touched)
#   2. one job writes the outputs of delta-<TAG>, units-<TAG> and bundle-units-<TAG> (their vectors are all in the
#      cache now, so no GPU embedding), then
#   3. the matching job on the new set: --pkg-prefix units-<TAG> --bundle-prefix bundle-units-<TAG>, by default
#      --known-packages (versions of the given packages, as Aletheia); MATCH_ARGS="--name <n> --sweep" for detection
#
#   cd embeddings && TAG=af bash slurm/run_delta.sh
#   TAG=af SHARDS=4 MATCH_ARGS="--name af --sweep" bash slurm/run_delta.sh     # package detection instead
#
# Follow: squeue --me ; tail -f shard_<id>_<task>.log embed_<id>.log match_<id>.log
set -euo pipefail
cd "$(dirname "$0")/.."
: "${TAG:?set TAG, the --tag given to delta_units.py (e.g. TAG=af)}"
export EMBED_ROOT="${EMBED_ROOT:-$HOME/embed_runs}"
MODEL="${MODEL:-jina-code-0.5b}"
RUN="${RUN:-$MODEL}"                 # the EXISTING run whose cache gets the new vectors
SHARDS="${SHARDS:-8}"
IN="$EMBED_ROOT/input"

shopt -s nullglob
DELTA=("$IN"/delta-"$TAG"-part*.tgz)
LIGHT=("$IN"/units-"$TAG"-part*.tgz "$IN"/bundle-units-"$TAG"-part*.tgz)
shopt -u nullglob
[[ ${#LIGHT[@]} -gt 0 ]] || { echo "ERROR: no units-$TAG-part*.tgz / bundle-units-$TAG-part*.tgz in $IN"; exit 1; }
[[ -d "$EMBED_ROOT/output/$RUN/_cache" ]] || { echo "ERROR: run '$RUN' has no cache in $EMBED_ROOT/output/$RUN (set RUN=...)"; exit 1; }
names() { for f in "$@"; do basename "$f"; done | tr '\n' ' '; }

export AUTO_RESUBMIT=1
# default: Aletheia's setting (packages given, versions found), tau 0.8 as chosen by the sweep of the first run
export THEN_MATCH="--run $RUN --pkg-prefix units-$TAG --bundle-prefix bundle-units-$TAG ${MATCH_ARGS:---name $TAG-known --known-packages --tau 0.8}"

# ---- protection of what is already there -------------------------------------------------------------------------
# The delta only ADDS files: shard-<TAG>-* cache folders, <delta|units|bundle-units>-<TAG>-*.embeddings.tgz, new
# entries in state.json (rewritten atomically), match/<name>/ and a new match/_index/<..units-TAG..>/. Guards:
[[ "$TAG" =~ ^[a-z][a-z0-9]*$ ]] || { echo "ERROR: TAG must be lowercase letters/digits starting with a letter"; exit 1; }
[[ "$TAG" =~ ^part[0-9]*$ ]] && { echo "ERROR: TAG '$TAG' looks like an archive part of the first run"; exit 1; }
MATCH_NAME=$(sed -nE 's/.*--name[ =]([^ ]+).*/\1/p' <<<"$THEN_MATCH"); MATCH_NAME=${MATCH_NAME:-default}
OUT="$EMBED_ROOT/output/$RUN"
if [[ "${RESUME:-0}" != 1 ]]; then
    shopt -s nullglob
    used=("$OUT/_cache"/shard-"$TAG"-* "$OUT"/delta-"$TAG"-*.embeddings.tgz "$OUT"/units-"$TAG"-*.embeddings.tgz \
          "$OUT"/bundle-units-"$TAG"-*.embeddings.tgz)
    shopt -u nullglob
    [[ ${#used[@]} -eq 0 ]] || { echo "ERROR: TAG '$TAG' was used before in run '$RUN' (${used[0]} ...)."; \
        echo "       Pick another TAG, or RESUME=1 to continue that same delta."; exit 1; }
    [[ ! -e "$EMBED_ROOT/match/$MATCH_NAME" ]] || { echo "ERROR: match/$MATCH_NAME exists; it would be overwritten."; \
        echo "       Pick another TAG or MATCH_ARGS=\"--name <new> ...\"."; exit 1; }
fi
# snapshot (hard links: no extra space): every file of the run and of match/ as it is now. Writes replace files
# atomically (new inode), so the snapshot keeps the old content whatever happens. Old files are also made read-only.
SNAP="$EMBED_ROOT/snapshots/before-$TAG-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$SNAP"
cp -al "$OUT" "$SNAP/output-$RUN"
[[ -d "$EMBED_ROOT/match" ]] && cp -al "$EMBED_ROOT/match" "$SNAP/match"
find "$OUT/_cache" "$OUT" -maxdepth 1 -type f \( -name '*.embeddings.tgz' -o -name 'part-*.npz' \) -exec chmod a-w {} +
find "$OUT/_cache" -mindepth 2 -type f ! -path "*/shard-$TAG-*" -exec chmod a-w {} +   # this delta's own: writable
[[ -d "$EMBED_ROOT/match" ]] && find "$EMBED_ROOT/match" -type f ! -path "$EMBED_ROOT/match/$MATCH_NAME/*" \
    ! -path "*_units-${TAG}_*" -exec chmod a-w {} +
echo "Snapshot of the existing run and matches: $SNAP ($(find "$SNAP" -type f | wc -l) files, hard links)"
WRITE_ARGS="--model $MODEL --run $RUN --files $(names "${DELTA[@]}" "${LIGHT[@]}")"
PART=${PARTITION:+--partition=$PARTITION}

if [[ ${#DELTA[@]} -eq 0 ]]; then
    echo "No delta-$TAG archives: every text is already embedded. Writing the outputs, then matching."
    # shellcheck disable=SC2086
    sbatch $PART slurm/job_embed.slurm $WRITE_ARGS
    exit 0
fi
export NSHARDS="$SHARDS" RUN_NAME="$RUN" SHARD_TAG="$TAG" ASSEMBLE_ARGS="$WRITE_ARGS"
# shellcheck disable=SC2086
sbatch $PART --array=0-$((SHARDS-1)) slurm/job_shard.slurm --model "$MODEL" --run "$RUN" --files $(names "${DELTA[@]}")
echo "Submitted: $SHARDS shard jobs embedding $(names "${DELTA[@]}")into run '$RUN';"
echo "then the outputs of $(names "${DELTA[@]}" "${LIGHT[@]}")"
echo "then matching: $THEN_MATCH"
