# debun/units-builder

The **package units** of DEBUN: the functions of every version of every library, with all sources (npm, cdnjs,
GitHub, repairs) extracted together, so a function found in an npm version and a GitHub tag is one unit listing both.

| File | What it does | Output |
|---|---|---|
| `unify_units.py` | links each version's folder from the run that indexed it, copies that run's file-selection record, and runs the unit extraction (`dataset-constructor/units/`, functions only, exactly the fingerprinted files) | `work-units/dataset/{before,after}-min/packages/<pkg>.units.jsonl` |
| `unify_units_otherkinds.py` | the same for objects, arrays, regexes and classes (an experiment) | `work-units-otherkinds/` |

```bash
.venv/bin/python dataset-constructor/debun/units-builder/unify_units.py
```

Input: the indexed runs in `detection-methods/aletheia/indexes/debun/sources/{npm,cdn,github,repair}/`.
