"""One output file per input file: <pkg>.units.<model>.npz, one row per unit, keyed by unit id."""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np

from .cache import VectorCache
from .records import FileFunctions


def output_path(input_file: Path, out_dir: Path, model_name: str) -> Path:
    # axios.units.jsonl -> axios.units.jina-code-0.5b.npz
    return out_dir / f"{input_file.name[:-len('.jsonl')]}.{model_name}.npz"


def write_file(ff: FileFunctions, cache: VectorCache, out_path: Path) -> int:
    """Arrays: id (unit id = line in <pkg>.units.jsonl, or "<bundle>#<n>" = line n of <bundle>.bundle.jsonl), kind, embedding (float16, L2-normalised),
    n_tokens, n_chunks (1 = embedded whole)."""
    keys = ff.keys
    tmp = out_path.with_suffix(".tmp")
    with open(tmp, "wb") as fh:
        np.savez(fh,
                 id=np.asarray(ff.ids, dtype=str),
                 kind=np.asarray(ff.kinds, dtype=str),
                 embedding=np.stack([cache.vec[k] for k in keys]) if keys else np.zeros((0, cache.dim), np.float16),
                 n_tokens=np.asarray([cache.n_tokens[k] for k in keys], dtype=np.int32),
                 n_chunks=np.asarray([cache.n_chunks[k] for k in keys], dtype=np.int16))
    os.replace(tmp, out_path)
    return len(keys)
