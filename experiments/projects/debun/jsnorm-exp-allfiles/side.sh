# the 25 packages without three: swc (3 workers), rebuild, preliminary scores. Holds chain.lock so the three step waits.
set -e
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
O=projects/debun/jsnorm-exp-allfiles
export PATH=.deps/node/bin:$PATH MINIFY_WORKERS=3
exec 9>$O/chain.lock; flock 9
nice node --max-old-space-size=6000 dataset-constructor/units/minify_units.mjs --dir $O/units $O/units-min --only $O/packages-25.json > $O/minify-25.log 2>&1
nice .venv/bin/python $O/rebuild.py > $O/rebuild-25.log 2>&1
flock -u 9
for t in 0.8 0.6; do
  nice .venv/bin/python evaluation/eval_aletheia.py --root $O --aletheia projects/debun/work-original/detect/bundles \
    --pkg-prefix units --matched --tau $t --sweep-tokens 20 --sweep-methods intersection --sweep-kinds functions \
    --sweep-births off --out-suffix=-tau$t-without-three > $O/eval-tau$t-without-three.log 2>&1
done
echo SIDE DONE
