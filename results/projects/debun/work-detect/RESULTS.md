# Aletheia on the crawled website code (2026-12-12)

`scripts/detect_sites.py`. For each row of `ground-truth/ground-truth-clean.csv`, Aletheia's no-compartment matching
(dolospy `matchTokens`, k=27, w=15) is run on the crawled file the row names, as is, against that library's index.
Scored by `real_version_detection()` from the original `real-aletheia.ipynb` (ties count as correct). One row has no
file in the ground truth (yahoo.com underscore) and is left out.

| Database | Instances | Libraries | Correct major / minor / patch % | Per-library mean % | Correct and unique % | Tied versions mean (median) |
|---|---|---|---|---|---|---|
| complete (npm + cdnjs + GitHub + repairs) | 163 | 26 | **94.48 / 81.60 / 74.23** | 95.05 / 81.10 / 70.49 | 38.04 | 3.13 (1) |
| npm only | 158 (5 skipped: true version not indexed) | 23 | 94.94 / 81.65 / 74.05 | 94.55 / 78.19 / 66.20 | 37.97 | 2.98 (1) |

Files: `work-detect/rows.csv` (per row: detected versions, score, ties), `work-detect/summary.json`,
`work-detect/<db>/results/{metrics.json,detections.csv}`. Merged index: `work-detect/index-complete/`.
