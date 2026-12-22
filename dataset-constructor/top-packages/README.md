# dataset-constructor/top-packages

Builds the **lab setting** (top-50): a list of popular npm packages, one webpack bundle per package with its ground
truth, and every version of every package those bundles contain. Run the steps in order.

| Step | File | What it does | Output |
|---|---|---|---|
| 1 | `top_packages.py` | the most used npm packages on jsDelivr, each pinned to its latest version | `candidates.json`, `packages.txt` (`name@version` per line) |
| 2 | `make_bundles.py` | one bundle per package, built by the authors' own `generate_bundles.py` | `<bundles>/<pkg>@<version>/bundle.js`, `bundle.js.map`, `meta.json` (ground truth) |
| 3 | `download_versions.py` | every version of every package the bundles contain, laid out as Aletheia's `npm_mirror.py` does | `<download_dir>/mirror/<pkg>@<version>/` |

Helpers:

| File | What it is |
|---|---|
| `generate_bundles.py` | the authors' original bundling script, an unchanged copy |
| `extract_deps.mjs` | reads a source map and prints the packages in it (word-for-word copies of the authors' functions) |
| `bin/pnpm` | pins webpack to 5.99.5; every other pnpm call passes through |
| `HOW_BUNDLING_WORKS.md` / `.pdf` | how `make_bundles.py` wraps the original code |
| `archive/` | earlier, longer versions; `download__archive.py` is still used by `units.py` and DEBUN's `download_npm.py` |
| `tests/` | tests of the archived downloader |

```bash
export PATH=$PWD/.deps/node/bin:$PATH
python dataset-constructor/top-packages/top_packages.py --out DIR --top 600
python dataset-constructor/top-packages/make_bundles.py detection-methods/aletheia/configs/top-50/aletheia.yaml
python dataset-constructor/top-packages/download_versions.py detection-methods/aletheia/configs/top-50/aletheia.yaml
```

Inputs and outputs come from the Aletheia config (`input_path`, `bundles_path`, `download_dir`). Every step skips
what is already done, so it can be rerun.
