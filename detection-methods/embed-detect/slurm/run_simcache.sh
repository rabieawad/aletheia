#!/bin/bash
# Similarity cache in SHARDS parallel jobs per bundling, then a final job per bundling: completeness check + timing
# (+ the grid of detection methods vs Aletheia if ALETHEIA is set).
# Run AFTER embedding is done (AFTER=<jobid> makes the index job wait for that job). Order: one index job (the
# package index, shared by every bundling), then per bundling SHARDS similarity jobs and its final job.
#   cd embeddings && EMBED_ROOT=~/embed_runs_jsnorm_debun bash slurm/run_simcache.sh
#   BUNDLE_PREFIXES="bundle-units bundle-units-webpack-hoist ..."  several bundlings of the same packages
#   default: ONE job per run: index + all bundlings (2 h, resubmits itself); SIM_SHARDS=N: index job + N jobs per bundling
#   PKG_PREFIX=units, BUNDLE_PREFIXES=bundle-units, RUN=jina-code-0.5b (defaults)
# Results: $EMBED_ROOT/match/simcache-units/ (bundle-units), simcache-units--<name>/ (bundle-units-<name>)
set -euo pipefail
cd "$(dirname "$0")/.."
export EMBED_ROOT="${EMBED_ROOT:-$HOME/embed_runs}"
SHARDS="${SHARDS:-8}"
export PKG_PREFIX="${PKG_PREFIX:-units}" NSHARDS="$SHARDS"
RUN="${RUN:-${RUN_NAME:-jina-code-0.5b}}"   # RUN_NAME: set by run_all.sh (chained runs)
PART=${PARTITION:+--partition=$PARTITION}
if [[ -z "${SIM_SHARDS:-}" ]]; then   # default: ONE job: index + all bundlings (the computation is small)
    # shellcheck disable=SC2086
    A=$(STEP=all BUNDLE_PREFIXES="${BUNDLE_PREFIXES:-bundle-units}" sbatch --parsable $PART \
        ${AFTER:+--dependency=afterok:$AFTER} slurm/job_simcache.slurm --run "$RUN" --pkg-prefix "$PKG_PREFIX")
    echo "Submitted: one job ($A): index, then similarities + check + timing for: ${BUNDLE_PREFIXES:-bundle-units}"
    exit 0
fi
# shellcheck disable=SC2086
I=$(STEP=index sbatch --parsable $PART ${AFTER:+--dependency=afterok:$AFTER} slurm/job_simcache.slurm \
    --run "$RUN" --pkg-prefix "$PKG_PREFIX")
echo "Submitted: index job $I"
SHARDS="$SIM_SHARDS"; export NSHARDS="$SHARDS"
for BP in ${BUNDLE_PREFIXES:-bundle-units}; do
    ARGS="--run $RUN --pkg-prefix $PKG_PREFIX --bundle-prefix $BP"
    # shellcheck disable=SC2086
    J=$(sbatch --parsable $PART --dependency=afterok:$I --array=0-$((SHARDS-1)) slurm/job_simcache.slurm $ARGS)
    # shellcheck disable=SC2086
    G=$(STEP=grid sbatch --parsable $PART --dependency=afterok:$J slurm/job_simcache.slurm $ARGS)
    echo "Submitted for $BP: similarity shards $J (array 0-$((SHARDS-1))), then check + timing $G"
done
echo "Logs: simcache_<job>_<task>.log; the final job's log ends with the timing summary"
