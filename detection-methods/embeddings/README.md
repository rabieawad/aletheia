# Code embeddings (a language model's view of code)

**Folder layout at a glance:** [`FOLDER_LAYOUT.pdf`](FOLDER_LAYOUT.pdf) (one page, a picture of the folders).

**Idea.** A code language model (jina-code-embeddings-0.5b) turns every function into a vector of 896 numbers, so
that functions doing the same thing get similar vectors, even when the bundler renamed or rewrote them. Every
function of every package version is embedded once (on the Marvin GPU cluster); every bundle function too. A bundle
function counts for a version if its vector is close enough (cosine similarity ≥ τ) to a function of that version.
The rest (choosing versions, scoring) is the same as for JSNorm (`match-and-score/`).

Embedding needs a GPU, so it runs on the university's HPC cluster (Marvin). That code is kept apart, in `hpc-code/`;
everything else has the same layout as the other methods.

**Result** (patch correct, no compartments, τ 0.98): real websites 89.6 %, top-50 lab bundles 85.6 % (Aletheia:
74.2 %, 69.8 %). Comparison with all methods: [`results-old/embeddings/REPORT.md`](../../results-old/embeddings/REPORT.md).

## Folders

| Folder | What | Read first |
|---|---|---|
| `run-embeddings/` | our code that runs on your machine: prepare the input for the cluster, then match and score (files below) | ⭐ |
| `hpc-code/` | our code that runs on the HPC cluster (Marvin, GPU): embed every function, build the similarity cache. Copied to Marvin as a whole (files below) | ⭐ |
| `indexes/<dataset>/` | vectors and similarity caches (brought back from Marvin). See [`indexes/README.md`](indexes/README.md) | |
| `runs/<run>/` | one folder per experiment; results in `match/eval*/report.md` | |

The steps, in order:

```
prepare-marvin-data/pack_units.py      on your machine   pack the functions into archives, copy them to Marvin
hpc-code/embed.py                      on Marvin (GPU)   a vector for every function (started by slurm/run_all.sh)
hpc-code/match-and-score/simcache.py         on Marvin         the similarity cache (started by slurm/run_simcache.sh); copy it back into indexes/
run-embeddings/match-and-score/eval_aletheia.py  on your machine   choose the versions and score with Aletheia's metric
```

Inside `prepare-marvin-data/` (on your machine, before Marvin: they only pack files into archives):

| File / folder | What it does |
|---|---|
| `prepare-marvin-data/pack_units.py` | **1. pack:** packs the units (functions) of the packages and bundles into archives for Marvin |
| `prepare-marvin-data/prepare_marvin.py` | **1. pack, DEBUN:** the same for the DEBUN website files in one go: the 139 crawled files, their functions, the package units and Aletheia's results on them -> `results/debun/marvin-upload/` |
| `prepare-marvin-data/delta_units.py` | adds new units to an existing run without embedding everything again |

Inside `run-embeddings/` (on your machine, after Marvin):

| File / folder | What it does |
|---|---|
| `evaluate.py` | **4. evaluate:** chooses the versions and scores them with Aletheia's metric (runs `match-and-score/eval_aletheia.py`) |
| `match-and-score/` | the code every method shares (a copy, see [`detection-methods/match-and-score/`](../match-and-score/README.md)) |

Inside `hpc-code/`:

| File / folder | What it does |
|---|---|
| `embed.py` | **2. embed:** embeds the functions (resumable; model in `models/`, engine in `common/`) |
| `slurm/` | the cluster jobs that start everything: `run_all.sh` (embed, then match), `run_simcache.sh` (similarity cache), training jobs. Submit from `hpc-code/` |
| `match-and-score/` | **3. detect:** `simcache.py`, the similarity cache (the same copy of the shared code as everywhere) |
| `common/`, `models/` | the embedding engine and the model adapters (jina-code-0.5b) |
| `contrastive/` | fine-tuning the model on our own data (`train.py`), so that a minified function lands next to its original |
| `helpers/` | `check_outputs.py` (every function got one vector), `timing_report.py` (time per run), `match_intersect.py` (an earlier detector, side study) |
| `requirements.txt` | Python packages for the cluster (`slurm/setup_env.sh` installs them) |

## Runs

