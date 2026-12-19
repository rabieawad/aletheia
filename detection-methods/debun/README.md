# DEBUN

| Folder | What | Origin |
|---|---|---|
| `upstream/` | DEBUN's own repositories (`debun`, `debun-ase25`, `debun-eval`, `debun-tosem26`), unchanged; we use the built fingerprint collector `debun/dist/fingerprint-collector` and `debun/src/data/blacklist.json` | ORIGINAL (GitHub, ku-plrg) |
| `tool/` | `node_modules` the fingerprint collector needs (meriyah, estree-walker, rapidhash-js) | installed with npm |
| `version-detection/` | DEBUN's graphs adapted to version detection: exact POG hashes and Weisfeiler-Lehman similarity, scored against Aletheia | OURS |

The code that prepares the DEBUN dataset (downloads, ground truth, file selection, units) is in `dataset-constructor/debun/`; the dataset itself in `dataset/debun/`. Runs and results stay in `projects/debun/` and `projects/debun-pog/` (version detection; `ALL_METHODS.md`).
