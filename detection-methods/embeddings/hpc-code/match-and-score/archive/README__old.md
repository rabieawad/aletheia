# Match and score (the steps every method shares)

Step 3 (choose the versions from the similarities) and step 4 (score them with Aletheia's own metric), the same for
every method. Each method keeps a copy, so that its folder runs on its own.
**The master is `detection-methods/match-and-score/`; do not edit a copy.** Edit the master, then run
`python detection-methods/sync_match_and_score.py` (copies it everywhere; `--check` only checks).

| File | What |
|---|---|
| `match.py` | the unit index: package units per kind, bundle units (from embeddings) |
| `simcache.py` | the similarity cache: per bundle unit, its best similarity to each package version (from embeddings) |
| `simcache_grid.py` | `detect()`: choose the versions from a similarity cache (intersection, weight, birth bound) |
| `lineage.py` | function lineages (an edited function is not a new birth) |
| `eval_aletheia.py` | scores a method against Aletheia on the matched database, with Aletheia's own metric |
| `aletheia_score.py` | Aletheia's scoring: verbatim copies of the functions in Aletheia's `evaluate.py` / `detect.py` |
| `aletheia-eval/` | the authors' `real-aletheia.ipynb` and `common.py`, byte-identical copies (never modified) |
