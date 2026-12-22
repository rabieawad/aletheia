# Smoke test

Runs every detection method for real on a **few bundles only** (about 1 minute), reading the same `dataset/`,
`detection-methods/*/indexes/` and `runs/` files as the real runs and writing only to a temporary folder. Numbers are
compared with `golden.json`, so a step fails when it crashes **or** when its results change.

**Smoke test.** Runs every method for real on a few bundles, writing only to a temporary folder, and compares the numbers with `golden.json`. Exit code 0 = all passed.

```bash
.venv/bin/python tests/smoke/smoke.py
```

| Flag | Meaning |
|---|---|
| `--list` | optional: print the steps and what each does |
| `--only a,b` | optional: run only these steps, e.g. `jsnorm-eval,debun-eval` |
| `--record` | optional: save this run's numbers as the new `golden.json` (only after a deliberate change) |
| `--keep` | optional: keep the temporary folder |

Is something still needed? Hide it, run the suite, and it is always put back (nothing is deleted):

**Is a file still needed?.** Hides the given files or folders (renames them), runs the smoke test, and always puts them back.

```bash
tests/smoke/without.sh <path> [<path> ...]
```

| Flag | Meaning |
|---|---|
| `PATH ...` | the files or folders to hide |
| `-- --only a,b` | optional: everything after `--` goes to `smoke.py` |

| Step | What runs |
|---|---|
| integrity | Aletheia's original code unchanged, dolospy loads (`run-aletheia/check_original_unchanged.py`); shared-code copies identical (`sync_match_and_score.py --check`) |
| unit-tests | `aletheia/run-aletheia/tests` (index merging) |
| aletheia-detect | dolospy detection of 2 lab bundles against the top-50 fingerprint index |
| jsnorm-normalise | `jsnorm.mjs` on 40 package units |
| jsnorm-eval | JSNorm version detection + Aletheia's scoring, 3 top-50 bundles |
| embed-eval | embedding version detection + scoring, 3 top-50 bundles |
| debun-graphs | DEBUN property-order graphs + WL features of 40 units (`pog_wl.mjs`) |
| debun-eval | DEBUN's own rules + graph intersection, 3 top-50 bundles |

Not covered: building indexes or similarity caches from scratch (downloads, hours), the Marvin jobs (embedding,
fine-tuning), and the DEBUN-dataset runs except package detection.
