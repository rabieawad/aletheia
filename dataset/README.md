# Datasets

All the data the experiments use. The code that built each part is in [`dataset-constructor/`](../dataset-constructor/README.md).
Data only, not in git (except this file).

Every folder was moved here from `projects/` on 2026-12-16 (`projects/` no longer exists; the code names these
places directly). What the methods build from this data is in each method's `detection-methods/<method>/indexes/`, what they find is in `results/`.

| Here | What | Built by | Old place |
|---|---|---|---|
| `top-50/bundler-variants/original-aletheia-lab-settings/<id>/` | lab bundles (the main lab dataset; see `top-50/bundler-variants/README.md`): `bundle.js`, `.map`, `meta.json` (ground truth). Aletheia's output per bundle is in `detection-methods/aletheia/runs/top-50/detections/` | `top-packages/bundle.py` | `projects/top-50/work-complete/bundles` |
| `top-50/units/` | units of every indexed version and every bundle, `before-min/` and `after-min/` | `units/units.py` | `projects/top-50/work/dataset` |
| `top-50/units-allfiles/` | units from all `.js` files of each version (minified) | `units/extract_all_files.mjs` | `projects/top-50-allfiles/units-min` |
| `top-50/units-allfiles-expjsnorm/` | the same, for the JSNorm experiment | `units/extract_all_files.mjs` | `projects/top-50-allfiles/expjsnorm/units-min` |
| `top-50/bundler-variants/<variant>/` | the lab bundles rebuilt with 8 bundler settings: `<id>.js`, `<id>.js.map`, `<id>.meta.json` (ground truth); every method reads them here, Aletheia too (`configs/top-50/aletheia-<variant>.yaml`) | `bundler-variants/build_all.py` | `projects/top-50-bundlers/out/<variant>/input` |
| `top-50/jsnorm/` | JSNorm datasets of top-50 and of each bundler variant, Marvin packs | `jsnorm/` | `projects/jsnorm-exp-dataset/top-50` |
| `debun/zenodo/` | DEBUN-Data download notes | `debun/download_zenodo.sh` | `projects/debun-dataset` |
| `debun/input/` | the crawled site files used as bundles, `npm-packages.txt` | `debun/` | `projects/debun/input` |
| `debun/ground-truth/` | per-site and per-file library versions | `debun/extract_ground_truth.py` | `projects/debun/ground-truth` |
| `debun/provenance.csv` | where each library version came from | `debun/provenance.py` | `projects/debun/provenance.csv` |
| `debun/units/<work>/` | units of each DEBUN database variant (npm, CDN, GitHub, repaired, hand-picked, final, original selection, ...) | `units/units.py`, `debun/` | `projects/debun/<work>/dataset` |
| `debun/units-allfiles/` | units from all files, raw and minified | `units/extract_all_files.mjs` | `projects/debun/jsnorm-exp-allfiles/units`, `units-min` |
| `debun/jsnorm/` | JSNorm dataset of DEBUN, Marvin pack | `jsnorm/` | `projects/jsnorm-exp-dataset/debun` |
| `debun/jsnorm-dedup/` | DEBUN JSNorm dataset after de-duplication | `jsnorm/jsnorm_dedup.py` | `projects/debun/jsnorm-dataset-dedup` |
| `top-50/dependencies-of-bundles-downloads/npm/` | every version of the top-50 packages and their dependencies from npm (`mirror/<pkg>@<version>/`, manifests, report), 106 GB; what every index is built from | `top-packages/download.py` | `indexes/top-50/dependencies-of-bundles-downloads` |
| `debun/dependency-downloads/` | the DEBUN library versions: `npm/`, `cdn/`, `github/`, `repair/` (versions not on npm), `cdn-libs/` (DEBUN's library files per version), 40 GB | `debun/` | `indexes/debun/dependency-downloads` |
| `top-50/units-bundler-variants/<variant>/` | units of the bundler-variant bundles (`before-min/`, `after-min/`) | `units/units.py` | `results/top-50-bundlers/out/<variant>/work/dataset` |
| `top-50/units-bundles-aletheia/` | bundle units with Aletheia's file selection (kinds for package detection) | `units/units.py` | `results/top-50/aletheia/bundle-units-aletheia` |
| `debun/units-exp/` | DEBUN units after swc (the "exp" setting): `packages/` (package units), `bundles/` (site units), `bundles-src/` (site units before swc); read by JSNorm and the DEBUN graphs | `units/minify_units.mjs` | `results/debun/jsnorm-exp/{_work/src-units,bundles-min,src-bundles}` |
| `contrastive-training/dataset*/` | training data for contrastive fine-tuning of the embedding model: unit pairs (full, capped at 3000, test) | `contrastive/build_dataset.py` | `projects/contrastive/dataset*` |

Fingerprints, pseudo-bundles, embeddings, normalised text, graphs and similarity caches are in each method's
`detection-methods/<method>/indexes/<dataset>/`.
