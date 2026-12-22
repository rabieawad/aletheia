# Match and score (the steps every method shares)

Every method (code embeddings, JSNorm, DEBUN graphs) first writes a **similarity cache**: for each bundle, each of its
packages and each bundle unit, the unit's best similarity to every version of the package. From there, every method
goes through the same two steps:

- **Step 3, choose the versions** (`versions.py`): take the bundle units that match the package (similarity ≥ τ,
  functions of at least 20 tokens). Each unit's *range* is the set of versions that hold its best match. The
  versions that are in the most ranges are detected (the intersection of the ranges).
- **Step 4, score** (`eval_aletheia.py`): score the detected versions with Aletheia's own evaluation
  (`real_version_detection()` from the authors' notebook), next to Aletheia's own results, on the same instances and
  the same version database (`--matched`).

| File | What it does |
|---|---|
| `versions.py` | step 3: which units count, then intersection (or, to compare, weight / intersection+weight) |
| `eval_aletheia.py` | step 4: scores the method and Aletheia, writes `report.md`, `summary.json`, `instances.json` |
| `simcache.py` | the similarity cache of the code embeddings (built on Marvin), and `load()` for every method's cache |
| `unit_index.py` | the package unit index and the bundle units, read from the embedding run's archives |
| `aletheia_score.py` | Aletheia's scoring: verbatim copies of the functions in Aletheia's `evaluate.py` / `detect.py` (not rewritten) |
| `aletheia-eval/` | the authors' `real-aletheia.ipynb` and `common.py`, byte-identical copies (never modified) |
| `archive/` | the earlier code (with the birth bound, lineage, anchor and the open-world matcher), see `archive/README.md` |

```bash
python detection-methods/match-and-score/eval_aletheia.py --root <run folder> --aletheia <Aletheia's detections> --matched --tau 0.8
```

Defaults: functions with at least 20 tokens, intersection (the setting of the reported results). Options:
`--tokens 10,20`, `--kinds functions,all`, `--methods intersection,weight,intersection+weight` (every combination is
scored), `--pkg-prefix units` (the cache folder `match/simcache-<prefix>`), `--out-suffix -tau0.8`.
The output goes to `<run>/match/eval-aletheia-matched<suffix>/`.

Each method keeps its own copy of this folder, so that its folder runs on its own. **Edit this folder (the master),
never a copy**, then run `python detection-methods/sync_match_and_score.py`, which copies it everywhere (`--check` only
checks).
