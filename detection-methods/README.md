# Detection methods

One folder per method, each **self-contained**: it runs with nothing but its own folder, `dataset/` (the input data)
and the project's Python (`.venv/`) and Node (`.deps/node/`). It imports no code and reads no file of another method,
and nothing in `results-old/`.

Every method folder has the same parts:

| Part | What | In git |
|---|---|---|
| code | the method itself | yes |
| `shared/` | its own copy of the code all similarity methods share (see below) | yes |
| `indexes/<dataset>/` | what it matches bundles against (fingerprints, normalised units, embeddings, graphs, similarity caches), plus copies of what it compares with: `aletheia-detections/<set>/` (Aletheia's results, for the matched database and the head-to-head scores) | no (README only) |
| `runs/<run>/` | one folder per run: links into `indexes/`, the files a run reads (lineages, specificity caches), and what the run writes (`match/eval*/report.md`, `summary.json`) | no |

| Folder | Method | Runs |
|---|---|---|
| `aletheia/` | **Aletheia** (Swierzy et al.): `aletheia-code/` = the authors' code, never modified (checked by `tools/verify.py`); `tools/` = running it by hand (index, detect, evaluate). Configs: `configs/top-50/aletheia[-<variant>].yaml` | `top-50`, `top-50-<variant>` (7 bundler variants), `debun`: `detections/<bundle>/`, `results/` |
| `jsnorm/` | **JSNorm**: normalise each function (`jsnorm.mjs`), compare by 3-gram Dice similarity (`textcache.py`). `pkg-detect/` = package detection on JSNorm's units (which libraries are in a bundle at all; a side study) | `top-50`, `top-50-<variant>`, `debun-exp` (the reported DEBUN setting), other settings, `pkg-detect-debun`, `pkg-detect-top-50` |
| `embed-detect/` | **Code embeddings** (jina-code-0.5b on Marvin): embed units (`embed.py`), contrastive fine-tuning (`contrastive/`) | `top-50`, `top-50-eval-<variant>`, `debun` |
| `debun/` | **DEBUN graphs**: `upstream/` = the authors' tool (ORIGINAL), `tool/` = its build, `version-detection/` = our adaptation (exact graphs `pogcache.py`, Weisfeiler-Lehman `graphcache.py`, DEBUN's own rules `eval_debun.py`, scoring `pog_eval.py`). `indexes/<dataset>/instances/` = the instance definition (bundles, units, ground truth, versions), a copy of JSNorm's caches, so both score the same instances | `debun`, `debun-exp`, `debun-wl`, `top-50`, `top50-exp`, `top50-wl`, `bundlers-[wl-]<variant>` |

## Shared code and copied data

`shared/` here is the **master**; `jsnorm/shared/`, `embed-detect/shared/` and `debun/version-detection/shared/` are
copies (see `shared/README.md`). Edit the master only, then:

```bash
python detection-methods/sync_shared.py           # copy code and data into every method, then check
python detection-methods/sync_shared.py --check   # copies identical, Aletheia's notebook unchanged, scoring = Aletheia's
```

It also copies the data methods compare with: Aletheia's results (`aletheia/runs/<run>/detections/*/result.*.json` →
`<method>/indexes/<dataset>/aletheia-detections/<set>/`) and the graphs' instances (JSNorm's similarity caches →
`debun/indexes/<dataset>/instances/<set>/`). After re-running Aletheia or JSNorm, run it again.

Aletheia does not use `shared/`: it scores itself with its own `tools/evaluate.py`; `shared/aletheia_score.py` is a
verbatim copy of those functions, so every method is scored exactly as Aletheia is.

## Running (from the repository root)

```bash
python detection-methods/aletheia/tools/detect.py   --config configs/top-50/aletheia.yaml
python detection-methods/aletheia/tools/evaluate.py --config configs/top-50/aletheia.yaml
python detection-methods/jsnorm/shared/eval_aletheia.py --root detection-methods/jsnorm/runs/top-50 \
    --aletheia detection-methods/jsnorm/indexes/top-50/aletheia-detections/original \
    --matched --sweep-tokens 20 --sweep-births off --tau 0.8
python detection-methods/debun/version-detection/pog_eval.py --root detection-methods/debun/runs/debun-exp \
    --aletheia detection-methods/debun/indexes/debun/aletheia-detections/original
python detection-methods/jsnorm/pkg-detect/pkgdetect.py
```

The results reported so far (before 19 December 2026) are in `results-old/` (see its README); every one of them was
re-run from here and gave identical numbers.
