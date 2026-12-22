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
import subprocess
from pathlib import Path

from .config import Config
from .config import JS_DIR, bundle_dir, detection_dir
from .util import fs_name, log, read_json, write_json


# ---------------- ground truth of a bundle ----------------
def truth_pairs(meta: dict) -> list[tuple[str, str]]:
    """(package, version) from pnpm ground truth, split like common.parse_pnpm_names."""
    out = set()
    for name in meta.get("groundTruth", []):
        for comp in name.split("_"):
            if "@" in comp:
                p = comp.replace("+", "/")
                pkg, ver = p.rsplit("@", 1)
                if pkg:
                    out.add((pkg, ver))
    return sorted(out)


def packages_in_bundle(meta: dict) -> list[str]:
    """Package names for no-compartment matching: pnpm ground truth (as the original no_compartments
    endpoint), otherwise npm names from the source map paths."""
    pkgs = {p for p, _ in truth_pairs(meta)}
    if not pkgs:
        pkgs = {p for p in meta.get("npmLibraries", []) if p and not p.startswith(".")}
    return sorted(pkgs)


# ---------------- the query: compartments, optional transpile, fingerprints ----------------
def compartments(cfg: Config, bid: str) -> dict:
    d = bundle_dir(cfg, bid)
    out = detection_dir(cfg, bid) / "comp.json"
    if not out.exists():
        smap = d / "bundle.js.map"
        subprocess.run(["node", "--max-old-space-size=16000", JS_DIR / "compartments.mjs", d / "bundle.js",
                        smap if smap.exists() else "-", out], check=True, capture_output=True, text=True)
    return read_json(out, {"bundlers": [], "bundler": None, "packages": {}, "error": "missing"})


def queries(cfg: Config, bid: str, comp: dict) -> dict:
    """What gets matched: the whole bundle and each compartment, optionally run through the original swc
    transpilation first (config query_transpile, see js/transpile.mjs)."""
    d = bundle_dir(cfg, bid)
    q = {"bundle": (d / "bundle.js").read_text(errors="replace"), "packages": dict(comp.get("packages") or {})}
    if not cfg.query_transpile:
        return q
    cached = detection_dir(cfg, bid) / "comp.swc.json"
    if not cached.exists():
        tin = detection_dir(cfg, bid) / "transpile.in.json"
        write_json(tin, q)
        try:
            subprocess.run(["node", "--max-old-space-size=16000", JS_DIR / "transpile.mjs", tin, cached],
                           check=True, capture_output=True, text=True)
        finally:
            tin.unlink(missing_ok=True)
    t = read_json(cached, {})
    if t.get("errors"):
        log.warning("%s: swc failed for %s (raw code used, as the original preprocessor does)", bid,
                    ", ".join(t["errors"]))
    return {"bundle": t.get("bundle") or q["bundle"], "packages": t.get("packages") or q["packages"]}


def write_fingerprints(cfg: Config, bid: str, q: dict, dolospy):
    """Save the winnowed fingerprints of exactly what is matched: the whole bundle and each compartment."""
    d = detection_dir(cfg, bid)
    ix = dolospy.Index(cfg.k, cfg.w)
    ix.addToGroup("bundle", q["bundle"])
    for pkg, code in sorted(q["packages"].items()):
        ix.addToGroup(f"compartment:{pkg}", code)
    data = json.loads(ix.serialize())
    data["queryTranspiled"] = cfg.query_transpile
    (d / "fingerprints.json").write_text(json.dumps(data))


def drop_compartments(cfg: Config, bid: str):
    for name in ("comp.json", "comp.swc.json", "transpile.in.json"):
        (detection_dir(cfg, bid) / name).unlink(missing_ok=True)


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
    d = detection_dir(cfg, bid)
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
    for p in sorted(Path(cfg.detections_dir).glob(f"*/result.{mode}.json")):
        try:
            out.append(json.loads(p.read_text()))
        except json.JSONDecodeError:
            pass
    return out
