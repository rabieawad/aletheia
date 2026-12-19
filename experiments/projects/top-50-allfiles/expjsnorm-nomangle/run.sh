set -e
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
export PATH=.deps/node/bin:$PATH MINIFY_WORKERS=4
N=projects/top-50-allfiles/expjsnorm-nomangle
nice node --max-old-space-size=6000 dataset-constructor/units/minify_units.mjs --dir projects/top-50/work/dataset/before-min/bundles $N/bundles-original --only $N/bundles-original.json > $N/minify-b1.log 2>&1
nice node --max-old-space-size=6000 dataset-constructor/units/minify_units.mjs --dir projects/top-50-bundlers/out/webpack-hoist/work/dataset/before-min/bundles $N/bundles-webpack-hoist --only $N/bundles-webpack-hoist.json > $N/minify-b2.log 2>&1
nice .venv/bin/python $N/rematch_nomangle.py > $N/rematch.log 2>&1
cat $N/rematch-exp.md
