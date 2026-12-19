# DEBUN graph indexes

DEBUN's property-order graphs (POG) of package and bundle functions, and the similarity caches the evaluation reads
(`version-detection/pog_eval.py`). Built by `version-detection/pogcache.py`, `pog_db.py`, `graphcache.py`. Moved here
from `indexes/<dataset>/debun-graph*/` on 2026-12-16 (checked: identical results). Not in git (except this file).

| Folder (`top-50/`, `debun/`) | What | Was |
|---|---|---|
| `graph/` | exact graph hashes: `pog-hashes/` (packages, bundles), `pog-database/` (versions per hash), `similarity-cache/original/` | `debun-graph/` |
| `graph-exp/` | the same with swc on both sides: `pog-graphs/<set>/`, `similarity-cache/<set>/` | `debun-graph-exp/` |
| `graph-wl/` | graphs compared with the Weisfeiler-Lehman kernel: `wl-features/<set>/`, `similarity-cache/<set>/` | `debun-graph-wl/` |

`aletheia-detections/<set>/` = copies of Aletheia's results (`result.<mode>.json`), made by `detection-methods/sync_shared.py`: the matched database and the head-to-head scores need them.

`instances/<set>/` = the instance definition the graphs are built and scored on (bundles, units, kinds, token counts, ground truth, version lists): copies of JSNorm's similarity caches (`jsnorm/indexes/<dataset>/similarity-cache/`), made by `sync_shared.py`, so both methods score exactly the same instances. `--truth` of `pogcache.py` / `graphcache.py`.
