# models

One adapter per embedding model. To add a model, write an adapter and register it in `__init__.py`.

| File | What it does |
|---|---|
| `jina_code.py` | **the model used**: jina-code-embeddings-0.5b |
| `hf_base.py` | shared code for Hugging Face models (tokenizer, pooling, precision) |
| `base.py` | the interface every adapter implements |
| `hash_ngram.py` | a tiny test model (no GPU, no download), not for results |
