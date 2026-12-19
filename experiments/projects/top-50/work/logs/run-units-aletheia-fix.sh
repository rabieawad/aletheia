#!/bin/bash
# the 7 packages that failed (unpkg file missing), then the bundle side again, then minify what changed
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
P=@ionic/core,@pine-ds/icons,@zonos/elements,htm,ionicons,timezones-ical-library,tippy.js
.venv/bin/python aletheia/pipeline/run.py units --config projects/top-50/config.yaml --units-files aletheia --packages $P --parallel 2
echo "FIX UNITS EXIT $?"
while systemctl --user is-active -q aletheia-units-af; do sleep 30; done   # the first job's minify must be done
for p in @ionic+core @pine-ds+icons @zonos+elements htm ionicons timezones-ical-library tippy.js; do
  f=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.units.jsonl
  [ -f $f ] && UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs $f /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/$p.units.jsonl && cp /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.summary.json /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/
done
echo "FIX MINIFY UNITS EXIT $?"
.venv/bin/python aletheia/pipeline/run.py bundle-units --config projects/top-50/config.yaml --units-files aletheia
echo "FIX BUNDLE-UNITS EXIT $?"
rm -rf /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/bundle-units-aletheia-min
UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs --dir /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/bundle-units-aletheia /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/bundle-units-aletheia-min
echo "FIX MINIFY BUNDLES EXIT $?"
echo FIX ALL DONE
