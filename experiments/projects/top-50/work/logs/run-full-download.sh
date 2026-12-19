#!/bin/bash
# 1. download every indexed version (kept in work/download), 2. units with Aletheia's file selection from it,
# 3. minify the package units, 4. pack them + the existing (raw) bundle units for embedding
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
export PATH=$PWD/.deps/node/bin:$PATH
W=$PWD/projects/top-50/work
.venv/bin/python aletheia/pipeline/run.py download --config projects/top-50/config.yaml --workers 8 --passes 3
echo "STEP1 DOWNLOAD EXIT $?"
.venv/bin/python aletheia/pipeline/run.py units --config projects/top-50/config.yaml --units-files aletheia --mode download --force --parallel 3
echo "STEP2 UNITS EXIT $?"
UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs --dir $W/units-aletheia $W/units-aletheia-min
echo "STEP3 MINIFY EXIT $?"
.venv/bin/python embed-detect/pack_units.py $W/units-aletheia-min embed_input_af --name units && \
.venv/bin/python embed-detect/pack_units.py $W/bundle-units embed_input_af --name bundle-units
echo "STEP4 PACK EXIT $?"
echo ALL DONE
