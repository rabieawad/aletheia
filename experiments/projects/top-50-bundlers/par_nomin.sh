#!/bin/bash
# Parallel job for webpack-nomin: holds the variant's lock the whole time (chain_seq.sh then skips it),
# runs Aletheia (original pipeline) and JSNorm, writes DONE only at the end.
R=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
cd $R/projects/top-50-bundlers
exec 9> out/webpack-nomin/.lock
flock -n 9 || { echo "busy"; exit 1; }
export PATH=$R/.deps/node/bin:$PATH
echo "$(date +%T) aletheia webpack-nomin"
(cd $R && .venv/bin/python pipeline/run.py batch --config projects/top-50-bundlers/out/webpack-nomin/config.yaml \
   --steps bundle,deps,detect,evaluate >> projects/top-50-bundlers/out/webpack-nomin/aletheia.log 2>&1) || exit 1
echo "$(date +%T) jsnorm webpack-nomin"
./jsnorm_variant.sh webpack-nomin && echo 0 > out/webpack-nomin/DONE
echo "$(date +%T) par done"
