# DEBUN graphs (code structure)

**Folder layout at a glance:** [`FOLDER_LAYOUT.pdf`](FOLDER_LAYOUT.pdf) (one page, a picture of the folders).

**Idea.** DEBUN (a tool by the KU PLRG group) identifies libraries in bundles by the *structure* of their functions:
each function becomes a **property-order graph** (which properties it reads and writes, in which order), and the
graph is hashed. Renaming variables or minifying does not change the graph. DEBUN only says *which library* is
present; we use its graphs to find the **version**:

- **exact**: a bundle function counts for a version if its graph hash is identical (with DEBUN's own version rules,
  or with our intersection detector shared with the other methods);
- **Weisfeiler-Lehman (WL)**: graphs compared by similarity instead of identity (WL subtree kernel, cosine).

**Result** (patch correct, no compartments): real websites 88.3 % (exact graphs, our detector), top-50 lab bundles
85.7 %; with compartments, top-50: 93.8 %, the best of all methods.

## Folders

| Folder | What | Read first |
|---|---|---|
| `debun-original-code/` | **DEBUN's own code, never modified** (repositories `debun`, `debun-ase25`, `debun-eval`, `debun-tosem26` from GitHub, ku-plrg). We use its built fingerprint collector `debun/dist/fingerprint-collector` and its blacklist `debun/src/data/blacklist.json` | |
| `debun-exact-graphs/` | **approach 1:** a bundle function matches a package function if their graphs are identical (same hash) | ⭐ |
| `debun-graph-similarity/` | **approach 2:** graphs compared by similarity (Weisfeiler-Lehman kernel, 0 to 1), so a slightly changed function still matches | |
| `indexes/<dataset>/` | graph hashes, WL features and similarity caches. See [`indexes/README.md`](indexes/README.md) | |
| `runs/<run>/` | one folder per experiment; results in `match/eval*/report.md` | |

Both approach folders have the same layout and each runs on its own:

| File / folder | What it does |
|---|---|
| `detect.py` | **detect:** runs DEBUN's fingerprint collector on every package and bundle function and builds the similarity cache (exact: 0 or 1; similarity: 0 to 1) |
| `evaluate.py` | **evaluate:** chooses the versions and scores them with Aletheia's metric. Exact graphs: DEBUN's own rules or our intersection; graph similarity: our intersection with a threshold τ (default 0.9) |
| `helpers/` | `pog_units.mjs` (exact) / `pog_wl.mjs` (similarity): call DEBUN's collector on one function at a time |
| `match-and-score/` | the steps all methods share (a copy, see [`detection-methods/match-and-score/`](../match-and-score/README.md)) |
| `install/` | the Node packages DEBUN's collector needs (meriyah, estree-walker, rapidhash-js): `npm ci` here |

## Runs

| Run | Dataset | Reported |
|---|---|---|
| `debun-exp`, `debun-wl` | real websites: exact graphs, graph similarity | **yes** |
| `top50-exp`, `top50-wl` | top-50 lab bundles: exact graphs, graph similarity | **yes** |
| `bundlers-<variant>`, `bundlers-wl-<variant>` | the 7 bundler settings: exact graphs, graph similarity | **yes** (bundler study) |
| `debun`, `top-50` | saved results of an earlier version of the code (deleted); DEBUN's own rules as in its paper | **yes** (column "DEBUN own rules") |
| `smoke-exp`, `smoke-wl` | tiny runs used for testing | no |

All reported numbers: [`results-old/debun-graph/ALL_METHODS.md`](../../results-old/debun-graph/ALL_METHODS.md).

## Running

#### Approach 1: exact graphs

**Detect.** Builds DEBUN's graph of every package and bundle function (with DEBUN's own code) and writes the similarity cache: 1 if two graphs are identical, else 0.

```bash
python detection-methods/debun-graphs/debun-exact-graphs/detect.py \
    --name <run> \
    --truth detection-methods/debun-graphs/indexes/debun/instances/exp \
    --pkg-units dataset/debun/units-exp/packages \
    --bundle-units dataset/debun/units-exp/bundles
```

| Flag | Meaning |
|---|---|
| `--name RUN` | the run folder, `detection-methods/debun-graphs/runs/<RUN>/` |
| `--truth DIR` | which bundles, functions and versions are scored (a copy of JSNorm's similarity cache), so every method is scored on the same instances |
| `--pkg-units DIR` | the folder with the package functions |
| `--bundle-units DIR` | the folder with the bundle functions |
| `--jobs 3` | optional: parallel workers |
| `--no-blacklist` | optional: keep the functions on DEBUN's web blacklist |

**Evaluate.** Chooses the versions and scores them with Aletheia's scoring code.

```bash
python detection-methods/debun-graphs/debun-exact-graphs/evaluate.py \
    --root detection-methods/debun-graphs/runs/debun-exp \
    --aletheia detection-methods/debun-graphs/indexes/debun/aletheia-detections/original
```

| Flag | Meaning |
|---|---|
| `--root RUN` | the run folder `detect.py` wrote; report in `RUN/match/eval*/report.md` |
| `--aletheia DIR` | Aletheia's answers for the same bundles |
| `--detectors ...` | optional; default all three: `debun` (DEBUN's own version choice), `debun-score-only` (the same without DEBUN's "is the library there at all" rules), `intersection` (ours) |
| `--tau 0.5` | optional: intersection's minimum similarity (exact graphs: 0 or 1) |
| `--modes no-compartments` | optional: Aletheia's mode(s) to score |
| `--min-tok N` | optional: only functions of at least N tokens (default 0) |
| `--out-suffix S` | optional: added to the report folder name |

#### Approach 2: graph similarity

**Detect.** The same graphs, compared by similarity (Weisfeiler-Lehman kernel, 0 to 1).

```bash
python detection-methods/debun-graphs/debun-graph-similarity/detect.py \
    --name <run> \
    --truth detection-methods/debun-graphs/indexes/debun/instances/exp \
    --pkg-units dataset/debun/units-exp/packages \
    --bundle-units dataset/debun/units-exp/bundles
```

| Flag | Meaning |
|---|---|
| `--name RUN` | the run folder, `detection-methods/debun-graphs/runs/<RUN>/` |
| `--truth DIR` | which bundles, functions and versions are scored (a copy of JSNorm's similarity cache), so every method is scored on the same instances |
| `--pkg-units DIR` | the folder with the package functions |
| `--bundle-units DIR` | the folder with the bundle functions |
| `--jobs 3` | optional: parallel workers |
| `--topk 30` | optional: candidates compared per bundle function |
| `--wl-packages DIR` | optional: reuse the package graphs of another run |

**Evaluate.** Our intersection with a similarity threshold.

```bash
python detection-methods/debun-graphs/debun-graph-similarity/evaluate.py \
    --root detection-methods/debun-graphs/runs/debun-wl \
    --aletheia detection-methods/debun-graphs/indexes/debun/aletheia-detections/original
```

| Flag | Meaning |
|---|---|
| `--root RUN` | the run folder `detect.py` wrote; report in `RUN/match/eval*/report.md` |
| `--aletheia DIR` | Aletheia's answers for the same bundles |
| `--tau 0.9` | optional: minimum graph similarity for a bundle function to match (default 0.9) |

The bundles and functions scored are exactly JSNorm's (`indexes/<dataset>/instances/`, copied from JSNorm by
`sync_match_and_score.py`), so the two methods are compared on the same instances.

The code that builds the DEBUN dataset (downloads, ground truth, file selection) is in
[`dataset-constructor/debun/`](../../dataset-constructor/README.md); the dataset in `dataset/debun/`.
