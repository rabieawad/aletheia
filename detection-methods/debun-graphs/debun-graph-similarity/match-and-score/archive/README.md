# match-and-score/archive

The earlier code of match-and-score, replaced on 2026-12-22 by the shorter files one folder up. The files are kept
runnable (their imports point to each other here, and to `../aletheia_score.py`).

| Old file | Replaced by | What was dropped |
|---|---|---|
| `eval_aletheia__archive.py` | `eval_aletheia.py` + `versions.py` | the birth bound (`--sweep-births`), lineages, the anchor and weight-spec detectors, `--behind`, `--relax-aletheia` |
| `simcache_grid__archive.py` | `versions.py` | its own grid evaluation (not Aletheia's scoring) and the birth bound |
| `simcache__archive.py` | `simcache.py` | nothing (same commands, same files) |
| `match__archive.py` | `unit_index.py` (index and bundle loading) | the open-world matcher (packages not given), still run by `embeddings/hpc-code/slurm/job_match.slurm` from here; not part of the final results |
| `lineage__archive.py` | (none) | function lineages (used only by the dropped lineage detectors) |
| `README__old.md` | `../README.md` | |

**Test (2026-12-22): the new code gives the same results.**
- Scoring: old and new `eval_aletheia.py` were run on every saved similarity cache: JSNorm on DEBUN (5 variants), on
  top-50 and its 7 builds; code embeddings on DEBUN and on top-50 and its 7 builds. Each run used intersection, weight
  and intersection+weight, functions ≥ 20 tokens, matched database, plus other token, kind and unmatched settings.
  `summary.json` and `instances.json` are identical (old setup names without ", birth off"), and so are the tables of
  `report.md` ("Embeddings" is now called "Method").
- The DEBUN graph evaluations (`debun-graphs/*/evaluate.py`) give identical results with the new code.
- The similarity cache: the old and new `simcache.py` (index, build, shard, check, timing) on three top-50 bundles
  with their packages give byte-identical index files and identical cache files (apart from the time taken), with
  the same index folder name as the existing runs.
- `tests/smoke/smoke.py` passes.
