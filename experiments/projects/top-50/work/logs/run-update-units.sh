#!/bin/bash
# After the index completion: units for the changed packages only, then a DELTA for the existing embedding run
# (only texts never embedded before are embedded; everything else is reused from the run's cache).
set -o pipefail
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
export PATH=$PWD/.deps/node/bin:$PATH
W=$PWD/projects/top-50/work
L=$W/logs
while ! grep -q '^EXIT' $L/complete-index.log 2>/dev/null; do sleep 30; done
grep -q '^EXIT 0' $L/complete-index.log || echo "NOTE: complete-index did not exit 0 (failed versions are listed in its log)"

# 1. which packages changed (new versions, or versions with fingerprints but no units)
.venv/bin/python $L/update_units.py select $W --pending || exit 1
echo "STEP1 SELECT EXIT $?"

# 2. extract them again, with Aletheia's file selection, for exactly the completed index's versions
mkdir -p $W/units-aletheia-update
[[ $(cat $W/tmp/update/packages.json) == "[]" ]] || node --max-old-space-size=6000 --stack-size=20000 aletheia/pipeline/js/extract_units_aletheia.mjs --mirror $W/download/mirror \
    --out $W/units-aletheia-update --packages $W/tmp/update/packages.json --versions $W/tmp/update/versions.json
echo "STEP2 EXTRACT EXIT $?"
.venv/bin/python $L/update_units.py select $W >/dev/null   # check ALL changed packages, not only this pass's
.venv/bin/python $L/update_units.py check $W
echo "STEP2 CHECK EXIT $?"

# 3. minify them
UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs --dir $W/units-aletheia-update $W/units-aletheia-update-min
echo "STEP3 MINIFY EXIT $?"

# 4. the complete set: unchanged packages from units-aletheia-min, changed ones from the update (hard links)
rm -rf $W/units-aletheia-complete-min && mkdir -p $W/units-aletheia-complete-min
cp -l $W/units-aletheia-min/* $W/units-aletheia-complete-min/
cp -lf $W/units-aletheia-update-min/* $W/units-aletheia-complete-min/
echo "STEP4 ASSEMBLE: $(ls $W/units-aletheia-complete-min/*.units.jsonl | wc -l) packages"

# 5. delta against what the run already embedded (embed_input_af): delta-complete-* = only new texts
rm -rf embed_input_complete
.venv/bin/python embed-detect/delta_units.py --tag complete --out embed_input_complete \
    --new $W/units-aletheia-complete-min $W/bundle-units-nospline --embedded embed_input_af/*.tgz
echo "STEP5 DELTA EXIT $?"
echo ALL DONE
