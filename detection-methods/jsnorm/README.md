# JSNorm approach

Version detection by normalised text: each unit (function, object, ...) is normalised, then compared as a set of token 3-grams (Dice).

| File | Role |
|---|---|
| `jsnorm.mjs` | The normaliser: locals -> `v0...`, inner bodies folded, `===` -> `==`, canonical literals (reads/writes JSON lines) |
| `textcache.py` | Builds the similarity cache (same format as `detection-methods/embed-detect/shared/simcache.py`): 3-gram Dice of each bundle unit to each version |
| `jsnorm_dataset.py`, `jsnorm_dedup.py` | Normalised unit datasets; collapse units that become identical after normalisation |
| `jsnorm_pack.py`, `pack_jsnorm_dataset.py` | Compact lossless storage of normalised datasets |

Uses `detection-methods/embed-detect/shared/match.py` and `detection-methods/embed-detect/shared/simcache.py` (unit index, cache format); scored with `detection-methods/jsnorm/shared/eval_aletheia.py`.

```bash
.venv/bin/python detection-methods/jsnorm/textcache.py --emb-root <embed run> --out <project folder> --bundle-units <bundle units> --jobs 3
.venv/bin/python detection-methods/jsnorm/shared/eval_aletheia.py --root <project folder> --aletheia <aletheia bundles> --pkg-prefix units --matched --tau 0.8
```
Example run: `projects/debun/jsnorm-exp/run.sh`. Note: candidate sampling uses Python's per-process `hash()`, so a rebuild can differ in a few
low similarities (0.001 % of cells, none at or above 0.8); the scores are unchanged.
