# slurm

The jobs that run on Marvin. Submit from `hpc-code/`. Most of the time only the two `run_*.sh` scripts are needed.

| File | What it does |
|---|---|
| `setup_env.sh` | **once:** creates the Python environment on Marvin |
| `run_all.sh` | **embed everything**, resubmitting itself at the time limit, then starts matching |
| `run_simcache.sh` | **similarity cache** after embedding, in parallel jobs |
| `run_delta.sh` | embeds only new functions into an existing run |
| `job_embed.slurm`, `job_shard.slurm` | one embedding job; the same split over several GPUs |
| `job_simcache.slurm`, `job_match.slurm` | similarity cache; matching (started by the scripts above) |
| `job_train.slurm`, `job_train_test.slurm` | contrastive fine-tuning; a short test of it |
