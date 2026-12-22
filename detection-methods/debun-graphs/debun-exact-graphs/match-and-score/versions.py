"""Step 3: choose the versions of a package in a bundle, from the bundle's similarity cache (simcache.py).

For each bundle unit q the cache holds M[q, v], its best similarity to a unit of version v, and best[q] = max over v.

1. Which bundle units count (select_units):
     compartments     the units the source map assigns to the package
     no-compartments  the units whose most similar package is this one (within eps)
   in both: best >= tau, only the chosen kinds (functions), at least min_tokens tokens.
2. Which versions are detected (choose):
     intersection         the range of a unit = the versions holding its best match (M[q, v] >= best[q] - eps);
                          detected = the versions in the most ranges (the intersection of all ranges if not empty)
     weight               score(v) = sum over units of size(q) x M[q, v]; detected = the top-scoring versions
     intersection+weight  intersection, then its ties broken by the weight score
   No unit counts: every version is detected (as Aletheia does when everything scores 0).
"""
from __future__ import annotations

import math
import re

import numpy as np

from unit_index import KIND_ID

METHODS = ("intersection", "weight", "intersection+weight")
KIND_SETS = {"all": None, "functions": {KIND_ID["function"]},
             "functions+classes": {KIND_ID["function"], KIND_ID["class"]},
             "no-exports": {i for k, i in KIND_ID.items() if k != "exports"}}


def vkey(v: str) -> list:
    """Sort key of a version: 1.10.0 after 1.9.0."""
    return [int(x) if x.isdigit() else x for x in re.split(r"[.+-]", v)]


def size(ntok: np.ndarray) -> np.ndarray:
    """Weight of a unit by its size: log of its tokens, 1 from 256 tokens on."""
    return np.minimum(1.0, np.log2(1 + ntok.astype(np.float32)) / math.log2(257)).astype(np.float32)


def select_units(d: dict, pkg: str, mode: str, tau: float, eps: float, kinds: str, min_tokens: int) -> np.ndarray:
    best = d["packages"][pkg]["best"]
    if mode == "compartments":
        sel = (d["truth_pkg"] == pkg) & (best >= tau)
    else:
        top = np.stack([x["best"] for x in d["packages"].values()]).max(0)   # best similarity to any package
        sel = (best >= tau) & (best >= top - eps)
    sel &= d["ntok"] >= min_tokens
    if KIND_SETS[kinds] is not None:
        sel &= np.isin(d["kind"], list(KIND_SETS[kinds]))
    return np.flatnonzero(sel)


def top(scores: np.ndarray) -> np.ndarray:
    """The positions tied for the top score (up to float rounding)."""
    m = scores.max()
    return np.flatnonzero(scores >= m - 1e-6 * max(1.0, abs(m)))


def choose(M: np.ndarray, best: np.ndarray, w: np.ndarray, method: str, eps: float) -> np.ndarray:
    """Detected versions (column numbers of M) from the selected units' rows M, best and size weights w."""
    every = np.arange(M.shape[1])
    if not len(M):
        return every
    if method == "weight":
        return top((w[:, None] * M).sum(0))
    in_range = M >= (best - eps)[:, None]               # units x versions
    in_range = in_range[in_range.any(1)]                # (a unit's best version may be outside the matched database)
    if not len(in_range):
        return every
    count = in_range.sum(0)
    keep = every[count == count.max()]
    if method == "intersection+weight" and len(keep) > 1:
        keep = keep[top((w[:, None] * M[:, keep]).sum(0))]
    return keep


def detect_versions(d: dict, pkg: str, mode: str, tau: float, eps: float = 1e-3, kinds: str = "functions",
                    min_tokens: int = 20, method: str = "intersection", allowed: set | None = None):
    """(the package's versions in version order, the detected ones). allowed: the only versions that exist (the
    matched database); the others are removed before anything else."""
    x = d["packages"][pkg]
    order = sorted((i for i, v in enumerate(x["versions"]) if allowed is None or v in allowed),
                   key=lambda i: vkey(x["versions"][i]))
    versions = [x["versions"][i] for i in order]
    q = select_units(d, pkg, mode, tau, eps, kinds, min_tokens)
    det = choose(x["M"][q][:, np.asarray(order, dtype=np.int64)], x["best"][q], size(d["ntok"][q]), method, eps)
    return versions, [versions[i] for i in det]
