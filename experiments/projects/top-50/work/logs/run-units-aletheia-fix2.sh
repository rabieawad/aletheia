#!/bin/bash
# minify the 7 re-extracted packages (package side only), then the bundle-side units again (NOT minified)
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
for p in @ionic+core @pine-ds+icons @zonos+elements htm ionicons timezones-ical-library tippy.js; do
  f=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.units.jsonl
  [ -f $f ] && UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs $f /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/$p.units.jsonl && cp /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.summary.json /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/
done
echo "FIX2 MINIFY 7 PACKAGES EXIT $?"
.venv/bin/python aletheia/pipeline/run.py bundle-units --config projects/top-50/config.yaml --units-files aletheia
echo "FIX2 BUNDLE-UNITS EXIT $?"
echo FIX2 ALL DONE
