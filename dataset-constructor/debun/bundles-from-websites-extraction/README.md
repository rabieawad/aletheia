# debun/bundles-from-websites-extraction

The **ground truth** of DEBUN (which library and version each website file contains) and the files themselves.
Input: DEBUN's per-site notes `dataset/debun/ground-truth-of-bundles/<site>.md` and the crawl `dataset/debun/website/bundles/`.

| File | What it does | Output |
|---|---|---|
| `extract_ground_truth.py` | reads the library tables of the notes and keeps the checked rows | `ground-truth-evidence.csv`, `ground-truth-clean.csv` (164 rows; every experiment so far uses it) |
| `extract_full_versions.py` | standalone: every row exactly as DEBUN recorded it whose version is major.minor.patch; prints how it differs from the clean one | `ground-truth-full-versions.csv` (169 rows) |
| `ground_truth_files.py` | copies each file the clean ground truth names out of the crawl, one folder per file | `dataset/debun/bundles-from-websites/<file>/bundle.js`, `meta.json`, `bundlers.json` |
| `identify_bundlers.mjs` | which bundler made a file (Aletheia's original detector); called by `ground_truth_files.py` | |
| `check_evidence.py` | checks that each clean row's evidence code is in its file | `evidence-check.csv` |
| `archive/` | the earlier, longer versions of the first three scripts (same output) | |

```bash
python dataset-constructor/debun/bundles-from-websites-extraction/extract_ground_truth.py [--check-npm]
python dataset-constructor/debun/bundles-from-websites-extraction/extract_full_versions.py
python dataset-constructor/debun/bundles-from-websites-extraction/ground_truth_files.py
python dataset-constructor/debun/bundles-from-websites-extraction/check_evidence.py
```

The rows missing from the clean ground truth are listed in `dataset/debun/ground-truth-of-bundles/MISSED_ROWS.md`.
