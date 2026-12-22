# hpc-code

The part of the embeddings method that runs on the HPC cluster (Marvin, GPU). Copy this folder to Marvin and
submit the jobs from it. The part that runs on your machine is in [`../run-embeddings/`](../run-embeddings/README.md).

| File / folder | What it does |
|---|---|
| `embed.py` | **2. embed:** a vector for every function (resumable) |
| `match-and-score/` | **3. detect:** `simcache.py` builds the similarity cache (shared code, a copy) |
| `slurm/` | the cluster jobs; `slurm/run_all.sh` and `slurm/run_simcache.sh` start everything |
| `common/` | the embedding engine (reading units, batching, caching, writing vectors) |
| `models/` | the model adapters (jina-code-0.5b; a tiny test model) |
| `contrastive/` | fine-tuning the model on our own data |
| `helpers/` | `check_outputs.py` (every function got one vector), `timing_report.py`, `match_intersect.py` (earlier detector, side study) |
| `requirements.txt` | Python packages (installed by `slurm/setup_env.sh`) |
