#!/bin/bash
# re-extraction with Aletheia's file selection -> units-aletheia/, then minify -> units-aletheia-min/
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
.venv/bin/python aletheia/pipeline/run.py units --config projects/top-50/config.yaml --units-files aletheia --parallel 3
echo "UNITS EXIT $?"
.venv/bin/python aletheia/pipeline/run.py bundle-units --config projects/top-50/config.yaml --units-files aletheia
echo "BUNDLE-UNITS EXIT $?"
UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs --dir /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min
echo "MINIFY UNITS EXIT $?"
UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs --dir /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/bundle-units-aletheia /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/bundle-units-aletheia-min
echo "MINIFY BUNDLES EXIT $?"
echo ALL DONE
