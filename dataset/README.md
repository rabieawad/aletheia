# Datasets

All the data the experiments use. The code that built each part is in [`dataset-constructor/`](../dataset-constructor/README.md).
Data only, not in git (except this file).

Every folder was moved here from `projects/` on 2026-12-16 (`projects/` no longer exists; the code names these
places directly). What the methods build from this data is in each method's `detection-methods/<method>/indexes/`, what they find is in `results/`.

| Here | What | Built by | Old place |
|---|---|---|---|
| `top-50/bundles-bundler-variants/original-aletheia-lab-settings/<id>/` | lab bundles (the main lab dataset; see `top-50/bundles-bundler-variants/README.md`): `bundle.js`, `.map`, `meta.json` (ground truth). Aletheia's output per bundle is in `detection-methods/aletheia/runs/top-50/detections/` | `top-packages/make_bundles.py` | `projects/top-50/work-complete/bundles` |
| `top-50/units/` | units of every indexed version and every bundle, `before-min/` and `after-min/` | `units/units.py` | `projects/top-50/work/dataset` |
| `top-50/bundles-bundler-variants/<variant>/` | the lab bundles rebuilt with 8 bundler settings: `<id>.js`, `<id>.js.map`, `<id>.meta.json` (ground truth); every method reads them here, Aletheia too (`detection-methods/aletheia/configs/top-50/aletheia-<variant>.yaml`) | `bundler-variants/build_all.py` | `projects/top-50-bundlers/out/<variant>/input` |
| `top-50/jsnorm/` | JSNorm datasets of top-50 and of each bundler variant, Marvin packs | `jsnorm/` | `projects/jsnorm-exp-dataset/top-50` |
| `debun/zenodo/` | DEBUN-Data download notes | `debun/download_zenodo.sh` | `projects/debun-dataset` |
| `debun/bundles/` | the bundles of DEBUN: the crawled site files (`bundles/<site>/...`), `npm-packages.txt` | `debun/` | `projects/debun/input` |
| `debun/ground-truth-of-bundles/` | per-site and per-file library versions | `debun/bundles-from-websites-extraction/extract_ground_truth.py` | `projects/debun/ground-truth` |
| `debun/bundles-from-websites/` | the 139 crawled files the clean ground truth names (the per-file evaluation), split by Aletheia's bundler detector into `bundler-detected/` (87) and `bundler-not-detected/` (52); evidence checked; `bundle.js` = hard link, `meta.json` = ground truth + bundlers found | `debun/bundles-from-websites-extraction/ground_truth_files.py`, `debun/bundles-from-websites-extraction/check_evidence.py` | — |
| `debun/provenance.csv` | where each library version came from | `debun/dependency-downloader/provenance.py` | `projects/debun/provenance.csv` |
| `debun/units/<work>/` | package units of the DEBUN databases still in use: `work-original` (version detection), `work-units-otherkinds` (package detection), `work-final` (the final database) | `units/units.py`, `debun/` | `projects/debun/<work>/dataset` |
| `debun/jsnorm/` | JSNorm dataset of DEBUN, Marvin pack | `jsnorm/` | `projects/jsnorm-exp-dataset/debun` |
| `top-50/dependencies-of-bundles-downloads/npm/` | every version of the top-50 packages and their dependencies from npm (`mirror/<pkg>@<version>/`, manifests, report), 106 GB; what every index is built from | `top-packages/download_versions.py` | `indexes/top-50/dependencies-of-bundles-downloads` |
| `debun/dependencies-of-bundles-downloads/` | the DEBUN library versions: `npm/`, `cdn/`, `github/`, `repair/` (versions not on npm), `cdn-libs/` (DEBUN's library files per version), 40 GB | `debun/` | `indexes/debun/dependency-downloads` |
| `top-50/units-bundles-bundler-variants/<variant>/` | units of the bundler-variant bundles (`before-min/`, `after-min/`) | `units/units.py` | `results/top-50-bundlers/out/<variant>/work/dataset` |
| `top-50/units-bundles-aletheia/` | bundle units with Aletheia's file selection (kinds for package detection) | `units/units.py` | `results/top-50/aletheia/bundle-units-aletheia` |
| `debun/units-exp/` | DEBUN units after swc (the "exp" setting): `packages/` (package units), `bundles/` (site units), `bundles-src/` (site units before swc); read by JSNorm and the DEBUN graphs | `units/minify_units.mjs` | `results/debun/jsnorm-exp/{_work/src-units,bundles-min,src-bundles}` |
| `contrastive-training/dataset*/` | training data for contrastive fine-tuning of the embedding model: unit pairs (full, capped at 3000, test) | `contrastive/build_dataset.py` | `projects/contrastive/dataset*` |

Fingerprints, pseudo-bundles, embeddings, normalised text, graphs and similarity caches are in each method's
`detection-methods/<method>/indexes/<dataset>/`.
