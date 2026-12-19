"""TEST model, not for results: hashed character 3-gram counts, L2-normalised (CPU, numpy only, no download).
Lets the whole pipeline (embed.py -> match.py) be tried on a laptop or a login node in minutes."""
from __future__ import annotations

import zlib

import numpy as np

from .base import Embedder


class HashNgramTest(Embedder):
    name = "hash-ngram-test"
    dim = 256
    max_tokens = 100_000

    def __init__(self, **_):
        pass

    def load(self) -> None:
        pass

    def count_tokens(self, texts):
        return [max(1, len(t) // 4) for t in texts]

    def overhead_tokens(self) -> int:
        return 0

    def split(self, text, window, overlap):
        w, o = window * 4, overlap * 4
        return [text[i:i + w] for i in range(0, max(1, len(text) - o), max(1, w - o))]

    def encode(self, texts):
        out = np.zeros((len(texts), self.dim), np.float32)
        for i, t in enumerate(texts):
            for j in range(max(1, len(t) - 2)):
                out[i, zlib.crc32(t[j:j + 3].encode()) % self.dim] += 1
        n = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(n, 1e-12)

    def describe(self):
        return {"name": self.name, "dim": self.dim, "max_tokens": self.max_tokens, "test_only": True}
