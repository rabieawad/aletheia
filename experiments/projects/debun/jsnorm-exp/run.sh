# Experimental JSNorm on DEBUN: the bundle units get the same swc step as the index (Aletheia's settings:
# ES5 + compress, no mangle), then JSNorm, matching and scoring exactly as projects/debun/jsnorm.
set -e
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
O=projects/debun/jsnorm-exp; E=projects/debun/marvin-results/embed_runs_debun
export PATH=.deps/node/bin:$PATH MINIFY_WORKERS=4
tar xzf $E/input/bundle-units-part001.tgz -C $O/src-bundles --strip-components=1
nice node --max-old-space-size=6000 dataset-constructor/units/minify_units.mjs --dir $O/src-bundles $O/bundles-min > $O/minify.log 2>&1
cp $O/src-bundles/*.summary.json $O/bundles-min/ 2>/dev/null || true
nice .venv/bin/python jsnorm/textcache.py --emb-root $E --out $O --bundle-units $O/bundles-min --jobs 3 > $O/textcache.log 2>&1
for t in 0.8 0.6; do
  nice .venv/bin/python evaluation/eval_aletheia.py --root $O --aletheia projects/debun/work-original/detect/bundles \
    --pkg-prefix units --matched --tau $t --sweep-tokens 20 --sweep-methods intersection --sweep-kinds functions \
    --sweep-births off --out-suffix=-tau$t > $O/eval-tau$t.log 2>&1
done
echo DONE
