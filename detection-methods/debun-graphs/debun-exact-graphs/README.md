# debun-exact-graphs

One of the two DEBUN approaches: **identical graphs: a bundle function matches a package function if their graph hashes are equal**. See [`../README.md`](../README.md) for both.

| File / folder | What it does |
|---|---|
| `detect.py` | **detect:** DEBUN's graph of every package and bundle function, then the similarity cache |
| `evaluate.py` | **evaluate:** chooses the versions and scores them with Aletheia's metric |
| `helpers/pog_units.mjs` | calls DEBUN's own code (`../debun-original-code/`) on one function at a time |
| `match-and-score/` | the code all methods share (a copy) |
| `install/` | Node packages DEBUN's code needs (`npm ci` here) |
