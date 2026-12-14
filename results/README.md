# Results

Copies of the result files from `projects/` and `hpc_results/` (both kept out of git: they hold the datasets,
about 211 GB). Every file keeps its original path below `results/`, so `results/projects/debun/jsnorm/...` is a
copy of `projects/debun/jsnorm/...`. Collected on 13 December 2026. The scripts that produced them are in
`../experiments/` (same paths). The write-up of all of it is `../docs/JSNORM_REPORT.pdf`.

## Where to look

| What | Path (below `results/`) |
|---|---|
| **JSNorm, top-50 lab bundles** (τ 0.6 / 0.7 / 0.8 / …) | `projects/top-50/jsnorm/match/eval-aletheia-matched-tokens-tau*/` |
| JSNorm, top-50, deduplicated dataset | `projects/top-50/jsnorm-dedup/match/eval-*/` |
| **JSNorm, DEBUN** | `projects/debun/jsnorm/match/eval-aletheia-matched-tokens-tau*/` |
| JSNorm, DEBUN: deduplicated / version strings masked (leakage check) / v2 | `projects/debun/jsnorm-dedup/`, `jsnorm-maskver/`, `jsnorm-v2/` |
| **Experimental JSNorm, DEBUN** (selected files / all files, with and without three) | `projects/debun/jsnorm-exp/`, `projects/debun/jsnorm-exp-allfiles/` |
| **Experimental JSNorm, top-50, the 19 problem packages** | `projects/top-50-allfiles/rematch.md`, `expjsnorm/rematch-exp.md`, `expjsnorm-nomangle/rematch-exp.md` |
| **Bundler builds: JSNorm** (7 builds, τ 0.6 / 0.8) | `projects/top-50-bundlers/jsnorm/<build>/match/eval-*/` |
| Bundler builds: raw-token baseline | `projects/top-50-bundlers/jsnorm-raw/esbuild-nomin/match/eval-*/` |
| **Bundler builds: Aletheia** (`detections.csv`, `metrics.json`) | `projects/top-50-bundlers/out/<build>/work/results/` |
| **Embeddings, top-50** (weight-spec and the other variants) | `hpc_results/embed_runs_af/match/eval-aletheia-matched-tokens-*/` |
| Embeddings, DEBUN | `projects/debun/marvin-results/embed_runs_debun/match/eval-*/` |
| Aletheia, top-50 (summary, per-package versions, dependencies) | `projects/top-50/work-complete/results/` |
| DEBUN dataset construction (downloads, ground truth repair, file selection, open issues) | `projects/debun/*.md`, `projects/debun/*/report.md`, `projects/debun-dataset/README.md` |

## Files in an `eval-*` folder

- `report.md`: the tables (Aletheia vs the method on the matched database: correct major / minor / patch,
  unique answers, ties), per mode (compartments / no compartments) and per setting.
- `summary.json`: the same numbers, machine-readable, with the per-instance results.

Not included (dataset, raw or regenerable): downloaded packages, bundles, extracted units, normalised texts,
indexes, similarity caches, and Aletheia's per-bundle output files.
