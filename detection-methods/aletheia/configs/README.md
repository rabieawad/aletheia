# Configs

One Aletheia config per dataset, for the tools in `detection-methods/aletheia/run-aletheia/` (`index_top50.py`, `detect.py`, `evaluate.py`,
`check_original_unchanged.py`) and the dataset builders that take `--config`. Paths in a config are relative to the config file.

| Config | Run |
|---|---|
| `top-50/aletheia.yaml` | top-50 lab bundles, index with all 33,855 versions: the standard. Bundles from `dataset/`, index from `detection-methods/aletheia/indexes/`, output to `detection-methods/aletheia/runs/top-50/` |
| `top-50/aletheia-<variant>.yaml` | the 7 bundler variants (`esbuild-min`, ..., `webpack-orig`): bundles from `dataset/top-50/bundles-bundler-variants/<variant>/` (flat: `<id>.js`, `.js.map`, `.meta.json`), same index, output to `detection-methods/aletheia/runs/top-50-<variant>/` |
| `top-50/packages.txt` | the 50 packages that were bundled |
| `debun/aletheia.yaml` | DEBUN, the 25 npm packages. The other DEBUN variants are made from it by `dataset-constructor/debun/` with `Config.with_work_dir()` |

`debun/aletheia.yaml` reads the merged DEBUN index from `detection-methods/aletheia/indexes/debun/fingerprints/index/` and
writes to `detection-methods/aletheia/runs/debun/`. The DEBUN dataset scripts in `dataset-constructor/debun/` also read it.

**Detect.** Matches every bundle of the config's dataset against the fingerprint index.

```bash
python detection-methods/aletheia/run-aletheia/detect.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config FILE` | one of the configs in this folder; e.g. `top-50/aletheia-esbuild-min.yaml` runs the esbuild variant |

**Evaluate.** Scores the answers with the authors' own code.

```bash
python detection-methods/aletheia/run-aletheia/evaluate.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config FILE` | the same config as for detect |

