# Index builders (step 1)

Build Aletheia's fingerprint indexes with the authors' code (preprocessor + dolospy, unchanged). Index only: the
package versions are downloaded before, by `dataset-constructor/`; units are extracted after, also by `dataset-constructor/`.

| Script | Builds |
|---|---|
| `index_top50.py` | the top-50 index (also used by the 7 bundler variants); works with any config: `--from-bundles`, `--packages`, `--mirror DIR` (versions already downloaded), `--complete` (add missing versions). Index only: reads the versions downloaded by `dataset-constructor/top-packages/download_versions.py` (config `mirror_dir`); never downloads |
| `index_debun_npm.py` | DEBUN, npm part: the versions downloaded by `dataset-constructor/debun/dependency-downloader/download_npm.py` -> `indexes/debun/sources/npm/` |
| `index_debun_custom.py` | DEBUN, CDN / GitHub / repaired parts: versions whose files were chosen by `dataset-constructor/debun/dependency-downloader/bridge/select_*.py` -> `indexes/debun/sources/<name>/` |

The DEBUN parts were merged per library into `indexes/debun/fingerprints/index/` (the index every DEBUN result uses);
these scripts never write that folder.

**top-50: download.** Every version of every package the top-50 bundles contain, with retries, into `dataset/top-50/dependencies-of-bundles-downloads/npm/mirror/`.

```bash
python dataset-constructor/top-packages/download_versions.py \
    detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Argument | Meaning |
|---|---|
| the config | the Aletheia config of the dataset: the bundles to read and the download folder |

**top-50: index.** Fingerprints those versions into `indexes/top-50/fingerprints/`.

```bash
python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml \
    --from-bundles
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--from-bundles` | the same packages as the download |

**DEBUN, npm part: download, then index.** Downloads the npm versions of the DEBUN libraries, then fingerprints them into `indexes/debun/sources/npm/`. No flags needed (`download_npm.py --packages a,b`: only these).

```bash
python dataset-constructor/debun/dependency-downloader/download_npm.py
python detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py
```

**DEBUN, versions not on npm.** Fingerprints versions from a CDN, GitHub, or repaired ones. First argument: the selection file (the files chosen for each version, written by `dataset-constructor/debun/dependency-downloader/bridge/select_cdn.py`, `select_github.py` or `select_repair.py`). Second: the output folder name, `indexes/debun/sources/<name>/` (`cdn`, `github`, `repair`).

```bash
python detection-methods/aletheia/run-aletheia/index-builders/index_debun_custom.py <selection.json> cdn
```

