# common

The embedding engine, independent of the model. Used by `../embed.py`.

| File | What it does |
|---|---|
| `records.py` | reads the unit files and collects the unique texts to embed |
| `archive.py` | finds the unit files of a run (unpacks the archives safely) |
| `engine.py` | the embedding loop: token counting, chunking, batching, out-of-memory fallback |
| `cache.py` | saves vectors in parts while the job runs, so a stopped job can resume |
| `writer.py` | writes one vector file per input file (`<pkg>.units.<model>.npz`) |
| `run.py` | a named run: its folders, settings check and progress |
