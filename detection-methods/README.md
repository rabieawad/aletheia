# Detection methods

**The question:** a website ships a JavaScript *bundle* (many npm packages merged and minified into one file).
Which **version** of each package is inside it?

Every method answers that question the same way, in three steps:

```
  package versions (npm)          bundle (website or lab build)
          │                                  │
          ▼                                  ▼
   1. INDEX: describe every          2. DESCRIBE the bundle
      version of every package          the same way
          │                                  │
          └──────────────► 3. MATCH ◄────────┘
                   the versions whose description fits the bundle best
                                    │
                                    ▼
                    4. SCORE with Aletheia's own metric
```

The methods differ only in **how code is described** (step 1 and 2).

```
detection-methods/
├── aletheia/            the baseline (the authors' code, unchanged)
├── jsnorm/              our method: normalised text
├── embeddings/          our method: code embeddings
├── debun-graphs/        DEBUN's code graphs, used for versions
├── match-and-score/     matching and scoring, the same for every method (master copy)
└── sync_match_and_score.py   copies match-and-score/ into every method
```

## The four methods

| Folder | Method | How it describes code | Ours? |
|---|---|---|---|
| [`aletheia/`](aletheia/README.md) | **Aletheia** (Swierzy et al.), the baseline | token fingerprints of whole files (winnowing) | no: the authors' code, unchanged |
| [`jsnorm/`](jsnorm/README.md) | **JSNorm** | each function normalised (names, literals, syntax variants made uniform), compared as text | yes |
| [`embeddings/`](embeddings/README.md) | **Code embeddings** | each function turned into a vector by a code language model (jina-code-0.5b) | yes |
| [`debun-graphs/`](debun-graphs/README.md) | **DEBUN graphs** | each function's structure as a graph (DEBUN's property-order graphs) | DEBUN's tool, our use of it for versions |

## Results at a glance

Share of bundles where the **exact (patch) version** is among the answers. Matched database, Aletheia's scoring,
no compartments.

| Dataset | Bundles | Aletheia | JSNorm | Embeddings | DEBUN graphs |
|---|---|---|---|---|---|
| Real websites (DEBUN dataset) | 163 | 74.2 % | **89.6 %** | **89.6 %** (τ 0.98) | 88.3 % |
| Lab bundles (top-50 packages) | 434 | 69.8 % | 85.2 % | 85.6 % (422 bundles) | **85.7 %** |

All methods, all datasets and bundler settings: [`results-old/debun-graph/ALL_METHODS.md`](../results-old/debun-graph/ALL_METHODS.md).
Full report: [`docs/VERSION_DETECTION_REPORT.md`](../docs/VERSION_DETECTION_REPORT.md).

## Every method folder looks the same

```
<method>/
├── README.md            what it does, how to run it, which file to read first
├── <tool>-original-code/         the original authors' code, never modified (Aletheia, DEBUN only)
├── run-<method>/        our code, as numbered steps (DEBUN graphs: one such folder per approach):
│   ├── step1_….py, step2_….py, …    the steps, in the order they run
│   ├── match-and-score/             the code all methods share: matching and scoring (a copy, see below)
│   ├── helpers/                     small programs the steps call
│   └── install/                     what has to be installed (where needed)
├── hpc-code/            code that runs on the HPC cluster (embeddings only)
├── indexes/<dataset>/   what bundles are matched against (fingerprints, normalised text, vectors, graphs)
└── runs/<run>/          one folder per experiment: its settings and its results (match/eval*/report.md)
```

| Method | Authors' code | Our code | Steps, in order |
|---|---|---|---|
| `aletheia/` | `aletheia-original-code/` | `run-aletheia/` | `index-builders/`, `detect`, `evaluate` |
| `jsnorm/` | (ours) | `run-jsnorm/` | `detect` (normalise with `jsnorm.mjs`, compare -> similarity cache), `evaluate` |
| `embeddings/` | (ours) | `prepare-marvin-data/` + `hpc-code/` + `run-embeddings/` (GPU cluster) | `pack_units`, `embed` (cluster), similarity cache (cluster: `match-and-score/simcache`), `evaluate` |
| `debun-graphs/` | `debun-original-code/` | `debun-exact-graphs/`, `debun-graph-similarity/` (two approaches) | `detect` (graphs -> similarity cache), `evaluate` |

