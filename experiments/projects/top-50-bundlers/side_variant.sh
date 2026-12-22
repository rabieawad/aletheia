#!/bin/bash
# Side job (one only, next to chain_seq.sh): $V bundle units without detection, then JSNorm matching only.
V=${1:?variant}
R=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
cd $R
C=projects/top-50-bundlers/out/$V/config.yaml
export PATH=$R/.deps/node/bin:$PATH
echo "$(date +%T) deps"
.venv/bin/python dataset-constructor/top-packages/archive/make_bundle__archive.py --config $C >> projects/top-50-bundlers/out/$V/side.log 2>&1
echo "$(date +%T) bundle-units"
.venv/bin/python dataset-constructor/units/units.py bundles --config $C --units-files aletheia >> projects/top-50-bundlers/out/$V/side.log 2>&1
echo "$(date +%T) jsnorm matching"
MATCH_ONLY=1 projects/top-50-bundlers/jsnorm_variant.sh $V
echo "$(date +%T) side done"
