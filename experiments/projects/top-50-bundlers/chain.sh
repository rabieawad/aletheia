#!/bin/bash
# One job at a time (the machine has 12 cores / 14 GB): finish the builds, JSNorm baseline, then Aletheia per variant.
set -u
R=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
cd $R
echo "$(date +%T) builds" 
python3 dataset-constructor/bundler-variants/build_all.py --jobs 1 >> projects/top-50-bundlers/build.log 2>&1
echo "$(date +%T) jsnorm baseline"
O=projects/top-50-bundlers/jsnorm/original
.venv/bin/python jsnorm/textcache.py --emb-root hpc_results/embed_runs_af --out $O --pkg-prefix units-complete \
  --pkg-units projects/top-50/work/dataset/after-min/packages --new-bundles projects/top-50/work-complete/bundle-units-aletheia \
  --sample 4 --jobs 1 > projects/top-50-bundlers/jsnorm-original.log 2>&1
for v in webpack-orig webpack-hoist webpack-nomin rollup-min rollup-nomin esbuild-min esbuild-nomin; do
  echo "$(date +%T) aletheia $v"
  python3 projects/top-50-bundlers/run_aletheia.py --variants $v --parallel 1
done
echo "$(date +%T) done"
