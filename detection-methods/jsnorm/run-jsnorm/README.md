# run-jsnorm

Our code for JSNorm. See [`../README.md`](../README.md).

| File / folder | What it does |
|---|---|
| `jsnorm.mjs` | **the normaliser**: one function in, its canonical text out (rules listed at the top) |
| `detect.py` | **detect:** normalises every function, compares bundle and package functions, writes the similarity cache |
| `evaluate.py` | **evaluate:** chooses the versions and scores them with Aletheia's metric (runs `match-and-score/eval_aletheia.py`) |
| `match-and-score/` | the code every method shares (a copy) |
| `helpers/jsnorm_pack.py` | optional compact storage of a normalised index |
