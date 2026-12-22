# Dataset constructor

**Folder layout at a glance:** [`FOLDER_LAYOUT.pdf`](FOLDER_LAYOUT.pdf) (one page, a picture of the folders).

All the code that **builds datasets**. The data it builds is in [`dataset/`](../dataset/README.md). Running Aletheia
on a dataset (index, detect, evaluate) is in [`detection-methods/aletheia/run-aletheia/`](../detection-methods/aletheia/run-aletheia/README.md).

Run everything from the repository root with the project's Python (`.venv/bin/python`) and Node
(`export PATH=$PWD/.deps/node/bin:$PATH`). Most tools take the same `--config` as the Aletheia tools.

| Folder | What it builds | Output in `dataset/` |
|---|---|---|
| `top-packages/` | the lab setting: list of top npm packages, one webpack bundle per package (original `generate_bundles.py`), ground truth from the source map, downloads of every version | `top-50/bundles-bundler-variants/original-aletheia-lab-settings/` |
| `units/` | units (functions, objects, arrays, regexes, classes, exports) of package versions and of bundles, minified copies | `top-50/units/`, `debun/units/` |
| `bundler-variants/` | the same top-50 packages bundled with other bundlers and settings (webpack, rollup, esbuild; minified or not) | `top-50/bundles-bundler-variants/<variant>/` |
| `jsnorm/` | JSNorm datasets: the normaliser (copy) and normalised units | `top-50/jsnorm/`, `debun/jsnorm/` |
| `contrastive/` | pairs for contrastive fine-tuning of the embedding model; JSNorm archives for Marvin | `contrastive-training/` |
| `debun/` | the DEBUN real-website dataset adapted to version detection: download, ground truth, version sources, file selection, units | `debun/` |

## top-packages/

The earlier, larger versions of the three scripts below are in `top-packages/archive/` (`*__archive.py`); the downloader there is still used by `units.py` and `debun/dependency-downloader/download_npm.py`.

**1. List the top packages.** Fetches jsDelivr's ranking of the most used npm packages and pins each one to its latest version.

```bash
python dataset-constructor/top-packages/top_packages.py \
    --out DIR \
    --top 600
```

