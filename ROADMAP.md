# Roadmap: how to read this code

Where every piece comes from, and the order to read it in. Companion to [CODE_MAP.md](CODE_MAP.md) (paper section → original file)
and [detection-methods/aletheia/tools/README.md](detection-methods/aletheia/tools/README.md) (how to run).

## Labels

| Label | Meaning |
|---|---|
| **ORIGINAL** | The authors' file, run unchanged from `detection-methods/aletheia/aletheia-code/` (byte-identical to the bonndata download in `repication code/doi-10.60507-fk2-f4vqrh/`; `dolospy/` from their GitHub, commit 9c70e05). `detection-methods/aletheia/tools/verify.py` checks the checksums. |
| **COPIED** | Lines copied word for word from an original file into one of ours (checked by `verify`). |
| **ADAPTED** | Our code re-implementing an original routine's logic (could drift in principle). |
| **OURS** | Written here. Marked "EXTENSION" in the file if it is not part of Aletheia at all. |

## The big picture (one bundle, start to end)

```
npm package ──► bundle.js + .map ──► ground truth ──► compartments ──► fingerprints ──► match against index ──► scores ──► evaluation
                (generate_bundles)   (source map)     (bundler code)    (dolospy)          (index = pseudo-bundles     (notebook
                                                                                           of every version)            metric)
library versions ──► file selection ──► pseudo-bundle ──► swc minify ──► fingerprints (k=27, w=15) ──► index/<pkg>.index.json
```

## Step 0: the method (no code)

1. The paper `repication code/Aletheia.pdf`: §3 (file selection, transpilation, pseudo-bundling, winnowing), §4 (bundlers, compartments, ground truth).
2. [CODE_MAP.md](CODE_MAP.md): which original file implements which section, and what is missing or broken in the publication.

## Step 1: the original Aletheia code (ORIGINAL), in data-flow order

| # | Read | What to look for |
|---|---|---|
| 1 | [scripts/local_version_fetcher.py](detection-methods/aletheia/aletheia-code/scripts/local_version_fetcher.py), [scripts/npm_mirror.py](detection-methods/aletheia/aletheia-code/scripts/npm_mirror.py) | Which versions are fetched; how tarballs are unpacked (only `*.js`/`*.json`, `package/` stripped). Silent skip on errors. |
| 2 | [scripts/file-selector.mjs](detection-methods/aletheia/aletheia-code/scripts/file-selector.mjs) `fileSelector()` (line 14) | §3.1: which files of a version are used (jsdelivr/unpkg fields, main/module, heuristics). The `countChar` bug lives here. |
| 3 | [identification/aletheia-preprocessor.mjs](detection-methods/aletheia/aletheia-code/scripts/identification/aletheia-preprocessor.mjs): `readDir()` (115) → `rewriteImports()` (14) → `minify()` (154), server at the end | §3.2–3.3: the pseudo-bundle (files wrapped as an array of functions, ESM→CJS), then swc. Worker: [aletheia-preprocessor.worker.mjs](detection-methods/aletheia/aletheia-code/scripts/identification/aletheia-preprocessor.worker.mjs); HTTP: [bun-serve.mjs](detection-methods/aletheia/aletheia-code/scripts/bun-serve.mjs). |
| 4 | [dolospy/dolospy/__main__.py](detection-methods/aletheia/aletheia-code/dolospy/dolospy/__main__.py) `__preindexer` (40) and `dolospy/src/*.cpp` | Index building: asks the preprocessor for each version, tokenizes (tree-sitter), winnows (k=27, w=15), writes `<pkg>.index.json`. |
| 5 | [scripts/generate_bundles.py](detection-methods/aletheia/aletheia-code/scripts/generate_bundles.py) | §4.1 lab bundles: one package per bundle, built with pnpm + webpack, with source maps. |
| 6 | [identification/identify_bundler.mjs](detection-methods/aletheia/aletheia-code/scripts/identification/identify_bundler.mjs), [identify_compartments.mjs](detection-methods/aletheia/aletheia-code/scripts/identification/identify_compartments.mjs) | §4: which bundler made a bundle; splitting it into per-package compartments. |
| 7 | [identification/identify.mjs](detection-methods/aletheia/aletheia-code/scripts/identification/identify.mjs): `fetchPnpmVersions` (64), `fetchNpmLibraries` (89), endpoints (from 145) | §4.2.2 ground truth from the source map; the analysis server. Note: it reads only the old Dolos-JS index format, so it cannot read dolospy indexes (CODE_MAP item 1). |
| 8 | [evaluation/common.py](detection-methods/aletheia/aletheia-code/evaluation/common.py) `metric`, [evaluation/real-aletheia.ipynb](detection-methods/aletheia/aletheia-code/evaluation/real-aletheia.ipynb) `real_version_detection()` | The score (`covered / leftTotal`) and the evaluation (major/minor/patch errors, ties count as correct). |

