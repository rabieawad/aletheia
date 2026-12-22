# debun/dependency-downloader

Downloads **every released version** of the 26 libraries in DEBUN's ground truth: npm first, cdnjs for what npm
lacks, GitHub tags for what neither has. Then chooses which files of each version are fingerprinted.
The full explanation is in `DOWNLOADING.md` / `.pdf`.

| Step | File | What it does | Output |
|---|---|---|---|
| 1 | `plan_downloads.py` | which versions to get from npm and cdnjs, with the expected numbers | `plans/npm-plan.json`, `plans/cdn-plan.json` |
| 2 | `download_npm.py` | every npm version (checked against the registry's hash) | the npm mirror |
| 3 | `download_cdn.py` | the cdnjs versions npm lacks | the cdn files |
| 4 | `version_sources.py` | where every version exists (npm, cdnjs, GitHub tags) | `plans/version-sources.csv` |
| 5 | `download_github.py` | the versions only GitHub has, from the tag's source archive | the GitHub files |
| 6 | `bridge/select_cdn.py`, `select_github.py`, `select_repair.py` | which files of each non-npm version to fingerprint (npm versions use Aletheia's own `fileSelector()`) | `plans/selection-*.json` |
| - | `provenance.py` | one CSV: where every version came from and what happened to it | `provenance.csv` |

Other files:

| File | What it is |
|---|---|
| `github-repos.csv` | each library's GitHub repository |
| `bridge/probe_selector.mjs` | a dry run of Aletheia's `fileSelector()` on the GitHub tags (input of `select_github.py`) |
| `plans/` | the plans and selections that were used |
| `plans-recreated/` | the same plans made again on 22 December 2026, with the comparison (`COMPARISON.md`) |

The commands, in order, are at the end of `DOWNLOADING.md`. Some scripts still name the old folder `results/debun`
(now `results-old/debun/`); see `TODO.md` in the repository root.
