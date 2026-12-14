set -e
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50-allfiles/expjsnorm
export PATH=../../../.deps/node/bin:$PATH NODE_PATH=../../../node_modules MINIFY_WORKERS=4
nice node --max-old-space-size=6000 exp_minify_units.mjs --dir ../units units-min > minify-units.log 2>&1
nice node --max-old-space-size=6000 exp_minify_units.mjs --dir ../../top-50/work/dataset/before-min/bundles bundles-original --only bundles-original.json > minify-b1.log 2>&1
nice node --max-old-space-size=6000 exp_minify_units.mjs --dir ../../top-50-bundlers/out/webpack-hoist/work/dataset/before-min/bundles bundles-webpack-hoist --only bundles-webpack-hoist.json > minify-b2.log 2>&1
echo MINIFIED