Not used by the tools: `aletheia_speed_eval*.py` (call an endpoint that was removed), `pack_bundles.py`, `analyze_bundle_dataset.py`,
`vulnerability-database.py` (no database available), the other notebooks (RQ1/RQ3 figures).

## Step 2: the tools that run it (`detection-methods/aletheia/tools/`), by hand

Start at the command line and follow one run: `index.py` → `detect.py` → `evaluate.py`.

| # | Read | Origin | Role |
|---|---|---|---|
| 1 | [detection-methods/aletheia/tools/README.md](detection-methods/aletheia/tools/README.md) | OURS | How to run; table of original vs glue. |
| 2 | [verify.py](detection-methods/aletheia/tools/verify.py) | OURS | Checks the originals are unchanged and the copied functions still match. |
| 3 | [aletheia_tools/config.py](detection-methods/aletheia/tools/aletheia_tools/config.py) | OURS | Every setting and folder. |
| 4 | [index.py](detection-methods/aletheia/tools/index.py), [aletheia_tools/index.py](detection-methods/aletheia/tools/aletheia_tools/index.py) `ensure_index` | OURS (glue) calling ORIGINAL | ORIGINAL `local_version_fetcher.py` + `npm_mirror.py` (or a downloaded mirror) → preprocessor → dolospy preindexer. |
| 5 | [js/run-preprocessor.mjs](detection-methods/aletheia/tools/js/run-preprocessor.mjs), [js/alias-loader.mjs](detection-methods/aletheia/tools/js/alias-loader.mjs) | OURS (no effect on output) | Start the ORIGINAL preprocessor under its old name; redirect two imports. |
| 6 | [js/alias-hook.mjs](detection-methods/aletheia/tools/js/alias-hook.mjs) | OURS (**changes results**) | Defines the `wrapJson` the original calls but never defines. Off: `define_wrapjson: false`. |
| 7 | [detect.py](detection-methods/aletheia/tools/detect.py), [js/compartments.mjs](detection-methods/aletheia/tools/js/compartments.mjs) | OURS calling ORIGINAL | Original bundler/compartment functions, same dispatch as `identify.mjs`. |
| 8 | [aletheia_tools/detect.py](detection-methods/aletheia/tools/aletheia_tools/detect.py) `detect()`, `best_versions()` | **OURS (reproduces the server step the published drivers call; that server version is not published)** | Matches each query against the ORIGINAL dolospy index; score = the notebook metric; output in the format the notebook reads. |
| 9 | [evaluate.py](detection-methods/aletheia/tools/evaluate.py), [aletheia_tools/evaluate.py](detection-methods/aletheia/tools/aletheia_tools/evaluate.py) | ORIGINAL functions (read from the notebook at runtime) + OURS summary | The scores you see. |
| 10 | [js/transpile.mjs](detection-methods/aletheia/tools/js/transpile.mjs) | OURS calling ORIGINAL `minify()` | Optional (off): transpile the query as the paper says. |
| 11 | [aletheia_tools/reindex.py](detection-methods/aletheia/tools/aletheia_tools/reindex.py) (`index.py --complete`) | ORIGINAL preprocessor + dolospy `Index` | Completes the index with missing versions (the completed index, 33,855 versions). |
| 12 | [js/bun-serve-capture.mjs](detection-methods/aletheia/tools/js/bun-serve-capture.mjs), [rebuild_pseudobundles.py](detection-methods/aletheia/tools/rebuild_pseudobundles.py) | wraps ORIGINAL `bun-serve.mjs` | Saves / rebuilds every pseudo-bundle (responses unchanged). |

## Step 3: building the datasets (`dataset-constructor/`, data in `dataset/`)

| Read | Calls original? | Role |
|---|---|---|
| [dataset-constructor/README.md](dataset-constructor/README.md) | | Every dataset and how to build it. |
| [top-packages/bundle.py](dataset-constructor/top-packages/bundle.py), [extract_deps.mjs](dataset-constructor/top-packages/extract_deps.mjs) | ORIGINAL `generate_bundles.py`; COPIED ground-truth functions | Lab bundles and their ground truth. |
| [top-packages/download.py](dataset-constructor/top-packages/download.py) | ADAPTED unpacking from `npm_mirror.py` | Resumable, repairable mirror (the original skips versions silently). |
| [units/units.py](dataset-constructor/units/units.py), [extract_units_aletheia.mjs](dataset-constructor/units/extract_units_aletheia.mjs), [extract_bundle_units.mjs](dataset-constructor/units/extract_bundle_units.mjs), [minify_units.mjs](dataset-constructor/units/minify_units.mjs) | ORIGINAL `fileSelector()`, `parseLoose`, `minify()` | Units (functions, objects, …) for the similarity methods. |
| `bundler-variants/`, `jsnorm/`, `contrastive/`, `debun/` | | Bundler variants, JSNorm datasets, contrastive pairs, the DEBUN dataset. |

