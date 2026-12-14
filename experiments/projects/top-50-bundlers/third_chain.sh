#!/bin/bash
# Third job: Aletheia on rollup-min (+ JSNorm evaluation; its matching is done), then Aletheia on rollup-nomin.
# run_aletheia.py locks each variant and writes DONE, so chain_seq.sh skips what this job did.
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50-bundlers
PY=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/.venv/bin/python
echo "$(date +%T) aletheia rollup-min"; $PY run_aletheia.py --variants rollup-min --parallel 1
[ -f out/rollup-min/DONE ] && { echo "$(date +%T) jsnorm eval rollup-min"; ./jsnorm_variant.sh rollup-min; }
echo "$(date +%T) aletheia rollup-nomin"; $PY run_aletheia.py --variants rollup-nomin --parallel 1
echo "$(date +%T) third done"
