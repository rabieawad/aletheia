# aletheia_runner

The internals of the three step scripts in `run-aletheia/`. Start with the step scripts; read these only for details.

| File | What it does |
|---|---|
| `index.py` | step 1: runs the authors' fetcher, mirror, preprocessor and dolospy to fingerprint every version |
| `detect.py` | step 2: matches each bundle against the fingerprints (with and without compartments) |
| `evaluate.py` | step 3: scores with the authors' own notebook code |
| `reindex.py` | adds missing versions to an existing fingerprint index |
| `config.py` | settings and folder layout of a run (read from `detection-methods/aletheia/configs/<dataset>/aletheia*.yaml`) |
| `util.py` | logging, subprocess and naming helpers, loading dolospy |
