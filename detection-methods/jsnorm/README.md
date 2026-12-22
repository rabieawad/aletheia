# JSNorm (normalised text)

**Folder layout at a glance:** [`FOLDER_LAYOUT.pdf`](FOLDER_LAYOUT.pdf) (one page, a picture of the folders).

**Idea.** The same function looks different in a package and in a bundle: the bundler renames variables, rewrites
`true` as `!0`, `===` as `==`, and so on. JSNorm undoes these differences: it rewrites every function into one
canonical form (locals become `v0, v1, …`, literals and operators are written one way, inner functions are folded).
Two functions are then compared as text: the share of 3-token sequences they have in common (Dice similarity, 1 =
identical). The versions whose functions match the bundle's functions best are the answer.

**Result** (patch correct, no compartments): real websites 89.6 %, top-50 lab bundles 85.2 % (Aletheia: 74.2 %, 69.8 %).

## Folders

| Folder | What | Read first |
|---|---|---|
| `run-jsnorm/` | our code: normalise, compare, match and score (files below) | ⭐ |
| `indexes/<dataset>/` | normalised text of every package and bundle function, and the similarity caches. See [`indexes/README.md`](indexes/README.md) | |
| `runs/<run>/` | one folder per experiment; results in `match/eval*/report.md` | |

Inside `run-jsnorm/`:

| File / folder | What it does | Read first |
|---|---|---|
| `jsnorm.mjs` | **the normaliser**: one function in, its canonical text out (the rules are listed at the top) | ⭐ |
| `detect.py` | **detect:** normalises every function and compares every bundle function with every package function; keeps the best similarity per version (the *similarity cache*) | ⭐ |
| `evaluate.py` | **evaluate:** chooses the versions and scores them with Aletheia's metric (runs `match-and-score/eval_aletheia.py`) | ⭐ |
| `match-and-score/` | the code every method shares (a copy, see [`detection-methods/match-and-score/`](../match-and-score/README.md)) | |
| `helpers/jsnorm_pack.py` | compact storage of a normalised index (optional) | |

## Runs

| Run | Dataset | Reported |
|---|---|---|
| `debun-exp` | real websites; swc minification on both sides before JSNorm (the *experimental* setting, fewer ties) | **yes** |
| `top-50` | top-50 lab bundles | **yes** |
| `top-50-<variant>` | the same bundles built with 7 other bundler settings (esbuild, rollup, webpack; minified or not) | **yes** (bundler study) |
| `debun-plain` | real websites, without the swc step | comparison |
| `debun-exp-allkinds` | functions plus objects, arrays, regexes, classes | side study |
| `debun-dedup`, `top-50-dedup`, `debun-maskver`, `debun-v2` | de-duplicated index; version strings masked; a second index version | side studies |
| `top-50-bundler-study-original`, `top-50-raw-esbuild-nomin` | checks for the bundler study | side studies |
| `smoke-exp` | a tiny run used for testing | no |

## Running

**1. Detect.** Normalises every package and bundle function with `jsnorm.mjs`, compares them as text, and writes the similarity cache (per bundle: the best similarity of each bundle function to each version).

```bash
python detection-methods/jsnorm/run-jsnorm/detect.py \
    --emb-root <embedding run> \
    --out detection-methods/jsnorm/runs/<run> \
    --pkg-units dataset/top-50/units/after-min/packages \
    --bundle-units dataset/top-50/units/after-min/bundles \
    --jobs 3
```

| Flag | Meaning |
|---|---|
| `--emb-root RUN` | the embedding run whose list of functions and versions is used, so both methods work on the same functions |
| `--out DIR` | the new run folder |
| `--pkg-units DIR` | the folder with the package functions (their texts) |
| `--bundle-units DIR` | the folder with the bundle functions |
| `--jobs 3` | packages processed at the same time (default 4) |
| `--pkg-prefix units` | optional: archive name prefix of the packages in the embedding run (bundles: `--bundle-prefix`) |
| `--topk 30` | optional: candidates compared per bundle function |
| `--dedup` | optional: one entry per distinct normalised text |

**2. Evaluate.** Chooses the versions and scores them with Aletheia's own scoring code. Report: `<run>/match/eval*/report.md`.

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

Settings: only functions of at least 20 normalised tokens are used (why: `results-old/kinds-sweep/JUSTIFICATION.md`);
a bundle function counts for a version if its similarity is at least τ = 0.8.

Note: candidate sampling uses Python's per-process `hash()`, so a rebuild can differ in a few low similarities
(0.001 % of cells, none at or above 0.8); the scores are unchanged.
