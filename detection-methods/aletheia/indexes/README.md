# Aletheia's indexes

What Aletheia matches bundles against: one folder per dataset. Built by `tools/index.py` from the downloaded versions
in `dataset/<dataset>/dependency-downloads/`. Moved here from `indexes/` on 2026-12-16 (checked: identical results).
Not in git (except this file).

| Folder | What |
|---|---|
| `top-50/fingerprints/` | `<pkg>.index.json` (dolospy, k = 27, w = 15), 357 packages, 33,855 versions, including the 434 versions Aletheia's own downloader skipped. Used by all results (`configs/top-50/aletheia.yaml`) |
| `top-50/pseudobundles/` | the JavaScript that was fingerprinted, `<pkg>/<version>.js.gz`. Only some were saved: 56 packages, 1,745 versions |
| `debun/fingerprints/` (`index/`, `index-complete/`, `pseudobundles/`) | DEBUN, **used by every reported DEBUN result**: 26 libraries, 2,989 versions from all sources (npm, CDN, GitHub, repaired), files chosen by Aletheia's original file selector (record: `results/debun/original/selection-original.json`). `index-complete` = one merged file per library, a cache detection reads. Was `indexes/debun/aletheia-fingerprints/` |

Not used by any reported result, in `work/old-indexes/debun/`: `hand/`, `explicit/`, `react-dom/`, `final/`,
`selector/` (file-selection experiments while building DEBUN), `detect/` (site-detection experiment). Deleted at the
user's request: `npm/`, `cdn/`, `github/`, `repair/` (earlier per-source indexes; `dataset-constructor/debun/index_npm.py`
rebuilds the npm one into `results/debun/work/index/`).
