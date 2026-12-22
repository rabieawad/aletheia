# Embedding indexes

Built on Marvin by `hpc-code/embed.py` (jina-code-0.5b) and `hpc-code/match-and-score/simcache.py`. Moved here from `indexes/<dataset>/embeddings/`
on 2026-12-16 (checked: identical results). Not in git (except this file).

| Folder (`top-50/`, `debun/`) | What |
|---|---|
| `embeddings-jina-code-0.5b/` | raw embeddings: package units and bundle units of every bundle set |
| `vector-index/` | the package-unit vectors in one matrix (`emb.npy`, `rows.npz`, `meta.json`) |
| `similarity-cache/<set>/` | per bundle unit, its best similarity to each package version (`original` + the 7 bundler variants on top-50) |

The first DEBUN run (`embeddings-first-run/`, replaced by `debun/`) is in `work/old-indexes/debun/`.

`aletheia-detections/<set>/` = copies of Aletheia's results (`result.<mode>.json`), made by `detection-methods/sync_match_and_score.py`: the matched database and the head-to-head scores need them.
