#!/bin/bash
# Strictly one job at a time: per variant, Aletheia (2 workers) then JSNorm (1 worker). Resumable.
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50-bundlers
for v in esbuild-nomin webpack-orig esbuild-min webpack-hoist webpack-nomin rollup-min rollup-nomin; do
  if [ ! -f out/$v/DONE ]; then
    echo "$(date +%T) aletheia $v"
    /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/.venv/bin/python run_aletheia.py --variants $v --parallel 1
  fi
  if [ -f out/$v/DONE ] && [ ! -f jsnorm/$v/match/eval-aletheia-matched-tokens-tau0.6/summary.json ]; then
    echo "$(date +%T) jsnorm $v"
    ./jsnorm_variant.sh $v
  fi
done
echo "$(date +%T) all done"