| Run | Dataset | Reported |
|---|---|---|
| `debun` | real websites | **yes** |
| `top-50` | top-50 lab bundles | **yes** |
| `top-50-eval-<variant>` | the 7 bundler settings (`top-50-eval-original` = the original build) | **yes** (bundler study) |

## Running (scoring the saved similarities, on any machine)

**Evaluate.** Chooses the versions from the saved similarities and scores them with Aletheia's code. Report: `<run>/match/eval*/report.md`.

```bash
python detection-methods/embeddings/run-embeddings/evaluate.py \
    --root detection-methods/embeddings/runs/top-50 \
    --pkg-prefix units \
    --aletheia detection-methods/embeddings/indexes/top-50/aletheia-detections/original \
    --matched \
    --tokens 20 \
    --tau 0.98
```

| Flag | Meaning |
|---|---|
| `--root RUN` | the run folder `detect.py` wrote (its similarity cache is in `match/`); the report goes to `RUN/match/eval*/report.md` |
| `--aletheia DIR` | Aletheia's answers for the same bundles; both methods are scored on exactly the same bundles, packages and versions |
| `--matched` | one version database for both: per package only the versions Aletheia has fingerprints for AND this method has functions for |
| `--tokens 20` | use only functions of at least 20 tokens (small functions match too many versions); `20,30,40` compares several |
| `--tau T` | a bundle function counts as present in a version if their similarity is at least T |
| `--pkg-prefix units` | name prefix of the package archives in the run |

Embedding itself needs the GPU cluster; the steps are below.

---

# Details

## Origin of the code

Embeds the units built by `dataset-constructor/units/` (`<pkg>.units.jsonl`, see
`detection-methods/aletheia/run-aletheia/README.md`): every unique function, top-level object/array literal, regular expression, class outline and
export list of every indexed package, on Marvin, as named runs that can be stopped and resumed.
Adapted from `embed-with-marvin` (master-thesis-automated-pipline-repo); the engine, cache, model adapters and
SLURM job are kept; the input reader, the output file, the checks, the matching and the job chaining are new.

**One embedding per unique text.** A function edited 5 times across releases has 5 texts, so 5 units and
5 vectors; a function unchanged over 40 versions is one unit and one vector tagged with all 40 versions.
Inner functions are units of their own; inside their parent their body is `⟨fn⟩`. Texts are embedded raw
(as extracted: no minification, no renaming).

Bundle units (`work/bundle-units/<id>.bundle.jsonl`: every occurrence, no deduplication) and their originals
(`<id>.originals.jsonl`) are packed and embedded the same way. A bundle occurrence's vector is looked up by its
`textId` (the same text is embedded once, and shares the vector of an identical package unit); its output row
keeps the occurrence id `<bundle>#<n>` = line n of `<id>.bundle.jsonl`.

## Tracing a vector back

```
<pkg>.units.<model>.npz   id[i], kind[i], embedding[i], n_tokens[i], n_chunks[i]
<pkg>.units.jsonl         {"id": id[i], "kind", "name", "text", "versions": [...],
                           "where": [[version, file, line, path of enclosing functions, parent unit id], ...]}
```
`id` = kind letter + 20 hex chars of sha256(text). Row i of the `.npz` is the unit with that id; its `where`
lists every version, file and line it occurs in, and its parent function's unit id.

```python
import json, numpy as np
z = np.load("axios.units.jina-code-0.5b.npz")
units = {u["id"]: u for u in map(json.loads, open("axios.units.jsonl"))}
u = units[str(z["id"][0])]            # text, versions, where
```

## Steps

#### On your machine

**1. Pack.** Packs the unit files into archives to copy to the cluster. Run once for the packages and once for the bundles.

```bash
python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/packages embed_input/ \
    --part-mb 500
```

| Flag | Meaning |
|---|---|
| `IN OUT` | the folder with the unit files; the folder for the archives |
| `--part-mb 500` | about this much text per archive (MB) |
| `--name units` | archive name prefix: `units` for packages, `bundle-units` for bundles (matching finds them by it) |

**1b. Pack the bundles.** 

```bash
python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/bundles embed_input/ --name bundle-units
```

**1c. Copy to the cluster.** Into the run's input folder on Marvin.

