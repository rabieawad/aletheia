# TODO

## DEBUN: ground-truth rows that are not evaluated yet

List: [`dataset/debun/bundles-from-websites/not embedded and not indexd.csv`](dataset/debun/bundles-from-websites/not%20embedded%20and%20not%20indexd.csv).
These rows have a full major.minor.patch version in DEBUN's notes (`ground-truth-full-versions.csv`), but no method
has been run on them: their file is not in `dataset/debun/bundles-from-websites/` (so no units, no embeddings, no
detection). Background: `dataset/debun/ground-truth-of-bundles/MISSED_ROWS.md`.

- [ ] **aldi.us, Modernizr 3.6.0**: version is indexed (from cdnjs). Extract the file, make its units / embeddings,
      run every method.
- [ ] **amazon.com, jquery 1.6.4**: version is indexed. Extract the file, units / embeddings, run every method.
- [ ] **rottentomatoes.com, core-js 3.6.4**: version is indexed. Extract the file, units / embeddings, run every method.
- [ ] **weather.com, react 18.3.1**: version is indexed. Extract the file, units / embeddings, run every method.
- [ ] **mlb.com, zepto 2.3.0**: Zepto is not downloaded or indexed at all (not among the 26 libraries). Decide: add
      Zepto to the download (`dependency-downloader/`) and index it, or count the row as a miss. Note: Zepto 2.x was
      never released (last is 1.2.0); 2.3.0 is the Adobe Target at.js version in the file path, so no method can find it.
- [ ] **yahoo.com, underscore 1.13.6**: DEBUN's note gives no file name. Find the file in the crawl
      (`dataset/debun/website/bundles/yahoo.com/`), e.g. by searching for the note's evidence code; then as above.

Also in the full-version list but not in the clean ground truth (their files are already extracted, for other
libraries): chase.com zepto 2.10.0 (same Zepto problem) and mcdonalds.com jquery 3.6.0 (evidence banner says 3.6.1).

After that: rescore every method on the full-version ground truth (169 rows) next to the clean one (164).

## Paths left from the old layout

- [ ] Scripts in `dataset-constructor/debun/` (dependency-downloader, units-builder, agentic-indexing) and
      `run-aletheia/detect_sites.py`, `run-embeddings/prepare_marvin.py` still use `results/debun` (now `results-old/debun`).
- [ ] `plan_downloads.py` / the DEBUN Aletheia config still name `dataset/debun/bundles/npm-packages.txt` (now
      `dataset/debun/website/npm-packages.txt`).
