# Storage report (measured 2026-12-12)

Measured with `du -sh` in the repository root. Disk (`/media/rabie/f8a06fed-…`): 372 GB, 241 GB used, 112 GB free.
The whole `aletheia/` folder: **174 GB**. Nothing has been deleted; this is a reference for a later clean-up.

## Top level

| Folder | Size | What it is |
|---|---|---|
| `projects/` | 158 GB | the three projects (below) |
| `hpc_results/embed_runs_af` | 33 GB | embedding runs copied from Marvin |
| `.git` | 2.0 GB | git history |
| `.deps` | 740 MB | tools (dolospy build etc.) |
| `.venv` | 595 MB | Python packages |
| `node_modules` | 498 MB | Node packages |
| `repication code`, `pipeline`, `aletheia-original-code`, `embeddings`, `review-logic`, docs | < 5 MB | code and documents |

## `projects/` (158 GB)

| Path | Size | What it is |
|---|---|---|
| `top-50/work/download/mirror` | 105 GB | every version of every package, unpacked (needed to rebuild or extend the index) |
| `top-50/work/download/manifests` | 646 MB | download manifests |
| `top-50/work/dataset/before-min` | 7.5 GB | unit files, raw (`where` entries, used by the archived `lineage.py`) |
| `top-50/work/dataset/after-min` | 4.4 GB | unit files, minified |
| `top-50/work/pseudobundles-complete` | 1.4 GB | every pseudo-bundle of the completed index |
| `top-50/work/index-complete` | 613 MB | completed fingerprint index (33,855 versions) |
| `top-50/work/index` | 592 MB | original fingerprint index |
| `top-50/work/bundle-units`, `bundle-units-min` | 442 MB, 303 MB | bundle units |
| `top-50/work/excluded` | 286 MB | excluded packages/versions |
| `top-50/work/bundles` | 213 MB | the lab bundles |
| `top-50/work/pseudobundles`, `logs` | 65 MB, 45 MB | first-run pseudo-bundles, logs |
| `top-50/work-complete` | 337 MB | evaluation results on the completed index |
| `debun/work/download/mirror` | 30 GB | DEBUN CDN library versions (79 libraries, 9,287 versions) |
| `debun/bundles/bundles` | 1.1 GB | DEBUN website scripts (205 sites) |
| `debun-dataset/download` | 6.5 GB | the original Zenodo archives `debun` was unpacked from |

## `hpc_results/embed_runs_af` (33 GB)

| Path | Size | What it is |
|---|---|---|
| `output` | 21 GB | embeddings |
| `match` | 11 GB | vector index, similarity cache, evaluations |
| `input` | 1.4 GB | unit archives sent to Marvin |

## Clean-up candidates (none deleted; decide case by case)

| Candidate | About | Note |
|---|---|---|
| `projects/debun-dataset/download` | 6.5 GB | only needed to rebuild `projects/debun` (Zenodo 16992345 can be re-downloaded) |
| Duplicates in `hpc_results/embed_runs_af`: first-run archives (`units-part*`, input and output), `_cache`, `match/known`, the two `_work_*` folders | ~17 GB | the index reads the `units-complete*` archives; verify before deleting |
| Old first-run folders in `projects/top-50/work` | ~1.9 GB | superseded by the `-complete` versions |
| `projects/top-50/work/download/mirror` | 105 GB | could be compressed; needed to rebuild or extend the index |

## Deleted on 2026-12-13 (with the user's approval): 29 GB freed, 68 GB → 96 GB free

| Deleted | Size | Why it was safe |
|---|---|---|
| `projects/top-50-bundlers/tmp` | 2.8 GB | build scratch of the bundler rebuild; the builds are in `out/` |
| `projects/top-50-bundlers/jsnorm-raw/esbuild-nomin/_work` | 4.1 GB | raw-token texts of the rudimentary baseline; results kept in its `match/` |
| `projects/top-50/jsnorm-dataset-dedup` | 3.5 GB | deduplicated dataset copy; results kept in `jsnorm-dedup/` |
| `projects/debun/jsnorm-v2/_work`, `jsnorm-dedup/_work`, `jsnorm-maskver/_work` | 1.5 GB | working files of finished DEBUN experiments; results kept |
| `projects/top-50-allfiles/units` | 0.8 GB | raw all-files units of the 19 test packages; minified and normalised copies kept |
| `hpc_results/embed_runs_af`: first-run `units-part*` / `bundle-units-part*` (input and output) | 7.7 GB | superseded by the `-complete` run, which the index uses (`key.json`: `units-complete`) |
| `hpc_results/embed_runs_af/match/_work_simcache-units-complete`, `_work_test-intersect`, `known` | 2.2 GB | working files of finished matching runs |
| `projects/debun-dataset/download` | 6.5 GB | original DEBUN Zenodo archives (16992345, re-downloadable), already unpacked in `projects/debun` |