Same meaning in every method: **detect** = how similar the bundle is to each version (Aletheia: fingerprint coverage;
the others: the similarity cache); **evaluate** = choose the versions from that and score them with Aletheia's metric.
Only Aletheia has a separate **index** step; the others build the package side inside `detect`.

- Each folder **runs on its own**: it needs only itself, the data in [`dataset/`](../dataset/README.md) and the
  project's Python (`.venv/`) and Node (`.deps/node/`).
- `indexes/` and `runs/` are data, not in git.

## Match and score: the part all methods share

The steps every method has in common (3. match, 4. score) are in [`match-and-score/`](match-and-score/README.md), the master copy.
Each method keeps its own copy (in `run-<method>/match-and-score/`), so that it runs on its own. Edit only the master, then:

**Copy the shared code into every method.** Run after changing the master `match-and-score/`.

```bash
python detection-methods/sync_match_and_score.py
```

**Check the copies.** Changes nothing: checks that every copy equals the master and that the scoring code is still Aletheia's own.

```bash
python detection-methods/sync_match_and_score.py --check
```

Scoring is Aletheia's own code: `match-and-score/aletheia_score.py` is a verbatim copy of the functions in Aletheia's
evaluation, so every method is scored exactly as Aletheia is.

## Running

From the repository root. Each method's README has the details.

**Aletheia: detect.** Matches every bundle against the fingerprint index.

```bash
python detection-methods/aletheia/run-aletheia/detect.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

**Aletheia: evaluate.** Scores the answers with the authors' own code and prints the table.

```bash
python detection-methods/aletheia/run-aletheia/evaluate.py \
    --config detection-methods/aletheia/configs/top-50/aletheia.yaml
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

**JSNorm: evaluate.** Chooses the versions from the saved similarities and scores them with Aletheia's code.

```bash
python detection-methods/jsnorm/run-jsnorm/evaluate.py \
    --root detection-methods/jsnorm/runs/top-50 \
    --aletheia detection-methods/jsnorm/indexes/top-50/aletheia-detections/original \
    --matched \
    --tokens 20 \
    --tau 0.8
```

| Flag | Meaning |
|---|---|
| `--root RUN` | the run folder `detect.py` wrote (its similarity cache is in `match/`); the report goes to `RUN/match/eval*/report.md` |
| `--aletheia DIR` | Aletheia's answers for the same bundles; both methods are scored on exactly the same bundles, packages and versions |
| `--matched` | one version database for both: per package only the versions Aletheia has fingerprints for AND this method has functions for |
| `--tokens 20` | use only functions of at least 20 tokens (small functions match too many versions); `20,30,40` compares several |
| `--tau T` | a bundle function counts as present in a version if their similarity is at least T |

**DEBUN graphs: evaluate.** The same for DEBUN's graphs; its other flags are explained in [`debun-graphs/README.md`](debun-graphs/README.md).

```bash
python detection-methods/debun-graphs/debun-exact-graphs/evaluate.py \
    --root detection-methods/debun-graphs/runs/debun-exp \
    --aletheia detection-methods/debun-graphs/indexes/debun/aletheia-detections/original
```

| Flag | Meaning |
|---|---|
| `--root RUN` | the run folder `detect.py` wrote (its similarity cache is in `match/`); the report goes to `RUN/match/eval*/report.md` |
| `--aletheia DIR` | Aletheia's answers for the same bundles; both methods are scored on exactly the same bundles, packages and versions |

A quick check that everything still runs (about a minute, a few bundles per method): `tests/smoke/smoke.py`.

## Words used

| Word | Meaning |
|---|---|
| bundle | one JavaScript file built from several packages (a website file, or a lab build of one package) |
| unit | a piece of code taken from a package or a bundle: a function (mostly), an object, array, regex, class |
| index | the description of every version of every package that bundles are matched against |
| matched database | only package versions that every method indexed, so all methods are compared on the same versions |
| compartments | Aletheia's option to split a bundle into its modules first and detect per module |
| patch / minor / major correct | the true version is among the answers at full precision (1.2.3), or only 1.2, or only 1 |
| correct & unique | the true version is the only answer (no ties) |
| τ (tau) | the minimum similarity for a bundle function to count as matching a package function |
