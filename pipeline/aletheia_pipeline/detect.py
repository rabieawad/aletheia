"""Version detection with dolospy: reproduces what the identify.mjs server did for the published drivers
(aletheia_speed_eval*.py, the scripts the authors ran). The published identify.mjs cannot serve those results
(missing endpoint, Dolos-JS index reader); see CODE_MAP.md item 1.

Output format follows what the original notebooks (lab-/real-aletheia.ipynb) consume:
    {"id", "groundTruth": [...], "similarities": {pkg: {version: {"covered", "leftTotal", "rightTotal"}}},
     "noCompartments": true (no-compartment mode, or compartment mode without usable compartments)}
plus extra fields for the UI ("mode", "bundler", "detected").
Score (notebook metric): covered / leftTotal = shared fingerprints / fingerprints of the query (bundle side).
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

from .config import Config
from .steps import bundle_dir, packages_in_bundle
from .util import fs_name, write_json


class IndexCache:
    def __init__(self, cfg: Config, dolospy, size: int = 64):
        self.cfg, self.dolospy, self.size = cfg, dolospy, size
        self.cache: collections.OrderedDict = collections.OrderedDict()

    def get(self, pkg: str):
        if pkg in self.cache:
            self.cache.move_to_end(pkg)
            return self.cache[pkg]
        path = self.cfg.index_dir / f"{fs_name(pkg)}.index.json"
        ix = self.dolospy.Index.deserialize(path.read_text()) if path.exists() else None
        self.cache[pkg] = ix
        if len(self.cache) > self.size:
            self.cache.popitem(last=False)
        return ix


def _pairs_to_dict(pairs) -> dict:
    return {p.right: {"covered": p.covered, "leftTotal": p.leftTotal, "rightTotal": p.rightTotal} for p in pairs}


def _score(s: dict) -> float:
    # identical to the metric() redefined in the original notebooks
    return s["covered"] / s["leftTotal"] if s["leftTotal"] > 0 else 0


def best_versions(sims: dict) -> dict:
    out = {}
    for pkg, versions in sims.items():
        if not versions:
            continue
        scores = {v: _score(s) for v, s in versions.items()}
        top = max(scores.values())
        out[pkg] = {"versions": sorted((v for v, sc in scores.items() if sc == top)), "score": top}
    return out


def detect(cfg: Config, bid: str, mode: str, meta: dict, comp: dict, cache: IndexCache, queries: dict) -> dict:
    """queries: {"bundle": code of the whole bundle, "packages": {pkg: compartment code}} (raw or transpiled)."""
    d = bundle_dir(cfg, bid)
    dolospy = cache.dolospy
    result = {"id": bid, "mode": mode, "groundTruth": meta.get("groundTruth", []), "similarities": {},
              "bundler": comp.get("bundler"), "bundlers": comp.get("bundlers", []),
              "queryTranspiled": cfg.query_transpile}

    if mode == "compartments":
        packages = queries.get("packages") or {}
        if not comp.get("bundler") or not packages:
            # Same convention as the original results: such entries carry "noCompartments" and are skipped
            # by the compartment evaluation.
            result["noCompartments"] = True
            result["reason"] = comp.get("error") or "no supported bundler / no npm compartments found"
        else:
            for pkg, code in packages.items():
                ix = cache.get(pkg)
                if ix is not None:
                    result["similarities"][pkg] = _pairs_to_dict(ix.matchExternal(code))
    else:
        result["noCompartments"] = True
        tokens = None
        for pkg in packages_in_bundle(meta):
            ix = cache.get(pkg)
            if ix is None:
                continue
            if tokens is None:  # tokenize the whole bundle once, match against each package index
                tokens = dolospy.tokenize(queries["bundle"])
            result["similarities"][pkg] = _pairs_to_dict(ix.matchTokens(tokens))

    result["detected"] = best_versions(result["similarities"])
    write_json(d / f"result.{mode}.json", result)
    return result


def collect_results(cfg: Config, mode: str) -> list[dict]:
    out = []
    for p in sorted(Path(cfg.bundles_dir).glob(f"*/result.{mode}.json")):
        try:
            out.append(json.loads(p.read_text()))
        except json.JSONDecodeError:
            pass
    return out
