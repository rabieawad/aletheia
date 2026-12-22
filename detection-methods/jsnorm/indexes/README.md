# JSNorm's indexes

The normalised text of every package unit (the index), the normalised bundle units (the queries), lineages, and the
3-gram similarity caches the evaluation reads (`match-and-score/eval_aletheia.py`). Built by `run-jsnorm/detect.py`. Moved here from
`indexes/<dataset>/jsnorm/` on 2026-12-16 (checked: identical results). Not in git (except this file).

A **similarity cache** (`similarity-cache/<set>/`, one `.npz` per bundle + `cache.json`) holds, for every bundle unit,
its best similarity to each version of each package. Bundle sets: `original` (the lab bundles) and the 7 bundler
variants (`esbuild-min`, `esbuild-nomin`, `rollup-min`, `rollup-nomin`, `webpack-hoist`, `webpack-nomin`, `webpack-orig`).

| Folder | What |
|---|---|
| `top-50/norm-units/` | the normalised text of every package unit, `<pkg>.norm.jsonl`, 3.8 GB |
| `top-50/norm-bundles/<set>/` | the normalised bundle units; `original-bundler-study` = the original build as rebuilt in the bundler study |
| `top-50/lineage/<set>/` | function lineages (an edited function is not a new one) |
| `top-50/similarity-cache/<set>/` | similarities; `original-dedup` = after de-duplication |
| `debun/unit-list/<name>/` | the list of package units JSNorm works on (`rows.npz`: unit id, package, version per row). Every DEBUN JSNorm run links it as `match/_index` |
| `debun/norm-units/<setting>/`, `norm-bundles/<setting>/`, `lineage/exp/` | `exp` (swc on both sides), `exp-allkinds` (all unit kinds; bundles = the site files); `norm-bundles/plain` for the plain run |
| `debun/similarity-cache/<setting>/` | `plain`, `exp`, `exp-allkinds`, `dedup`, `maskver`, `v2` |

`debun/norm-units/plain/` is byte-identical to `exp/` except for the file names; the plain run (`runs/debun-plain`) reads it. `pkg-detect/` reads this index too.

`aletheia-detections/<set>/` = copies of Aletheia's results (`result.<mode>.json`), made by `detection-methods/sync_match_and_score.py`: the matched database and the head-to-head scores need them.
