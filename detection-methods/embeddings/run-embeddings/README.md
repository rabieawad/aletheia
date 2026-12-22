# run-embeddings

The part of the embeddings method that runs on your machine after Marvin. Packing the input for Marvin is in
[`../prepare-marvin-data/`](../prepare-marvin-data/README.md); the GPU part is in [`../hpc-code/`](../hpc-code/README.md).

| File / folder | What it does |
|---|---|
| `evaluate.py` | **4. evaluate:** chooses the versions and scores them with Aletheia's metric (runs `match-and-score/eval_aletheia.py`) |
| `match-and-score/` | the code every method shares (a copy) |
