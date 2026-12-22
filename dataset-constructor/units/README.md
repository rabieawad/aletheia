# dataset-constructor/units

Splits code into **units**, the pieces the embedding and JSNorm methods compare: every function (an inner function's
body becomes `⟨fn⟩` in its parent), and top-level objects, arrays, regexes, class outlines and export lists. Comments,
blank lines and indentation are removed; a package's own version string becomes `"⟨version⟩"`.

| File | What it does | Input | Output |
|---|---|---|---|
| `units.py` | the entry point: runs the scripts below for a config (`packages`, `bundles`, `minify`) | an Aletheia config | the folders below |
| `extract_units.mjs` | the core extractor: units of every version of a package, read from its readable sources (`src/` > `lib/` > `esm/`) | a folder of downloaded versions (`<pkg>@<version>/`) | `<pkg>.units.jsonl`: one line per distinct unit, with every version and place it occurs |
| `extract_units_aletheia.mjs` | the same, from the files Aletheia fingerprints (its `fileSelector()`, or the preprocessor's record with `--selection`) | the same | the same |
| `extract_bundle_units.mjs` | every unit of each bundle, in file order, each with its package and version from the source map | bundles (`bundle.js`, `.map`, `meta.json`) | `<bundle>.bundle.jsonl`, `.originals.jsonl`, `.summary.json` |
| `minify_units.mjs` | minified copies of unit files with Aletheia's own swc settings (what gets embedded) | unit files | the same files, minified |
| `test/` | checks that `extract_units_aletheia.mjs` reads exactly Aletheia's files | | |
| `archive/` | the earlier, longer versions of these scripts (same output, see `archive/README.md`) and a side study | | |

One file per package covers all its versions; one file per bundle. The output goes to `dataset/<name>/units/`:
`before-min/` (as extracted) and `after-min/` (minified), each with `packages/` and `bundles/`.

```bash
python dataset-constructor/units/units.py packages --config detection-methods/aletheia/configs/top-50/aletheia.yaml --mirror <downloads>
python dataset-constructor/units/units.py bundles  --config detection-methods/aletheia/configs/top-50/aletheia.yaml
python dataset-constructor/units/units.py minify   --config detection-methods/aletheia/configs/top-50/aletheia.yaml
node --test dataset-constructor/units/test/extract_units_aletheia.test.mjs
```

Which files of a version are read is set by the config's `units_files`: `preprocessor` (exactly the files of the
pseudo-bundle, recorded while indexing; DEBUN), `aletheia` (`fileSelector()` run again; top-50) or `readable`.