| Flag | Meaning |
|---|---|
| `--out DIR` | folder for `candidates.json` (rank, name, hits, version) and `packages.txt` (`name@version`, plain x.y.z versions only: the next step's input) |
| `--top 600` | how many packages to take from the ranking |
| `--period month` | optional: time window of the ranking (day, week, month, quarter, year); default month |

Rerun with a larger `--top`: packages already in `candidates.json` keep their version.

**2. Build the lab bundles.** One webpack bundle per package, built by the authors' own `generate_bundles.py` (an unchanged copy in `top-packages/`), plus its ground truth (`meta.json`: which packages and versions are inside), read from the bundle's source map.

```bash
export PATH=$PWD/.deps/node/bin:$PATH
python dataset-constructor/top-packages/make_bundles.py \
    detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Argument | Meaning |
|---|---|
| the config | the Aletheia config of the dataset: `input_path` is the package list (`name@x.y.z` per line), `bundles_path` the output folder |

Packages already bundled are skipped, so it can be rerun. How it wraps the original: [`top-packages/HOW_BUNDLING_WORKS.md`](top-packages/HOW_BUNDLING_WORKS.md). The older, larger version (`archive/make_bundle__archive.py`) is kept for the bundler-variant experiments.

**3. Download every version the bundles need.** Downloads every version of every package in the bundles into one folder (the *mirror*), checks each download and retries what fails.

```bash
export PATH=$PWD/.deps/node/bin:$PATH
python dataset-constructor/top-packages/download_versions.py \
    detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Argument | Meaning |
|---|---|
| the config | the Aletheia config of the dataset: `bundles_path` (which packages: the bundles' ground truth and compartment packages), `download_dir` (output: `<download_dir>/mirror/<pkg>@<version>/`) |

Every plain x.y.z version of each package; 8 downloads at a time, retried when the registry is busy, checked against the registry's hash, unpacked as the authors' `npm_mirror.py` does. Versions already there are skipped; failures go to `<download_dir>/missing.txt` and a rerun tries them again. The older, larger version with reports and repair (`archive/download__archive.py`) is kept: `units.py` and `debun/dependency-downloader/download_npm.py` use its downloader.

**4. Extract the package units.** The units (functions, objects, arrays, regexes, classes, export lists) of every indexed version of every package.

```bash
python dataset-constructor/units/units.py packages \
    --config C \
    --units-files aletheia \
    --mirror DIR
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--units-files aletheia` | which files of a version: `aletheia` = Aletheia's file selector called again; `preprocessor` = exactly the files recorded while indexing; `readable` = the `src/`, `lib/`, `esm/` folders |
| `--mirror DIR` | read the versions from this downloaded folder; nothing is downloaded |
| `--packages a,b` | optional: only these packages |
| `--force` | optional: extract again what already exists |
| `--no-minify` | optional: do not write the minified copies right away |
| `--mode download` | optional, without `--mirror`: `download` keeps the downloads, `stream` deletes them after each batch, `original` uses Aletheia's own downloader |

**5. Extract the bundle units.** Every unit of every bundle, each with the package and version it came from (from the source map).

```bash
python dataset-constructor/units/units.py bundles \
    --config C \
    --units-files aletheia
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--units-files aletheia` | as in step 4 |
| `--bundles id1,id2` | optional: only these bundles |

**6. Minified copies.** Minified copies of the package and bundle units, with Aletheia's own swc settings (what gets embedded).

```bash
python dataset-constructor/units/units.py minify \
    --config C
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--force` | optional: minify again what already exists |

**Side study, archived: units of all files.** The units of ALL JavaScript files of each version, not only the files Aletheia chooses (`archive/`, not used by the reported results).

```bash
node dataset-constructor/units/archive/extract_all_files__archive.mjs \
    --mirror DIR \
    --out DIR \
    --packages p.json \
    --versions v.json
```

| Flag | Meaning |
|---|---|
| `--mirror DIR` | the downloaded versions |
| `--out DIR` | where the unit files go |
| `--packages p.json` | a JSON list of packages |
| `--versions v.json` | a JSON object: package -> list of versions |

Output (`<work>/dataset/before-min/` and `after-min/`, each with `packages/` and `bundles/`):

- `packages/<pkg>.units.jsonl`: one line per **unique** unit of the package, with every version and file it occurs
  in. `id` = kind letter (`f` function, `o` object, `a` array, `r` regex, `c` class outline, `e` exports) + 20 hex
  of sha256(text). Comments and indentation are removed and the package's own version string becomes `"⟨version⟩"`.
- `bundles/<id>.bundle.jsonl`: every unit of the bundle, in file order, with its source (package, version, file,
  line) from the source map. `<id>.originals.jsonl`: the same unit in the source file the bundler read.
  `original.inPackageVersion` says whether that text is also in the package units of that version, so it depends on
  the package units present when the bundle units were extracted.
- Which files of a version: `--units-files preprocessor` (the files Aletheia's preprocessor recorded while
  indexing, checked by sha256: units and fingerprints cover the same bytes), `aletheia` (the ORIGINAL
  `fileSelector()` called again; used for top-50, indexed before recording existed), or `readable` (`src/`,
  `lib/`, ...).
- `--mode` where the package files come from when there is no `--mirror`: `download` (archive/download__archive.py, kept),
  `stream` (a batch at a time, deleted after), `original` (Aletheia's own `npm_mirror.py`).
- Minified copies use the same swc settings as Aletheia's index (`minify_units.mjs`).
- Tests: `node --test dataset-constructor/units/test/*.test.mjs` (`ALETHEIA_NET_TESTS=1`: every package with a saved
  pseudo-bundle, rebuilt byte for byte).
- `units/archive/`: the earlier, longer versions of the five scripts (`*__archive.*`). The current ones give the same
  output (tested 22 December 2026, see `units/archive/README.md`).

## bundler-variants/

**Build the bundler variants.** Rebuilds every top-50 lab bundle's package with other bundlers and settings.

```bash
python dataset-constructor/bundler-variants/build_all.py \
    --jobs 4
```

| Flag | Meaning |
|---|---|
| `--jobs 4` | bundles built at the same time (default 4) |
| `--variants a,b` | optional: which variants; default all: `webpack-orig`, `webpack-hoist`, `webpack-nomin`, `rollup-min`, `rollup-nomin`, `esbuild-min`, `esbuild-nomin`, `webpack-aggressive` |
| `--only id,id` | optional: only these bundles (their folder names) |

Rebuilds each top-50 lab bundle's package with `tools/build.mjs` (its own `node_modules`; run `pnpm install` in
`run-aletheia/` once). Writes `dataset/top-50/bundles-bundler-variants/<variant>/`; scratch in `work/top-50-bundlers-tmp/`.

## jsnorm/

- `jsnorm.mjs`: the normaliser, a byte-identical copy of `detection-methods/jsnorm/run-jsnorm/jsnorm.mjs`, so this
  folder runs on its own (`detection-methods/sync_match_and_score.py --check` verifies they match).
- `jsnorm_dataset.py`: normalised package and bundle units -> a JSNorm dataset folder.
- `archive/`: `jsnorm_dedup__archive.py`, `dedup_check__archive.py`, a side experiment that collapses / measures units that become identical after normalisation (not used by the reported results).
- `bundler_variants.sh`: swc, JSNorm, dataset and Marvin archive for every bundler variant.

The matching (similarity cache, version choice, scoring) is the JSNorm method, in `detection-methods/jsnorm/`.

## contrastive/

`build_dataset.py --out DIR [--cap N]`: positive and negative unit pairs for fine-tuning the embedding model
(`detection-methods/embeddings/hpc-code/contrastive/train.py`).

`pack_jsnorm_dataset.py DATASET OUT [PREFIX]`: a JSNorm dataset folder -> archives of normalised units for Marvin
(embedding and fine-tuning on JSNorm text).

## debun/

The DEBUN dataset (Zenodo record 16992345) turned into a version-detection dataset. In order:

| Step | Script |
|---|---|
| download DEBUN-Data | `download_zenodo.sh` |
| per-site ground truth | `bundles-from-websites-extraction/extract_ground_truth.py` |
| the same, but every row exactly as DEBUN recorded it, kept only if its version is major.minor.patch (no manual corrections, no evidence filter); prints how it differs from the clean one | `bundles-from-websites-extraction/extract_full_versions.py` -> `ground-truth-full-versions.csv` |
| the files the ground truth names, split by Aletheia's bundler detector (`dataset/debun/bundles-from-websites/`), and the check that each row's evidence is in its file | `bundles-from-websites-extraction/ground_truth_files.py` (+ `identify_bundlers.mjs`), `bundles-from-websites-extraction/check_evidence.py` |
| where each library version can be found (npm, CDN, GitHub) and why | `dependency-downloader/`: `version_sources.py`, `plan_downloads.py`, `provenance.py` -> `provenance.csv` |
| download the npm packages (every version) | `dependency-downloader/download_npm.py` (then index them: `detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py`) |
| versions not on npm | `dependency-downloader/`: `download_cdn.py`, `download_github.py`, `bridge/select_*.py` (select their files; then index them: `index-builders/index_debun_custom.py`) |
| file picks made by the agent (Claude) per version, and the units and Marvin upload of that database | `agentic-indexing/` |
| package units: the functions of every version, all sources together (other kinds: an experiment) | `units-builder/unify_units.py`, `units-builder/unify_units_otherkinds.py` |

The earlier, longer versions of the three `bundles-from-websites-extraction/` scripts are in its `archive/` (`*__archive.py`); the new ones give byte-identical outputs (both CSVs of the ground truth, every `bundle.js` / `meta.json` / `bundlers.json`, and `evidence-check.csv`).
