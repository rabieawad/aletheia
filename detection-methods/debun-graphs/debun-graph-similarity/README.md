# debun-graph-similarity

One of the two DEBUN approaches: **graph similarity: graphs are compared with the Weisfeiler-Lehman kernel (0 to 1), so slightly changed functions still match**. See [`../README.md`](../README.md) for both.

| File / folder | What it does |
|---|---|
| `detect.py` | **detect:** DEBUN's graph of every package and bundle function, then the similarity cache |
| `evaluate.py` | **evaluate:** chooses the versions and scores them with Aletheia's metric |
| `helpers/pog_wl.mjs` | calls DEBUN's own code (`../debun-original-code/`) on one function at a time |
| `match-and-score/` | the code all methods share (a copy) |
| `install/` | Node packages DEBUN's code needs (`npm ci` here) |
