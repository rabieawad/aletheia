"""Shared pieces of the DEBUN-POG version detection (see REPORT.md).

Datasets: DATASETS[ds] gives the unit files the POG hashes were computed from (hash_all.sh, pog_units.mjs, line by line
in the same order), the truth caches whose bundles, units, packages and version lists are used unchanged, and
Aletheia's results for scoring.

Package database (DEBUN's lib-database.ts, per package): every function unit's POG hash with more than MIN_NODES
nodes, mapped to the versions that contain it; hashCnt[v] = number of distinct such hashes in version v.
Only the versions of the truth caches (the index's versions) are kept.
"""
from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[3]
DEBUN = Path(__file__).resolve().parents[1]   # this method's folder (detection-methods/debun/)
HERE = DEBUN / "runs"   # one folder per run: links to the graph index, outputs
sys.path.insert(0, str(Path(__file__).resolve().parent / "shared"))   # own copy of the shared code (simcache, match, evaluation)
import simcache  # noqa: E402,F401

MIN_NODES = 6   # DEBUN: keep hashes with nodes > 6

DATASETS = {
    "debun": {
        "pkg_units": R / "dataset/debun/units/work-original/before-min/packages",
        "bundle_units": R / "dataset/debun/units-exp/bundles-src",
        "truth": DEBUN / "indexes/debun/instances/exp",
        "pkg_prefix": "units",
        "aletheia": DEBUN / "indexes/debun/aletheia-detections/original",
    },
    "top-50": {
        "pkg_units": R / "dataset/top-50/units/before-min/packages",
        "bundle_units": R / "dataset/top-50/units/before-min/bundles",
        "truth": DEBUN / "indexes/top-50/instances/original",
        "pkg_prefix": "units-complete",
        "aletheia": DEBUN / "indexes/top-50/aletheia-detections/original",
    },
}


def stem_of(pkg: str) -> str:
    return pkg.replace("/", "+")


def _lines(path: Path):
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield line


def aligned(units: Path, pogs: Path):
    """(unit record, pog record) pairs: pog_units.mjs writes one line per non-blank unit line, in order."""
    a, b = _lines(units), _lines(pogs)
    for ul, pl in zip(a, b, strict=True):
        yield ul, json.loads(pl)


def as_list(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


def package_db(ds: str, pkg: str, versions: list[str]) -> dict:
    """{"versions", "hashCnt" (per version), "hv": {hash: sorted version indices}} for the given versions; cached."""
    cfg = DATASETS[ds]
    out = HERE / ds / "db" / f"{stem_of(pkg)}.json"
    if out.exists():
        db = json.loads(out.read_text())
        if db["versions"] == versions:
            return db
    vpos = {v: i for i, v in enumerate(versions)}
    hv: dict[str, set] = {}
    for ul, p in aligned(cfg["pkg_units"] / f"{stem_of(pkg)}.units.jsonl",
                         HERE / ds / "hashes/packages" / f"{stem_of(pkg)}.pog.jsonl"):
        if not p["hash"] or p["nodes"] <= MIN_NODES:
            continue
        r = json.loads(ul)
        assert r["id"] == p["id"], (pkg, r["id"], p["id"])
        idx = {vpos[v] for v in as_list(r["versions"]) if v in vpos}
        if idx:
            hv.setdefault(p["hash"], set()).update(idx)
    cnt = np.zeros(len(versions), np.int64)
    for s in hv.values():
        cnt[list(s)] += 1
    db = {"versions": versions, "hashCnt": cnt.tolist(), "hv": {h: sorted(s) for h, s in hv.items()}}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(db))
    return db


def bundle_pogs(ds: str, bid: str) -> dict[str, tuple[str | None, int]]:
    """unit id -> (POG hash, nodes) of one bundle's units."""
    cfg = DATASETS[ds]
    res = {}
    for ul, p in aligned(cfg["bundle_units"] / f"{bid}.bundle.jsonl", HERE / ds / "hashes/bundles" / f"{bid}.pog.jsonl"):
        res[p["id"]] = (p["hash"], p["nodes"])
    return res
