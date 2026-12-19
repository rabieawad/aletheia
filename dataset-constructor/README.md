# Dataset constructor

All the code that **builds datasets**. The data it builds is in [`dataset/`](../dataset/README.md). Running Aletheia
on a dataset (index, detect, evaluate) is in [`detection-methods/aletheia/tools/`](../detection-methods/aletheia/tools/README.md).

Run everything from the repository root with the project's Python (`.venv/bin/python`) and Node
(`export PATH=$PWD/.deps/node/bin:$PATH`). Most tools take the same `--config` as the Aletheia tools.

| Folder | What it builds | Output in `dataset/` |
|---|---|---|
| `top-packages/` | the lab setting: list of top npm packages, one webpack bundle per package (original `generate_bundles.py`), ground truth from the source map, downloads of every version | `top-50/bundler-variants/original-aletheia-lab-settings/` |
| `units/` | units (functions, objects, arrays, regexes, classes, exports) of package versions and of bundles, minified copies | `top-50/units/`, `top-50/units-allfiles/`, `debun/units/` |
| `bundler-variants/` | the same top-50 packages bundled with other bundlers and settings (webpack, rollup, esbuild; minified or not) | `top-50/bundler-variants/<variant>/` |
| `jsnorm/` | JSNorm datasets: normalised units, de-duplication, packing for Marvin | `top-50/jsnorm/`, `debun/jsnorm/`, `debun/jsnorm-dedup/` |
| `contrastive/` | pairs for contrastive fine-tuning of the embedding model | `contrastive-training/` |
| `debun/` | the DEBUN real-website dataset adapted to version detection: download, ground truth, version sources, file selection, units | `debun/` |

## top-packages/

```bash
python dataset-constructor/top-packages/top_packages.py --out DIR --top 600 --range 1-50     # jsDelivr ranking -> DIR/packages.txt
python dataset-constructor/top-packages/bundle.py --config C          # packages.txt -> <work>/bundles/<id>/ (bundle.js, .map, meta.json)
python dataset-constructor/top-packages/bundle.py --config C --deps-only   # only (re)write the ground truth
python dataset-constructor/top-packages/download.py --config C       # every indexed version -> <download_dir>/mirror/<pkg>@<version>/
```

- `bundle.py` runs the ORIGINAL `generate_bundles.py` (webpack pinned to `webpack_version`, via the `bin/pnpm` shim)
  for `input_type: packages`, or copies existing `*.js` + `.map` for `input_type: bundles`. The ground truth is
  read from the source map by `extract_deps.mjs` (a verbatim copy of `identify.mjs`'s two functions, checked by
  `detection-methods/aletheia/tools/verify.py`).
- `download.py` downloads the same files as Aletheia's `npm_mirror.py` (names ending in `js`/`json`, `package/`
  stripped), but resumably: checked against npm's hashes, retried, every attempt in `state.jsonl`, what is missing
  in `missing.txt` and `report.md`, `--repair local|online` to fix damaged folders. `--all-versions`: every plain
  version npm has, not only the indexed ones. The original drops versions silently (727 of 32,930 in one run).
  Give the mirror to `detection-methods/aletheia/tools/index.py --mirror` to index without downloading again.
- Tests: `cd dataset-constructor/top-packages && python -m unittest discover -s tests`
  (`ALETHEIA_NET_TESTS=1`: also a real download compared with `npm_mirror.py`).

## units/

```bash
python dataset-constructor/units/units.py packages --config C --units-files aletheia [--mirror DIR]   # package units
python dataset-constructor/units/units.py bundles  --config C --units-files aletheia                  # bundle units
python dataset-constructor/units/units.py minify   --config C                                         # minified copies
node dataset-constructor/units/extract_all_files.mjs --mirror DIR --out DIR --packages p.json --versions v.json   # every .js file
```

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
- `--mode` where the package files come from when there is no `--mirror`: `download` (download.py, kept),
  `stream` (a batch at a time, deleted after), `original` (Aletheia's own `npm_mirror.py`).
- Minified copies use the same swc settings as Aletheia's index (`minify_units.mjs`).
- Tests: `node --test dataset-constructor/units/test/*.test.mjs` (`ALETHEIA_NET_TESTS=1`: every package with a saved
  pseudo-bundle, rebuilt byte for byte).

## bundler-variants/

```bash
python dataset-constructor/bundler-variants/build_all.py [--jobs 4] [--variants a,b] [--only id,id]
```
Rebuilds each top-50 lab bundle's package with `tools/build.mjs` (its own `node_modules`; run `pnpm install` in
`tools/` once). Writes `dataset/top-50/bundler-variants/<variant>/`; scratch in `work/top-50-bundlers-tmp/`.

## jsnorm/

- `jsnorm_dataset.py`: normalised package and bundle units -> a JSNorm dataset folder.
- `jsnorm_dedup.py`, `dedup_check.py`: collapse / measure units that become identical after normalisation.
- `pack_jsnorm_dataset.py DATASET OUT NAME`: compact archive for Marvin.
- `bundler_variants.sh`: the above for every bundler variant.

The normaliser itself (`jsnorm.mjs`) and the similarity cache are the JSNorm method, in `detection-methods/jsnorm/`.

## contrastive/

`build_dataset.py --out DIR [--cap N]`: positive and negative unit pairs for fine-tuning the embedding model
(`detection-methods/embed-detect/contrastive/train.py`).

## debun/

The DEBUN dataset (Zenodo record 16992345) turned into a version-detection dataset. In order:

| Step | Script |
|---|---|
| download DEBUN-Data | `download_zenodo.sh` |
| per-site ground truth | `extract_ground_truth.py` |
| where each library version can be found (npm, CDN, GitHub) and why | `version_sources.py`, `plan_downloads.py`, `provenance.py` -> `provenance.csv` |
| index the npm packages (download, Aletheia index, units) | `index_npm.py` |
| versions not on npm | `download_cdn.py`, `download_github.py`, `bridge/` (select files, index them) |
| file selection that keeps the most candidates | `selector_max/` |
| hand-checked picks | `hand/` |
| units of the crawled site files | `detect_sites.py`, `unify_units.py`, `unify_units_otherkinds.py` |
| inputs for Marvin | `prepare_marvin.py` |
