# embeddings/prepare-marvin-data

Prepares the input of the embedding runs on **Marvin** (the GPU cluster). Runs on your machine and only packs files
into `.tgz` archives; you then copy them to `<EMBED_ROOT>/input/` on Marvin.

| File | What it does | Output |
|---|---|---|
| `pack_units.py` | packs a units folder (package or bundle units) into archives of about 500 MB | `<name>-partNNN.tgz` |
| `prepare_marvin.py` | DEBUN in one go: links the crawled website files, extracts their functions, packs them with the package units, and adds Aletheia's results on the same files | `units-partNNN.tgz`, `bundle-units-partNNN.tgz`, `aletheia-debun.tgz` |
| `delta_units.py` | packs only the functions an existing run has not embedded yet (its `pack()` is also used by `prepare_marvin.py`) | the same archives, new texts only |

```bash
python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/packages out/
python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/bundles out/ --name bundle-units
.venv/bin/python detection-methods/embeddings/prepare-marvin-data/prepare_marvin.py
```

Next step, on Marvin: `../hpc-code/` (embed, then the similarity cache). After that, back here: `../run-embeddings/`.

Note: `prepare_marvin.py` still reads and writes the old folder `results/debun` (now `results-old/debun/`).
