# Shared code (copy)

The code every similarity method needs, copied into the method so that the method folder runs on its own.
**The master is `detection-methods/shared/`; do not edit a copy.** Edit the master, then run
`python detection-methods/sync_shared.py` (copies it everywhere; `--check` only checks).

| File | What |
|---|---|
| `match.py` | the unit index: package units per kind, bundle units (from embed-detect) |
| `simcache.py` | the similarity cache: per bundle unit, its best similarity to each package version (from embed-detect) |
| `simcache_grid.py` | `detect()`: choose the versions from a similarity cache (intersection, weight, birth bound) |
| `lineage.py` | function lineages (an edited function is not a new birth) |
| `eval_aletheia.py` | scores a method against Aletheia on the matched database, with Aletheia's own metric |
| `aletheia_score.py` | Aletheia's scoring: verbatim copies of the functions in Aletheia's `evaluate.py` / `detect.py` |
| `aletheia-eval/` | the authors' `real-aletheia.ipynb` and `common.py`, byte-identical copies (never modified) |
