# dataset-constructor/jsnorm

Builds the JSNorm datasets: every function of the packages and the bundles, written in one canonical form, so the same
function minified by different tools gives the same text. Input: the units of `dataset-constructor/units/`
(`dataset/<name>/units/after-min/`, one file per package across all its versions, one file per bundle).

| File | What it does | Input | Output |
|---|---|---|---|
| `jsnorm.mjs` | the normaliser: local names to `v0, v1, …`, nested functions to `{}`, one way to write literals and operators, tokens joined by spaces | JSON lines `{"id", "text"}` | JSON lines `{"id", "norm", "ntok"}` |
| `jsnorm_dataset.py` | keeps the functions with at least 20 tokens; on the package side, merges identical texts into one entry with all their versions | units and their normalised texts, the per-function ground truth | `dataset/<name>/jsnorm/dataset/` (`packages/`, `bundles/`, `packages.json`, `bundles.json`) |
| `bundler_variants.sh` | the whole chain (swc minify, `jsnorm.mjs`, `jsnorm_dataset.py`, packing) for the 7 bundler builds of the top-50 bundles | the variants' bundle units | `dataset/top-50/jsnorm/bundlers/<variant>/`, one Marvin archive each |
| `archive/` | a side experiment (deduplication and its check); not used by the results | | |

`jsnorm.mjs` is a byte-identical copy of `detection-methods/jsnorm/run-jsnorm/jsnorm.mjs`, so this folder runs on
its own; `python detection-methods/sync_match_and_score.py --check` verifies they match. The packing for Marvin
(`pack_jsnorm_dataset.py`) is in `../contrastive/`.

```bash
node dataset-constructor/jsnorm/jsnorm.mjs < units.jsonl > norm.jsonl
python dataset-constructor/jsnorm/jsnorm_dataset.py --help
bash dataset-constructor/jsnorm/bundler_variants.sh
```

The reported JSNorm results do not read these files: `detection-methods/jsnorm/run-jsnorm/detect.py` normalises the
units itself. These datasets are the same functions as standalone files, for the Marvin runs and for inspection.
