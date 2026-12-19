# Configs

One Aletheia config per dataset, for the tools in `detection-methods/aletheia/tools/` (`index.py`, `detect.py`, `evaluate.py`,
`verify.py`) and the dataset builders that take `--config`. Paths in a config are relative to the config file.

| Config | Run |
|---|---|
| `top-50/aletheia.yaml` | top-50 lab bundles, index with all 33,855 versions: the standard. Bundles from `dataset/`, index from `detection-methods/aletheia/indexes/`, output to `detection-methods/aletheia/runs/top-50/` |
| `top-50/aletheia-<variant>.yaml` | the 7 bundler variants (`esbuild-min`, ..., `webpack-orig`): bundles from `dataset/top-50/bundler-variants/<variant>/` (flat: `<id>.js`, `.js.map`, `.meta.json`), same index, output to `detection-methods/aletheia/runs/top-50-<variant>/` |
| `top-50/aletheia-first-run.yaml` | the first top-50 run (`-lowmem`: fewer workers) |
| `top-50/packages.txt` | the 50 packages that were bundled |
| `debun/aletheia.yaml` | DEBUN, the 25 npm packages. The other DEBUN variants are made from it by `dataset-constructor/debun/` with `Config.with_work_dir()` |

`top-50/aletheia-first-run*.yaml` and `debun/aletheia.yaml` still write into `results/` (the superseded first run; the DEBUN
dataset construction in `dataset-constructor/debun/`): they are not method runs.

```bash
python detection-methods/aletheia/tools/detect.py   --config configs/top-50/aletheia.yaml
python detection-methods/aletheia/tools/evaluate.py --config configs/top-50/aletheia.yaml
```
