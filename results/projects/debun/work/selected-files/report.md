# File selection report (2026-12-12T19:34:54)

Written by the pipeline from the records of js/file-selector-capture.mjs (one JSON per version) and
js/bun-serve-capture.mjs (failed /preprocess requests). Aletheia's code is unchanged.

- versions with a recorded selection: 2533 (of which Aletheia's fallback rule: 30)
- versions in the index: 2533
- **versions that could not be indexed: 0** (list: `failures.csv`)

stage `fileSelector`: Aletheia's fileSelector() threw (stack in `<pkg>/<version>.error.json`).
stage `preprocess`: the files were selected, but building the pseudo-bundle failed (e.g. a selected file
that does not exist, a parse error in rewriteImports); the selection is in `<pkg>/<version>.json`.
A record replaced by a later run is kept as `*.replaced-<time>.json`.
