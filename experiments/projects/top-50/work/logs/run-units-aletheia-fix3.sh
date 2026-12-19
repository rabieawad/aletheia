#!/bin/bash
# re-extract the packages with missing versions / missing files (downloads failed or run was killed), minify them
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia
export PATH=$PWD/.deps/node/bin:$PATH
.venv/bin/python aletheia/pipeline/run.py units --config projects/top-50/config.yaml --units-files aletheia --force --parallel 1 --packages @clerk/clerk-js,@clerk/localizations,@emotion/utils,@fancyapps/ui,@ionic/core,@pine-ds/icons,@zonos/elements,ace-builds,bitmovin-player,htm,instantsearch.js,intl-tel-input,jquery,jquery-ui,lottie-web,lucide-static,mermaid,moment,onnxruntime-web,pdfjs-dist,three,uikit,video.js
echo "FIX3 UNITS EXIT $?"
for p in $(echo @clerk/clerk-js,@clerk/localizations,@emotion/utils,@fancyapps/ui,@ionic/core,@pine-ds/icons,@zonos/elements,ace-builds,bitmovin-player,htm,instantsearch.js,intl-tel-input,jquery,jquery-ui,lottie-web,lucide-static,mermaid,moment,onnxruntime-web,pdfjs-dist,three,uikit,video.js | tr , ' ' | tr / +); do
  f=/media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.units.jsonl
  [ -f $f ] && UV_THREADPOOL_SIZE=12 node aletheia/pipeline/js/minify_units.mjs $f /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/$p.units.jsonl && cp /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia/$p.summary.json /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/top-50/work/units-aletheia-min/
done
echo "FIX3 MINIFY EXIT $?"
echo FIX3 ALL DONE