```bash
scp embed_input/*.tgz marvin:~/embed_runs/input/
```

#### On Marvin, from the `hpc-code/` folder

**2. Set up (once).** Creates the Python environment on Marvin.

```bash
bash slurm/setup_env.sh
```

**2. Embed and match, all in one.** Embeds every archive (resubmitting itself at the time limit until all are done), then starts the matching.

```bash
bash slurm/run_all.sh
```

**Upper bound (later).** `MATCH_ARGS` passes extra flags to the matching: here, match the unminified originals (reuses the vectors).

```bash
MATCH_ARGS="--name oracle --queries originals" bash slurm/run_all.sh
```

**Or step by step: one embedding job.** Runs `embed.py run` as one GPU job.

```bash
sbatch slurm/job_embed.slurm \
    --model jina-code-0.5b
```

| Flag | Meaning |
|---|---|
| `--model jina-code-0.5b` | the embedding model |
| `--sample 0.01` | optional: embed 1 % only, print the speed, write nothing (timing test) |
| `--run NAME` | optional: the run name (default: the model name) |
| `--kinds function` | optional: only these unit kinds |

**Progress.** How far each archive of a run is.

```bash
python embed.py status --run jina-code-0.5b
```

**Matching job.** Matches the bundle vectors against the package vectors (when all archives are embedded).

```bash
sbatch slurm/job_match.slurm \
    --run jina-code-0.5b
```

| Flag | Meaning |
|---|---|
| `--run NAME` | the embedding run |
| `--name NAME` | optional: name of this matching (`match/<name>/`) |
| `--tau 0.90` | optional: minimum similarity |
| `--neighbors-from default` | optional: reuse the nearest neighbours of matching `default`; only the scoring is redone |
| `--known-packages` | optional: Aletheia's setting: the packages are given, only their versions are found |

**3. Check the vectors.** Checks that every unit got exactly one vector.

```bash
python helpers/check_outputs.py <unit files folder> <.npz folder>
```

| Flag | Meaning |
|---|---|
| `UNITS NPZ` | the folder with the unit files; the folder with the vectors |

Try the whole chain without a GPU or a model download first: `--model hash-ngram-test` (hashed character
3-grams, for testing only) with `embed.py run` and then `match-and-score/archive/match__archive.py --run <that run> --device cpu`.

## Minified units (less text to embed; the originals stay)

`dataset-constructor/units/minify_units.mjs` writes minified **copies** of the unit files; `work/units/` and
`work/bundle-units/` are never changed. Every unit is minified with Aletheia's own index `minify()`
(`aletheia-preprocessor.mjs`: swc, `compress.unsafe`, es5 target), wrapped in `module(...)` as the index does, so the
package side and the bundle side go through the same transformation as Aletheia's index database.

(First round, kept as history: these folders and `embed_input_min/` were deleted on 2026-12-10. The current units
are in `dataset/top-50/units/`.)

**Minify.** Minified copies of the unit files (Aletheia's swc settings): `--dir IN OUT`.

```bash
node dataset-constructor/units/minify_units.mjs --dir <unit folder> <minified folder>
```

**Pack and copy.** As in step 1 above.

```bash
python detection-methods/embeddings/prepare-marvin-data/pack_units.py <minified folder> embed_input_min/ --part-mb 500
scp embed_input_min/*.tgz marvin:~/embed_runs_min/input/
```

**Run on Marvin in a separate folder.** `EMBED_ROOT`: the cluster folder of the run (input, output, cache); a new folder keeps the earlier run untouched.

```bash
EMBED_ROOT=~/embed_runs_min bash slurm/run_all.sh
```

## Matching and evaluation (`match.py`, on the cluster; archived)

This open-world matcher (packages not given) is not part of the final results; its code is now
`match-and-score/archive/match__archive.py` (still run by `slurm/job_match.slurm`). The final results use the
similarity cache (`match-and-score/simcache.py`) and `match-and-score/eval_aletheia.py`.

Results go to `$EMBED_ROOT/match/<name>/`; read `eval/report.md` first. Every intermediate step is kept so it can
be looked at more closely, or re-scored without searching again (`--neighbors-from`).

1. **Index**: all package unit vectors in one float16 matrix sorted by kind, with each row's package, unit id and
   versions (`match/_index/`, built once per run and reused; `index/rows.npz` decodes row numbers).
2. **Search**: exact cosine top-K (`--k 50`) of every bundle unit among the package units of the same kind, on
   the GPU in blocks (8.85 M rows x 270 k queries is minutes on an A100). `--dims 256` uses the Matryoshka
   prefix; `--cross-kind` searches all kinds together. Saved: `neighbors/<bid>.npz` (rows, similarities).
3. **Evidence per unit and package**: the best similarity. Candidates: packages with similarity >= `--tau` and
   within `--delta` of the unit's best. Unit weight = specificity (idf over its number of candidate packages,
   the TF-IDF weighting of BinCoFer) x size (log tokens, full at `--full-tokens`): a tiny helper found in 40
   packages says little, a long function found in one says a lot.
