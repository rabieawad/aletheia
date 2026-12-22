# Aletheia (the baseline)

**Folder layout at a glance:** [`FOLDER_LAYOUT.pdf`](FOLDER_LAYOUT.pdf) (one page, a picture of the folders).

**Idea.** Aletheia (Swierzy et al.) fingerprints code. For every version of every package it takes the package's main
files, merges them into one *pseudo-bundle*, and stores a winnowing fingerprint of its tokens (k = 27, w = 15). A
bundle is fingerprinted the same way, and the versions sharing the most fingerprints with it are the answer.

**Two modes.** *No compartments*: the whole bundle is one query. *Compartments*: the bundle is first split into its
modules, and each module is a query.

**Result** (patch correct, no compartments): real websites 74.2 %, top-50 lab bundles 69.8 %. With compartments,
top-50: 82.6 %.

## Folders

| Folder | What | Read first |
|---|---|---|
| `aletheia-original-code/` | **the authors' code, never modified** (`run-aletheia/check_original_unchanged.py` checks every file against `run-aletheia/original-files.sha256`) | `USAGE.md` |
| `run-aletheia/` | our scripts to run that code step by step: index, detect, evaluate | [`run-aletheia/README.md`](run-aletheia/README.md) |
| `configs/<dataset>/` | the settings of each run (paths, `k`, `w`, modes): pass one with `--config` to rerun | [`configs/README.md`](configs/README.md) |
| `indexes/<dataset>/fingerprints/` | the fingerprints of every package version (`<pkg>.index.json`) | [`indexes/README.md`](indexes/README.md) |
| `runs/<run>/` | one run per dataset: `detections/<bundle>/` (answers per bundle), `results/` (scores) | |

Runs: `top-50` (lab bundles), `top-50-<variant>` (the same bundles built with 7 other bundler settings), `debun`
(real websites). Each run has its config in [`configs/`](configs/README.md).

## Running

**0. Check.** The authors' code is unchanged, and Node, pnpm and dolospy are installed.

```bash
python detection-methods/aletheia/run-aletheia/check_original_unchanged.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

**1. Index.** Fingerprints every downloaded version of every package the bundles contain (download first: `dataset-constructor/top-packages/download_versions.py`).

```bash
python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml \
    --from-bundles
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--from-bundles` | index every package the bundles contain |

**2. Detect.** Matches every bundle against the fingerprints, with and without compartments.

```bash
python detection-methods/aletheia/run-aletheia/detect.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

**3. Evaluate.** Scores the answers with the authors' own `real_version_detection()` and prints the table.

```bash
python detection-methods/aletheia/run-aletheia/evaluate.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

Aletheia scores itself with its own evaluation code (`run-aletheia/evaluate.py` runs `real_version_detection()` from the
authors' notebook). The other methods use a verbatim copy of it, so all are scored the same way.

Aletheia's answers are also copied into each other method's `indexes/<dataset>/aletheia-detections/`, so that
every method is compared with Aletheia on the same bundles (`python detection-methods/sync_match_and_score.py` does this).
