#!/bin/bash
# The 7 bundler builds of the top-50 bundles (results/top-50-bundlers): bundle units -> swc (Aletheia's settings)
# -> JSNorm -> bundle-only dataset (functions >= 20 tokens; the index side is the top-50 one) -> Marvin archive
# bundle-units-<build>-part001.tgz next to the top-50 inputs.
set -euo pipefail
R=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
cd $R
export PATH=$R/.deps/node/bin:$PATH MINIFY_WORKERS=3
H=dataset/top-50/jsnorm
for v in ${VARIANTS:-webpack-orig webpack-hoist webpack-nomin rollup-min rollup-nomin esbuild-min esbuild-nomin}; do
  W=$H/bundlers/$v/_work
  [ -f $H/bundlers/$v/dataset/bundles.json ] && { echo "$v: done before"; continue; }
  mkdir -p $W/src-bundles $W/norm-bundles
  for f in results/top-50-bundlers/out/$v/work/dataset/before-min/bundles/*.bundle.jsonl results/top-50-bundlers/out/$v/work/dataset/before-min/bundles/*.summary.json; do ln -sf "$R/$f" "$W/src-bundles/"; done
  nice node --max-old-space-size=6000 dataset-constructor/units/minify_units.mjs --dir $W/src-bundles $W/bundles-min > $W/minify.log 2>&1
  for f in $W/bundles-min/*.bundle.jsonl; do b=$(basename "$f" .bundle.jsonl); nice node dataset-constructor/jsnorm/jsnorm.mjs < "$f" > "$W/norm-bundles/$b.norm.jsonl"; done
  nice .venv/bin/python dataset-constructor/jsnorm/jsnorm_dataset.py --no-packages --name "top-50, $v" --out $H/bundlers/$v/dataset \
     --bundle-norm $W/norm-bundles --bundle-units $W/bundles-min --truth results/top-50-bundlers/jsnorm/$v/match/simcache-units-complete
  nice .venv/bin/python dataset-constructor/contrastive/pack_jsnorm_dataset.py $H/bundlers/$v/dataset $H/marvin bundle-units-$v
  echo "$v: $(tail -1 $W/minify.log | cut -c1-120)"
done
echo ALL VARIANTS DONE