4. **Area**: a vote counts fully only when another unit within `--window` positions of the bundle votes for the
   same package, else x `--lone` (bundlers keep a module's code together; LibAM's area matching uses the call
   graph for the same purpose).
5. **Explain-away**: each unit is credited to its strongest candidate package (iterated), so a package that only
   shares code with the true one (lodash vs lodash-es vs lodash.isequal) loses those units. Package score =
   sum of weight x similarity x area over its credited units; reported at `--min-score` and `--min-units`.
6. **Versions**: for each scored package, the exact similarity of its credited units to ALL its units, maximum per
   version, version score = sum of weight x that maximum (ties broken by exact text matches). Output: ranked
   versions and the set tied for best (inclusion match, as in DEBUN; versions with identical code cannot be told
   apart).
7. **Evaluation** against each bundle's ground truth (`meta.json`, only packages that are indexed) and, per unit,
   the source map: package precision/recall/F1 at the threshold and over all thresholds (`packages_pr.csv`,
   average precision), version exact and inclusion accuracy (`versions.csv`), unit accuracy@1, recall@K and MRR
   by kind and by whether the unit's original text is in the package units (`units_by_kind.csv`), per bundle
   (`bundles.csv`), per unit (`units/<bid>.csv`), per bundle package/version scores (`packages/<bid>.json`).

**Threshold sweep** (`--sweep`, the default of `run_all.sh`): every combination of `--sweep-tau`, `--sweep-delta`,
`--sweep-window`, `--sweep-lone` (scoring) and `--sweep-min-score`, `--sweep-min-units` (which packages are
reported) is scored on the saved neighbours, without searching again (1,728 settings by default). Results in
`sweep/`: `grid.csv` (precision, recall, F1, macro F1, AP and unit credit accuracy of every setting),
`sensitivity.csv` (best F1 per value of each setting), `report.md`. The settings are chosen by 5-fold
cross-validation over bundles (`cv.csv`: for each fold the best setting on the other bundles, measured on the
fold), which gives an honest estimate; then the full matching (versions, units, eval/) runs with the setting that
is best on all bundles. Run a sweep later on an earlier search with
`--name sweep --sweep --neighbors-from default`.

`--queries originals` matches the unminified originals instead (what an ideal "un-minifier" would give): an upper
bound that separates the cost of minification from the cost of the matching.

Resuming, time-limit handling, the vector cache and the run folders work as in the original (see
`slurm/job_embed.slurm`): submit the same command again to continue. A run refuses to continue with another model,
window or `--kinds`; use a new `--run` name for that.

## Code layout

Paths relative to `hpc-code/` unless they start with `run-embeddings/`.

| Path | Changed? | What it does |
| --- | --- | --- |
| `../../dataset-constructor/units/minify_units.mjs` | new | minified copies of the unit files (Aletheia index minify) |
| `prepare-marvin-data/pack_units.py` | new | packs `*.units.jsonl` / bundle units into input archives |
| `match-and-score/archive/match__archive.py`, `slurm/job_match.slurm`, `slurm/run_all.sh` | new | matching, version ranking, evaluation; one-command chain |
| `models/hash_ngram.py` | new | `hash-ngram-test`: CPU test model, not for results |
| `common/records.py` | new | reads `*.units.jsonl` / `*.bundle.jsonl`; key = unit id (bundle: textId); `--kinds` selects unit kinds |
| `common/writer.py` | new | one `<pkg>.units.<model>.npz` per package: `id`, `kind`, `embedding`, `n_tokens`, `n_chunks` |
| `helpers/check_outputs.py` | new | every selected unit has one vector, in file order, unit length, same id = same vector |
| `embed.py`, `common/archive.py`, `common/run.py` | names only | `.units.jsonl` instead of `.functions.json`, `--kinds` instead of `--text-field` |
| `slurm/job_embed.slurm` | small | optional self-resubmission and match chaining (set by `run_all.sh`) |
| `common/engine.py`, `common/cache.py`, `models/jina_code.py`, `models/hf_base.py` | unchanged | token counting, chunking, batching, cache, jina-code-0.5b |

