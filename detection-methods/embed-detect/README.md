# Unit embeddings (extension, not part of Aletheia)

Embeds the units built by `dataset-constructor/units/` (`<pkg>.units.jsonl`, see
`detection-methods/aletheia/tools/README.md`): every unique function, top-level object/array literal, regular expression, class outline and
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

```bash
# 1) on your machine: pack the extracted units (whole files per archive), package units AND bundle units
python detection-methods/embed-detect/pack_units.py results/top-50/aletheia-first-run/units embed_input/ --part-mb 500
python detection-methods/embed-detect/pack_units.py results/top-50/aletheia-first-run/bundle-units embed_input/ --name bundle-units
scp embed_input/*.tgz marvin:~/embed_runs/input/

# 2) on Marvin, from the detection-methods/embed-detect/ folder: everything in one command (embedding resubmits itself at the
#    time limit until all archives are done, then the matching + evaluation job is submitted)
bash slurm/setup_env.sh                                                  # once
bash slurm/run_all.sh
MATCH_ARGS="--name oracle --queries originals" bash slurm/run_all.sh     # later: upper bound (reuses vectors)

# or step by step
sbatch slurm/job_embed.slurm --model jina-code-0.5b --sample 0.01        # timing test, writes no results
sbatch slurm/job_embed.slurm --model jina-code-0.5b                      # all archives in input/
sbatch slurm/job_embed.slurm --model jina-code-0.5b --run functions-only --kinds function
python embed.py status --run jina-code-0.5b

sbatch slurm/job_match.slurm --run jina-code-0.5b                        # when all archives are done
sbatch slurm/job_match.slurm --run jina-code-0.5b --name t90 --tau 0.90 --neighbors-from default  # re-score only

# 3) check unpacked results against the input
python check_outputs.py <folder with *.units.jsonl / *.bundle.jsonl> <folder with the .npz files>
```

Try the whole chain without a GPU or a model download first: `--model hash-ngram-test` (hashed character
3-grams, for testing only) with `embed.py run` and then `match.py --run <that run> --device cpu`.

## Minified units (less text to embed; the originals stay)

`dataset-constructor/units/minify_units.mjs` writes minified **copies** of the unit files; `work/units/` and
`work/bundle-units/` are never changed. Every unit is minified with Aletheia's own index `minify()`
(`aletheia-preprocessor.mjs`: swc, `compress.unsafe`, es5 target), wrapped in `module(...)` as the index does, so the
package side and the bundle side go through the same transformation as Aletheia's index database.

(First round, kept as history: these folders and `embed_input_min/` were deleted on 2026-12-10. The current units
are in `dataset/top-50/units/`.)

```bash
node dataset-constructor/units/minify_units.mjs --dir results/top-50/aletheia-first-run/bundle-units results/top-50/aletheia-first-run/bundle-units-min
node dataset-constructor/units/minify_units.mjs --dir results/top-50/aletheia-first-run/units        results/top-50/aletheia-first-run/units-min
python detection-methods/embed-detect/pack_units.py results/top-50/aletheia-first-run/units-min embed_input_min/ --part-mb 500
python detection-methods/embed-detect/pack_units.py results/top-50/aletheia-first-run/bundle-units-min embed_input_min/ --name bundle-units
scp embed_input_min/*.tgz marvin:~/embed_runs_min/input/
# on Marvin: a separate root, so the original run is untouched
EMBED_ROOT=~/embed_runs_min bash slurm/run_all.sh
```

- Same file names and row ids as the originals (a vector still traces back through `id` to the original unit's
  `where`). `textId` = kind letter + sha256 of the **minified** text is the embedding key, so units that only
  differ in formatting or local style are embedded once. Package copies drop `where` (it is in the original line).
- Fields added: `origBytes`, `minified` (wrapper used: `expr`, `member`, `class-member`, `decl`,
  `export-default`, or `false` = kept as it is: did not parse alone, larger than 4 MB, or crashed swc).
- Wrappers: `module((x))` for expressions/functions/classes/assignments, `module({x})` for object members,
  `module(class{x})` for class members, `var a=…` and `export default …` are minified without the keyword and
  printed back with it. `⟨fn⟩` holes are swapped for a call swc keeps and restored. swc's es5 helpers
  (`_type_of`, …) printed before the module are dropped, the calls to them stay.
- swc panics on a few inputs (Rust abort); minifying runs in child processes and such a unit keeps its text.
- Resumable: finished output files are skipped, a run writes `<file>.tmp` and renames it at the end.

## Matching and evaluation (`match.py`, on the cluster)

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

| Path | Changed? | What it does |
| --- | --- | --- |
| `../dataset-constructor/units/minify_units.mjs` | new | minified copies of the unit files (Aletheia index minify) |
| `pack_units.py` | new | packs `work/units/*.units.jsonl` / `work/bundle-units/*` into input archives |
| `match.py`, `slurm/job_match.slurm`, `slurm/run_all.sh` | new | matching, version ranking, evaluation; one-command chain |
| `models/hash_ngram.py` | new | `hash-ngram-test`: CPU test model, not for results |
| `common/records.py` | new | reads `*.units.jsonl` / `*.bundle.jsonl`; key = unit id (bundle: textId); `--kinds` selects unit kinds |
| `common/writer.py` | new | one `<pkg>.units.<model>.npz` per package: `id`, `kind`, `embedding`, `n_tokens`, `n_chunks` |
| `check_outputs.py` | new | every selected unit has one vector, in file order, unit length, same id = same vector |
| `embed.py`, `common/archive.py`, `common/run.py` | names only | `.units.jsonl` instead of `.functions.json`, `--kinds` instead of `--text-field` |
| `slurm/job_embed.slurm` | small | optional self-resubmission and match chaining (set by `run_all.sh`) |
| `common/engine.py`, `common/cache.py`, `models/jina_code.py`, `models/hf_base.py` | unchanged | token counting, chunking, batching, cache, jina-code-0.5b |

Result file: `embedding` is float16, L2-normalised, 896 dims (jina-code-0.5b). `n_chunks` > 1 means the text was
longer than the window and its vector is the token-weighted mean of overlapping chunks.

## Known packages: versions only (Aletheia's setting)

Aletheia's no-compartments mode is GIVEN each bundle's packages (the pnpm ground truth) and only finds their
versions. `match.py --known-packages` does the same with the embeddings, without the search over all packages:

```bash
sbatch slurm/job_match.slurm --run jina-code-0.5b --name known --known-packages --tau 0.8
```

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

```bash
python detection-methods/embed-detect/delta_units.py --tag af --out embed_input_af \
    --new      dataset/top-50/units/after-min/packages dataset/top-50/units/before-min/bundles \
    --embedded embed_input_af/*.tgz
scp embed_input_af/*.tgz <marvin>:~/embed_runs_min/input/
```

It writes `delta-af-partNNN.tgz` (only the new texts, once each), `units-af-partNNN.tgz` and
`bundle-units-af-partNNN.tgz` (the whole new set WITHOUT text: `"text": null, "textCached": true`) and
`delta-af.json` (counts). On Marvin:

```bash
cd ~/aletheia/embeddings && EMBED_ROOT=~/embed_runs_min TAG=af bash slurm/run_delta.sh
```

GPU shard jobs embed only `delta-af` into the run's cache (`_cache/shard-af-I-of-N/`; the earlier shards are not
touched), one job writes the outputs of the new set from the cache (it stops with an error if a text-free unit has
no vector), then matching runs on `--pkg-prefix units-af --bundle-prefix bundle-units-af` (default
`--known-packages`). The earlier archives, outputs and matchings stay as they are.
