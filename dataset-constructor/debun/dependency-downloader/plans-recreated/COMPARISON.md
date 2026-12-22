# Plans recreated on 2026-12-22, compared with the originals of 2026-12-12

The scripts of `dependency-downloader/` were run unchanged, with their folders pointed at a sandbox (nothing in
`results-old/` or `dataset/` was written; downloading was switched off). Originals: `../plans/` (moved there from `results-old/debun/plans/`) and
`dataset/debun/dependencies-of-bundles-downloads/github/plan.json`. File paths inside the selections are compared by
their version folder (`cdn/files/<lib>@<v>`), since the originals were made in a folder that has moved since.

| Plan | Made by | Same as the original |
|---|---|---|
| `selection-cdn.json` | `bridge/select_cdn.py` | identical |
| `selection-github.json` | `bridge/select_github.py` | identical |
| `selection-repair.json` | `bridge/select_repair.py` | identical |
| `probe-github-fileselector.json` | `bridge/probe_selector.mjs` | identical |
| `github-plan.json` | `download_github.py` | identical (207 GitHub-only versions) |
| `npm-packages.txt` | `plan_downloads.py` | identical |
| `cdn-plan.json` | `plan_downloads.py` | the same 269 cdn-only versions; only the count of all cdnjs versions grew by 1 for core-js, three.js, underscore.js, vue |
| `npm-plan.json` | `plan_downloads.py` | every original version still there, plus 4 released since: core-js 3.52.0, three 0.188.0, underscore 1.13.9, vue 3.5.48 |
| `version-sources.csv` | `version_sources.py` | the same 3,011 rows plus the 4 new releases; every column the same except `indexed` on 20 rows (below) |

`indexed`: the original read the index of the npm run, whose manifest no longer exists; the recreation used the final
merged DEBUN index instead. The 20 rows are exactly what changed between the two: backbone 0.3.1-0.3.3 and vue 0.8.6
(added later by the repair), Modernizr 3.0.0-3.9.1 (added from cdnjs, npm's modernizr is the build tool), and bootstrap
0.0.1, 0.0.2 and riot 0.0.0 (in the npm run, but with no code, so not in the final index).

Not recreated: `npm/plan.json` (written by the archived npm downloader while it downloads every npm version).