Result file: `embedding` is float16, L2-normalised, 896 dims (jina-code-0.5b). `n_chunks` > 1 means the text was
longer than the window and its vector is the token-weighted mean of overlapping chunks.

## Known packages: versions only (Aletheia's setting)

Aletheia's no-compartments mode is GIVEN each bundle's packages (the pnpm ground truth) and only finds their
versions. `match.py --known-packages` does the same with the embeddings, without the search over all packages:

**Known packages.** Matching in Aletheia's setting: the packages are given, only the versions are found.

```bash
sbatch slurm/job_match.slurm \
    --run jina-code-0.5b \
    --name known \
    --known-packages \
    --tau 0.8
```

| Flag | Meaning |
|---|---|
| `--run NAME` | the embedding run |
| `--name known` | name of this matching |
| `--known-packages` | packages given, versions only |
| `--tau 0.8` | minimum similarity |

Per bundle and given package: every bundle unit against every version of that package (best similarity of the
unit to a unit of that version); each unit is credited to the given package it matches best (>= `--tau`), weighted
by specificity among the given packages and size; version score = weighted sum over the credited units; detected =
every version tied for the top score. Evaluated per instance (bundle, true package) like Aletheia's
`real_version_detection`: correct (true version among the detected), correct and unique, top-1 exact, correct
major/minor, tied versions. Results: `match/<name>/eval/report.md`, `eval/instances.csv`, `packages/<bundle>.json`.
A version without any unit in the unit files is not in the index (e.g. hls.js 1.7.4 with the readable-file units).

## Adding a new set of units without embedding everything again (delta)

For units re-extracted differently (e.g. with Aletheia's file selection, `dataset-constructor/units/extract_units_aletheia.mjs`),
only texts never embedded before are embedded; every vector is keyed by the textId of its minified text, so an
identical text reuses the existing vector. On your machine (no embeddings needed there, only the unit files that
were uploaded before):

**Pack only what is new.** Packs only the functions the existing run has never embedded.

```bash
python detection-methods/embeddings/prepare-marvin-data/delta_units.py \
    --tag af \
    --out embed_input_af \
    --new dataset/top-50/units/after-min/packages dataset/top-50/units/before-min/bundles \
    --embedded embed_input_af/*.tgz
```

| Flag | Meaning |
|---|---|
| `--tag af` | short name of the new set |
| `--out DIR` | where the archives go |
| `--new DIR ...` | folders of the new unit files |
| `--embedded ...` | what the run already embedded: its input archives or unit folders |

**Copy to the cluster.** 

```bash
scp embed_input_af/*.tgz <marvin>:~/embed_runs_min/input/
```

It writes `delta-af-partNNN.tgz` (only the new texts, once each), `units-af-partNNN.tgz` and
`bundle-units-af-partNNN.tgz` (the whole new set WITHOUT text: `"text": null, "textCached": true`) and
`delta-af.json` (counts). On Marvin:

**Embed the new functions.** On Marvin. `EMBED_ROOT`: the run's folder; `TAG`: the tag given to `delta_units.py`.

```bash
cd ~/aletheia/embeddings && EMBED_ROOT=~/embed_runs_min TAG=af bash slurm/run_delta.sh
```

GPU shard jobs embed only `delta-af` into the run's cache (`_cache/shard-af-I-of-N/`; the earlier shards are not
touched), one job writes the outputs of the new set from the cache (it stops with an error if a text-free unit has
no vector), then matching runs on `--pkg-prefix units-af --bundle-prefix bundle-units-af` (default
`--known-packages`). The earlier archives, outputs and matchings stay as they are.
