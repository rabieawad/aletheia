#!/bin/bash
# One side job at a time, next to chain_seq.sh: JSNorm matching for the variants the chain reaches last.
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50-bundlers
for v in rollup-nomin webpack-nomin webpack-hoist; do
  [ -f jsnorm/$v/match/simcache-units-complete/cache.json ] && continue
  ./side_variant.sh $v
done
