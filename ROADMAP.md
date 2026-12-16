# Roadmap: how to read this code

Where every piece comes from, and the order to read it in. Companion to [CODE_MAP.md](CODE_MAP.md) (paper section → original file)
and [pipeline/README.md](pipeline/README.md) (how to run).

## Labels

| Label | Meaning |
|---|---|
| **ORIGINAL** | The authors' file, run unchanged from `aletheia-code/` (byte-identical to the bonndata download in `repication code/doi-10.60507-fk2-f4vqrh/`; `dolospy/` from their GitHub, commit 9c70e05). `pipeline/run.py verify` checks the checksums. |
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
| 1 | [scripts/local_version_fetcher.py](aletheia-code/scripts/local_version_fetcher.py), [scripts/npm_mirror.py](aletheia-code/scripts/npm_mirror.py) | Which versions are fetched; how tarballs are unpacked (only `*.js`/`*.json`, `package/` stripped). Silent skip on errors. |
| 2 | [scripts/file-selector.mjs](aletheia-code/scripts/file-selector.mjs) `fileSelector()` (line 14) | §3.1: which files of a version are used (jsdelivr/unpkg fields, main/module, heuristics). The `countChar` bug lives here. |
| 3 | [identification/aletheia-preprocessor.mjs](aletheia-code/scripts/identification/aletheia-preprocessor.mjs): `readDir()` (115) → `rewriteImports()` (14) → `minify()` (154), server at the end | §3.2–3.3: the pseudo-bundle (files wrapped as an array of functions, ESM→CJS), then swc. Worker: [aletheia-preprocessor.worker.mjs](aletheia-code/scripts/identification/aletheia-preprocessor.worker.mjs); HTTP: [bun-serve.mjs](aletheia-code/scripts/bun-serve.mjs). |
| 4 | [dolospy/dolospy/__main__.py](aletheia-code/dolospy/dolospy/__main__.py) `__preindexer` (40) and `dolospy/src/*.cpp` | Index building: asks the preprocessor for each version, tokenizes (tree-sitter), winnows (k=27, w=15), writes `<pkg>.index.json`. |
| 5 | [scripts/generate_bundles.py](aletheia-code/scripts/generate_bundles.py) | §4.1 lab bundles: one package per bundle, built with pnpm + webpack, with source maps. |
| 6 | [identification/identify_bundler.mjs](aletheia-code/scripts/identification/identify_bundler.mjs), [identify_compartments.mjs](aletheia-code/scripts/identification/identify_compartments.mjs) | §4: which bundler made a bundle; splitting it into per-package compartments. |
| 7 | [identification/identify.mjs](aletheia-code/scripts/identification/identify.mjs): `fetchPnpmVersions` (64), `fetchNpmLibraries` (89), endpoints (from 145) | §4.2.2 ground truth from the source map; the analysis server. Note: it reads only the old Dolos-JS index format, so it cannot read dolospy indexes (CODE_MAP item 1). |
| 8 | [evaluation/common.py](aletheia-code/evaluation/common.py) `metric`, [evaluation/real-aletheia.ipynb](aletheia-code/evaluation/real-aletheia.ipynb) `real_version_detection()` | The score (`covered / leftTotal`) and the evaluation (major/minor/patch errors, ties count as correct). |

Not used by the pipeline: `aletheia_speed_eval*.py` (call an endpoint that was removed), `pack_bundles.py`, `analyze_bundle_dataset.py`,
`vulnerability-database.py` (no database available), the other notebooks (RQ1/RQ3 figures).

## Step 2: the pipeline that runs it (`pipeline/`)

Start at the command line and follow one run.

