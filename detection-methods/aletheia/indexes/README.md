# Aletheia's indexes

What Aletheia matches bundles against: one folder per dataset. Built by `run-aletheia/index-builders/index_top50.py` from the downloaded versions
in `dataset/<dataset>/dependencies-of-bundles-downloads/`. Moved here from `indexes/` on 2026-12-16 (checked: identical results).
Not in git (except this file).

| Folder | What |
|---|---|
| `top-50/fingerprints/` | `<pkg>.index.json` (dolospy, k = 27, w = 15), 357 packages, 33,855 versions, including the 434 versions Aletheia's own downloader skipped. Used by all results (`configs/top-50/aletheia.yaml`) |
| `debun/fingerprints/index/` | DEBUN, **used by every reported DEBUN result**: one fingerprint index per library (26 libraries, 2,989 versions from all sources: npm, CDN, GitHub, repaired), files chosen by Aletheia's original file selector (the files per version are listed in `dataset/debun/provenance.csv`). Was `index-complete/`; the unmerged copy (`index/`) was deleted on 2026-12-20, and the pseudo-bundles are no longer here |

Not used by any reported result, in `work/old-indexes/debun/`: `hand/`, `explicit/`, `react-dom/`, `final/`,
`selector/` (file-selection experiments while building DEBUN), `detect/` (site-detection experiment). Deleted at the
user's request: `npm/`, `cdn/`, `github/`, `repair/` (earlier per-source indexes; `detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py`
rebuilds the npm one into `debun/sources/npm/index/`).
