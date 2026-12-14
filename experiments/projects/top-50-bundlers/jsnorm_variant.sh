#!/bin/bash
# JSNorm matching + evaluation (τ 0.8 and 0.6) for one bundler variant: ./jsnorm_variant.sh <variant>
set -e
v=$1
R=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
cd $R
O=projects/top-50-bundlers/jsnorm/$v
mkdir -p $O/_work
ln -sfn $R/projects/top-50/jsnorm/_work/norm-units $O/_work/norm-units
[ -f $O/match/simcache-units-complete/cache.json ] || .venv/bin/python embeddings/textcache.py --emb-root hpc_results/embed_runs_af --out $O --pkg-prefix units-complete \
  --pkg-units projects/top-50/work/dataset/after-min/packages \
  --new-bundles projects/top-50-bundlers/out/$v/work/dataset/before-min/bundles --sample 4 --jobs 1 > $O/textcache.log 2>&1
[ "${MATCH_ONLY:-}" = 1 ] && { echo "$v jsnorm matched (evaluation waits for Aletheia)"; exit 0; }
for t in 0.8 0.6; do
  .venv/bin/python embeddings/eval_aletheia.py --root $O --aletheia projects/top-50-bundlers/out/$v/work/bundles \
    --pkg-prefix units-complete --matched --tau $t --sweep-tokens 20 --sweep-methods intersection --sweep-kinds functions \
    --sweep-births off --out-suffix=-tau$t > $O/eval-tau$t.log 2>&1
done
echo "$v jsnorm done"
