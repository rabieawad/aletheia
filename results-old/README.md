# Results (old): the documented results, kept as an archive

What each method found until 19 December 2026: evaluations (`eval-*/report.md`, `summary.json`), reports
(`debun-graph/ALL_METHODS.md`, `RESULTS.md`, the `REPORT.md`s), logs and the scripts of the experiments. Not in git,
except this file and the snapshot.

**Nothing reads this folder.** On 2026-12-19 everything a method needs to run was moved out of it: run inputs into
`detection-methods/<method>/runs/<run>/`, Aletheia's detections into `detection-methods/aletheia/runs/<run>/detections/`,
unit files into `dataset/`. Then the folder was renamed from `results/` to `results-old/`, so that any path still
pointing here fails. Every reported evaluation was re-run from the method folders and gave identical numbers. Links
here point to the new places; the experiment scripts here (`*.sh`, `*.py`) still name the old paths and are a record,
not something to run.

| Folder | What | Was |
|---|---|---|
| `top-50/aletheia/` | Aletheia on the top-50 lab bundles, the standard run (`configs/top-50/aletheia.yaml`): `detections/<id>/` (fingerprints, `result.<mode>.json`), `results/` (metrics, per-package tables), logs | `projects/top-50/work-complete` |
| `top-50/aletheia-first-run/` | the first top-50 run, before the 434 versions `npm_mirror.py` skipped were added | `projects/top-50/work` |
| `top-50/jsnorm/`, `jsnorm-dedup/`, `jsnorm-pack/` | JSNorm on top-50: `match/eval-*` | `projects/top-50/jsnorm*` |
| `top-50-allfiles/` | JSNorm with units from all files, the 19 problem packages | `projects/top-50-allfiles` |
| `top-50-bundlers/` | the 7 bundler builds: Aletheia (`out/<build>/work/results/`), JSNorm (`jsnorm/<build>/match/eval-*`), raw tokens (`jsnorm-raw/`) | `projects/top-50-bundlers` |
| `debun/` | DEBUN: Aletheia per database variant (`work-<variant>/`, detections in `work-original/detect/bundles`), JSNorm (`jsnorm*/match/eval-*`), dataset-construction records (`hand/`, `plans/`, `original/`, `*.md`) | `projects/debun` |
| `embeddings/` | embeddings: `top50/match/eval-*`, `debun/match/eval-*`, `REPORT.md`, `VOTE.md` | `projects/marvin-embeddings` |
| `debun-graph/` | DEBUN graphs: `<set>/match/eval*` per dataset and setting (`top50-exp`, `debun-exp`, `bundlers-<build>`, `*-wl`), `ALL_METHODS.md` (all methods x datasets), `RESULTS.md`, `REPORT.md` | `projects/debun-pog` |
| `pkg-detect/` | package detection: `out/` (DEBUN), `out-lab/` (top-50), `REPORT.md` | `projects/pkg-detect` |
| `kinds-sweep/` | which unit kinds help: `JUSTIFICATION.md` | `projects/kinds-sweep` |
| `timing/`, `bpe-pack/` | speed measurements, BPE packing test | `projects/timing-pack`, `projects/bpe-pack` |
| `jsnorm-dedup-check/` | how many units become identical after JSNorm (`dataset-constructor/jsnorm/archive/dedup_check__archive.py`) | `projects/jsnorm-exp-dataset/dedup_check.json` |
| `snapshot-2026-12-13/` | **in git**: copies of the report files as of 13 December 2026, under their old `projects/` paths (see its README) | `results/projects`, `results/hpc_results` |

Reporting rule: only the matched database (versions with both fingerprints and the method's units), with Aletheia's
own metric, correct major / minor / patch.
