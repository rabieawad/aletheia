# dataset-constructor/contrastive

Data for **fine-tuning the embedding model**, and the archives the embedding runs on Marvin read.

| File | What it does | Input | Output |
|---|---|---|---|
| `build_dataset.py` | training pairs from package functions only (never bundles): the same function written in several ways (raw, swc, mangled, JSNorm) is a positive pair; other functions, especially similar ones of the same package, are negatives | the JSNorm datasets `dataset/<ds>/jsnorm/dataset/packages/` | `dataset/contrastive-training/` |
| `pack_jsnorm_dataset.py` | a JSNorm dataset folder as archives of normalised functions for Marvin | `dataset/<ds>/jsnorm/dataset/` | `<out>/input/units-partNNN.tgz`, `bundle-units-part001.tgz` |

```bash
python dataset-constructor/contrastive/build_dataset.py --out DIR [--cap N]
python dataset-constructor/contrastive/pack_jsnorm_dataset.py dataset/debun/jsnorm/dataset dataset/debun/jsnorm/marvin
```

The training itself runs on Marvin: `detection-methods/embeddings/hpc-code/contrastive/train.py`.