| # | Read | Origin | Role |
|---|---|---|---|
| 1 | [pipeline/README.md](pipeline/README.md) | OURS | How to run; table of original vs glue vs extension. |
| 2 | [pipeline/run.py](pipeline/run.py) `main()` (102), `cmd_verify` (62) | OURS | All commands; `verify` checks the originals are unchanged. |
| 3 | [aletheia_pipeline/config.py](pipeline/aletheia_pipeline/config.py) | OURS | Every setting and folder. |
| 4 | [aletheia_pipeline/runner.py](pipeline/aletheia_pipeline/runner.py) `run_batch` (76), `run_stream` (166), `_detect_bundle` (59) | OURS | Order of the steps; batch vs one-bundle-at-a-time. |
| 5 | [aletheia_pipeline/steps.py](pipeline/aletheia_pipeline/steps.py) | OURS (glue) calling ORIGINAL | `bundle_packages` (99) → runs ORIGINAL `generate_bundles.py`; `extract_deps` (172); `ensure_index` (299) → ORIGINAL `npm_mirror.py` + preprocessor + dolospy preindexer; `compartments` (444); `queries` (454); `write_fingerprints` (477). |
| 6 | [js/extract_deps.mjs](pipeline/js/extract_deps.mjs) | COPIED (the two functions) + OURS (3 lines around) | Ground truth from the source map, exactly as `identify.mjs`. |
| 7 | [js/compartments.mjs](pipeline/js/compartments.mjs) | OURS calling ORIGINAL | Imports the original bundler/compartment functions, same dispatch as `identify.mjs`. |
| 8 | [js/run-preprocessor.mjs](pipeline/js/run-preprocessor.mjs), [js/alias-loader.mjs](pipeline/js/alias-loader.mjs) | OURS (no effect on output) | Start the ORIGINAL preprocessor under its old name; redirect two imports. |
| 9 | [js/alias-hook.mjs](pipeline/js/alias-hook.mjs) | OURS (**changes results**) | Defines the `wrapJson` the original calls but never defines. Off: `define_wrapjson: false`. |
| 10 | [aletheia_pipeline/detect.py](pipeline/aletheia_pipeline/detect.py) `detect()` (57), `best_versions()` (46) | **OURS (reproduces the server step the published drivers call; that server version is not published)** | Matches each query against the ORIGINAL dolospy index; score = the notebook metric; output in the format the notebook reads. |
| 11 | [aletheia_pipeline/evaluate.py](pipeline/aletheia_pipeline/evaluate.py) `_load_original_functions` (31), `_summarise` (72) | ORIGINAL functions (read from the notebook at runtime) + OURS summary | The scores you see. |
| 12 | [js/transpile.mjs](pipeline/js/transpile.mjs) | OURS calling ORIGINAL `minify()` | Optional (off): transpile the query as the paper says. |

## Step 3: extensions to the pipeline (OURS, not Aletheia)

| Read | Calls original? | Role |
|---|---|---|
| [aletheia_pipeline/download.py](pipeline/aletheia_pipeline/download.py) | ADAPTED unpacking from `npm_mirror.py` | Resumable, repairable mirror (the original skips versions silently). |
| [aletheia_pipeline/reindex.py](pipeline/aletheia_pipeline/reindex.py) | ORIGINAL preprocessor + dolospy `Index` | Completes the index with missing versions (the completed index, 33,855 versions). |
| [js/bun-serve-capture.mjs](pipeline/js/bun-serve-capture.mjs), [pseudobundles/rebuild.py](pipeline/pseudobundles/rebuild.py) | wraps ORIGINAL `bun-serve.mjs`; ADAPTED unpacking | Saves / rebuilds every pseudo-bundle (responses unchanged). |
| [aletheia_pipeline/units.py](pipeline/aletheia_pipeline/units.py), [js/extract_units_aletheia.mjs](pipeline/js/extract_units_aletheia.mjs), [js/extract_bundle_units.mjs](pipeline/js/extract_bundle_units.mjs), [js/minify_units.mjs](pipeline/js/minify_units.mjs) | ORIGINAL `fileSelector()`, `parseLoose`, `minify()` | Units (functions, objects, …) for the embeddings. |
| [ui/app.py](pipeline/ui/app.py), [aletheia_pipeline/projects.py](pipeline/aletheia_pipeline/projects.py) | no | The Streamlit app and projects. |

## Step 4: the embedding method (`embeddings/`, all OURS)

| # | Read | Role |
|---|---|---|
| 1 | [embeddings/README.md](embeddings/README.md) | Overview and HPC usage. |
| 2 | [embed.py](embeddings/embed.py) `cmd_run` (116), `process_archive` (171) | Embeds unit texts on Marvin (jina-code-0.5b), with a shared vector cache. |
| 3 | [match.py](embeddings/match.py) `build_index` (145) | The flat exact vector index (`emb.npy`, `rows.npz`, `meta.json`). |
| 4 | [simcache.py](embeddings/simcache.py) `package_sims` (60) | Per bundle: best similarity of each unit to each version (the cache all matching uses). |
| 5 | [simcache_grid.py](embeddings/simcache_grid.py) `detect` (71) | The matching methods: weight, intersection, anchor, relaxed ties. |
| 6 | [lineage.py](embeddings/lineage.py) | Function lineages (an edit is not a new birth). |
| 7 | [eval_aletheia.py](embeddings/eval_aletheia.py) | Scores the embeddings with ORIGINAL `real_version_detection()`; `--matched` (same version database as Aletheia), `--behind`, `--relax-aletheia`. |

## Following one bundle by hand

```bash
python pipeline/run.py verify --config projects/top-50/config.yaml          # originals unchanged?
ls projects/top-50/work-complete/bundles/<bundle-id>/                        # bundle.js, .map, meta.json (ground truth), results
zcat projects/top-50/work/pseudobundles-complete/react/18.3.1.js.gz | head   # a pseudo-bundle as fingerprinted
```

Then read `meta.json` (step 2.6), `result.no-compartments.json` (step 2.10) and `results/metrics.json` (step 2.11).