## Where each approach lives (all OURS except Aletheia)

| Folder | Approach |
|---|---|
| `detection-methods/` | **All detection methods**, one self-contained folder each: `aletheia/`, `jsnorm/`, `embed-detect/`, `debun/` (DEBUN graphs: `debun/version-detection/`); package detection is `jsnorm/pkg-detect/`. Each runs on its own: its code, its own copy of the shared code (`shared/`), its own `indexes/<dataset>/` and `runs/<run>/` (not in git); input data only from `dataset/` |
| `detection-methods/aletheia/aletheia-code/` | Aletheia, the authors' code (ORIGINAL, never modified) |
| `detection-methods/aletheia/tools/` | The tools that run Aletheia by hand: index, detect, evaluate |
| `dataset-constructor/` | All code that builds datasets: top packages, bundles, ground truth, downloads, units, bundler variants, JSNorm and contrastive datasets, DEBUN |
| `dataset/` | All the datasets, including the downloaded package versions every index is built from (`<dataset>/dependency-downloads/`) (data, not in git) |
| `detection-methods/embed-detect/` | Embedding approach: embed units (`embed.py`), vector index (`match.py`), similarity cache (`simcache.py`), contrastive fine-tuning (`contrastive/`) |
| `detection-methods/jsnorm/` | JSNorm approach: normaliser (`jsnorm.mjs`), 3-gram Dice similarity cache (`textcache.py`) |
| `detection-methods/debun/` | DEBUN: the authors' tool (`upstream/`, ORIGINAL, unchanged), its build (`tool/`), our adaptation for version detection (`version-detection/`: exact POG hashes, Weisfeiler-Lehman similarity) |
| `detection-methods/jsnorm/pkg-detect/` | Package detection (which libraries are in a bundle) |
| `detection-methods/shared/` | Master copy of the code all similarity methods share: unit index and similarity cache (`match.py`, `simcache.py`), version decision (`simcache_grid.py`), lineages, scoring with Aletheia's own metric (`eval_aletheia.py`, `aletheia_score.py`, `aletheia-eval/`). Copied into each method by `sync_shared.py` (`--check`: copies identical) |
| `configs/` | Aletheia configs, one per dataset (`top-50/aletheia.yaml`, `debun/aletheia.yaml`) |
| `results-old/` | the results reported until 19 December 2026 (evaluations, reports), kept as documentation; nothing reads it (renamed from `results/` so that any leftover path to it fails). New runs write into `detection-methods/<method>/runs/` (in git: only the README and the 13 December snapshot) |
| `work/` | scratch, safe to delete |

## Step 4: the embedding method (`detection-methods/embed-detect/`, all OURS)

| # | Read | Role |
|---|---|---|
| 1 | [detection-methods/embed-detect/README.md](detection-methods/embed-detect/README.md) | Overview and HPC usage. |
| 2 | [embed.py](detection-methods/embed-detect/embed.py) `cmd_run` (116), `process_archive` (171) | Embeds unit texts on Marvin (jina-code-0.5b), with a shared vector cache. |
| 3 | [match.py](detection-methods/embed-detect/shared/match.py) `build_index` (145) | The flat exact vector index (`emb.npy`, `rows.npz`, `meta.json`). |
| 4 | [simcache.py](detection-methods/embed-detect/shared/simcache.py) `package_sims` (60) | Per bundle: best similarity of each unit to each version (the cache all matching uses). |
| 5 | [simcache_grid.py](detection-methods/shared/simcache_grid.py) `detect` (71) | The matching methods: weight, intersection, anchor, relaxed ties. |
| 6 | [lineage.py](detection-methods/shared/lineage.py) | Function lineages (an edit is not a new birth). |
| 7 | [eval_aletheia.py](detection-methods/shared/eval_aletheia.py) | Scores the embeddings with ORIGINAL `real_version_detection()`; `--matched` (same version database as Aletheia), `--behind`, `--relax-aletheia`. |

## Following one bundle by hand

```bash
python detection-methods/aletheia/tools/verify.py --config configs/top-50/aletheia.yaml          # originals unchanged?
ls dataset/top-50/bundler-variants/original-aletheia-lab-settings/<bundle-id>/                     # bundle.js, .map, meta.json (ground truth)
ls detection-methods/aletheia/runs/top-50/detections/<bundle-id>/         # fingerprints.json, result.<mode>.json
zcat detection-methods/aletheia/indexes/top-50/pseudobundles/react/18.3.1.js.gz | head   # a pseudo-bundle as fingerprinted
```

Then read `meta.json` (step 3), `result.no-compartments.json` (step 2.8) and `results/metrics.json` (step 2.9).
