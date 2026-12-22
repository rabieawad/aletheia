"""The similarity cache: all similarities the version choice needs, computed once per bundle and saved.

For every bundle and every package of its ground truth that is indexed (the packages are given, as in Aletheia),
cosine similarity of each bundle unit to the package units of the same kind:
  M[q, v]   best similarity of bundle unit q to any unit of version v (0: v has no unit of that kind)
  best[q]   best similarity of unit q to the package (= max over v of M[q, v])
  row[q]    the index row of the package unit that gave best[q] (-1: none)

Output: <root>/match/simcache-<pkg prefix>/<bundle>.npz, with
  unit_id, kind (KIND_ID), ntok, truth_pkg, truth_ver (the unit's package and version by the source map, "" if none),
  packages, and per package j: M_j (float16), best_j (float16), row_j (int32), versions_j; meta (json)
and cache.json (index, settings, bundles done). Read one with load().

  python simcache.py index --root <run>              build the package index (once, before parallel shards)
  python simcache.py build --root <run> [--shard 3/8] [--bundles a,b] [--force]   (resumable)
  python simcache.py check --root <run>              sizes and counts
  python simcache.py timing --root <run>             time spent and number of similarities computed
JSNorm and the DEBUN graphs write the same files with their own similarity (text, graph), so everything after this
step is the same for every method.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import re
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from unit_index import KINDS, Index, build_index, load_bundles  # noqa: E402

log = logging.getLogger("simcache")
PAIRS = 60_000_000   # similarities held at once (x 4 bytes)
QBLOCK = 4096        # bundle units per block


def index_dir(root: Path, run: str, prefix: str) -> Path:
    """match/_index/<run>_<prefix>_<kinds>k_<hash of the settings> (the name existing runs already use)."""
    key = {"run": run, "pkg_prefix": prefix, "kinds": list(KINDS), "skip_packages": []}
    h = hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:10]
    return root / "match" / "_index" / re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{run}_{prefix}_{len(KINDS)}k_{h}")


def cache_dir(root: Path, pkg_prefix: str, bundle_prefix: str) -> Path:
    """match/simcache-<pkg prefix>; bundles of another bundler (bundle-units-<name>) get simcache-<pkg prefix>--<name>."""
    other = bundle_prefix.startswith("bundle-units-") and bundle_prefix != "bundle-units-complete"
    extra = bundle_prefix[len("bundle-units-"):] if other else ""
    return root / "match" / (f"simcache-{pkg_prefix}" + (f"--{extra}" if extra else ""))


def unit_vectors(x) -> np.ndarray:
    x = np.asarray(x, dtype=np.float32)
    x /= np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
    return x


def package_sims(index: Index, p: int, Q: np.ndarray, qkind: np.ndarray):
    """M (bundle units x versions of package p), best and row, for the normalised bundle vectors Q."""
    v0 = int(index.pkg_ver_start[p])
    M = np.zeros((len(Q), index.n_versions(p)), np.float32)
    best = np.full(len(Q), -2.0, np.float32)
    row = np.full(len(Q), -1, np.int64)
    rows = index.rows_of_package(p)
    for k in np.unique(qkind):                                   # units are only compared with units of their kind
        qs, rs = np.flatnonzero(qkind == k), rows[index.row_kind[rows] == k]
        if not len(rs):
            continue
        nver = (index.ver_ptr[rs + 1] - index.ver_ptr[rs]).astype(np.int64)   # versions per package unit
        for q0 in range(0, len(qs), QBLOCK):
            qi = qs[q0:q0 + QBLOCK]
            step = max(1, int(PAIRS // (len(qi) * (1 + nver.mean()))))
            for r0 in range(0, len(rs), step):
                rc, cnt = rs[r0:r0 + step], nver[r0:r0 + step]
                S = Q[qi] @ unit_vectors(index.emb[rc]).T          # bundle units x package units
                # best package unit of each bundle unit
                a = S.argmax(1)
                s = S[np.arange(len(qi)), a]
                better = s > best[qi]
                best[qi[better]], row[qi[better]] = s[better], rc[a[better]]
                # each package unit counts for all its versions: per version the maximum over its units
                pos = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt) + np.repeat(index.ver_ptr[rc], cnt)
                ver = index.ver_idx[pos].astype(np.int64) - v0     # one entry per (package unit, version) pair
                col = np.repeat(np.arange(len(rc)), cnt)
                o = np.argsort(ver, kind="stable")
                ver, col = ver[o], col[o]
                first = np.flatnonzero(np.r_[True, ver[1:] != ver[:-1]])
                per_version = np.maximum.reduceat(S[:, col], first, axis=1)
                cells = np.ix_(qi, ver[first])
                M[cells] = np.maximum(M[cells], per_version)
    best[best < -1] = 0.0
    return M, best, row


def build(a) -> int:
    root = a.root.resolve()
    idx = index_dir(root, a.run, a.pkg_prefix)
    if not (idx / "meta.json").exists():
        raise SystemExit(f"no index at {idx}: build it first (simcache.py index)")
    out = cache_dir(root, a.pkg_prefix, a.bundle_prefix)
    out.mkdir(parents=True, exist_ok=True)
    index = Index(idx)
    bundles = load_bundles(root, a.run, a.bundle_prefix, "bundle", root / "match" / f"_work_simcache-{a.pkg_prefix}", KINDS)
    if a.bundles:
        bundles = [b for b in bundles if b.id in set(a.bundles.split(","))]
    if a.shard:   # "I/N": every N-th bundle (sorted ids) from I, so parallel jobs never overlap
        i, n = (int(x) for x in a.shard.split("/"))
        bundles = sorted(bundles, key=lambda b: b.id)[i::n]
    todo = [b for b in bundles if a.force or not (out / f"{b.id}.npz").exists()]
    log.info("%d bundles, %d to compute (index %s)", len(bundles), len(todo), idx.name)
    t0 = time.time()
    for i, b in enumerate(sorted(todo, key=lambda b: len(b.ids)), 1):
        t1 = time.time()
        Q = unit_vectors(b.emb)
        given = [p for p in sorted(b.truth) if p in index.pkg_of]
        arrays = {"unit_id": np.asarray(b.ids), "kind": b.kind, "ntok": b.ntok,
                  "truth_pkg": np.asarray([r.get("truth_pkg") or "" for r in b.recs]),
                  "truth_ver": np.asarray([r.get("truth_ver") or "" for r in b.recs]),
                  "packages": np.asarray(given)}
        secs, pairs = {}, {}
        for j, name in enumerate(given):
            p, t2 = index.pkg_of[name], time.time()
            pkg_kinds = index.row_kind[index.rows_of_package(p)]
            pairs[name] = int(sum(int((b.kind == k).sum()) * int((pkg_kinds == k).sum()) for k in np.unique(b.kind)))
            if len(Q):
                M, best, row = package_sims(index, p, Q, b.kind)
            else:
                M, best, row = np.zeros((0, index.n_versions(p))), np.zeros(0), np.zeros(0, int)
            secs[name] = round(time.time() - t2, 3)
            v0 = int(index.pkg_ver_start[p])
            arrays |= {f"M_{j}": M.astype(np.float16), f"best_{j}": best.astype(np.float16), f"row_{j}": row.astype(np.int32),
                       f"versions_{j}": np.asarray(index.versions[v0:v0 + index.n_versions(p)])}
        meta = {"bundle": b.id, "truth": b.truth, "not_indexed": sorted(p for p in b.truth if p not in index.pkg_of),
                "index": idx.name, "seconds": round(time.time() - t1, 3), "package_seconds": secs, "pairs": pairs}
        arrays["meta"] = np.asarray(json.dumps(meta))
        np.savez(out / f"{b.id}.tmp.npz", **arrays)
        os.replace(out / f"{b.id}.tmp.npz", out / f"{b.id}.npz")
        log.info("%d/%d %s: %d units x %d packages, %.0f s (total %.1f min)", i, len(todo), b.id, len(b.ids),
                 len(given), time.time() - t1, (time.time() - t0) / 60)
    if a.shard:   # cache.json is written by the final call without --shard
        log.info("shard %s done in %.1f min -> %s", a.shard, (time.time() - t0) / 60, out)
        return 0
    done = sorted(p.stem for p in out.glob("*.npz") if not p.stem.endswith(".tmp"))
    (out / "cache.json").write_text(json.dumps({"index": str(idx), "run": a.run, "pkg_prefix": a.pkg_prefix,
                                                "bundle_prefix": a.bundle_prefix, "queries": "bundle", "bundles": done},
                                               indent=1))
    log.info("done in %.1f min -> %s", (time.time() - t0) / 60, out)
    return 0


def make_index(a) -> int:
    root = a.root.resolve()
    idx, out = index_dir(root, a.run, a.pkg_prefix), cache_dir(root, a.pkg_prefix, a.bundle_prefix)
    out.mkdir(parents=True, exist_ok=True)
    if (idx / "meta.json").exists():
        log.info("index exists: %s", idx)
        return 0
    t0 = time.time()
    build_index(root, a.run, a.pkg_prefix, idx, root / "match" / f"_work_index-{a.pkg_prefix}", set(), KINDS)
    (out / "index_build.json").write_text(json.dumps({"index": idx.name, "seconds": round(time.time() - t0, 1)}))
    log.info("index built in %.1f min -> %s", (time.time() - t0) / 60, idx)
    return 0


def cache_files(a) -> list[Path]:
    return sorted(f for f in cache_dir(a.root.resolve(), a.pkg_prefix, a.bundle_prefix).glob("*.npz")
                  if not f.stem.endswith(".tmp"))


def timing(a) -> int:
    """Index build + every bundle's computation (the sum over bundles = CPU time over all shards)."""
    out = cache_dir(a.root.resolve(), a.pkg_prefix, a.bundle_prefix)
    ib = json.loads((out / "index_build.json").read_text()) if (out / "index_build.json").exists() else {}
    n = secs = pairs = units = 0
    slow = []
    for f in cache_files(a):
        z = np.load(f)
        m = json.loads(str(z["meta"]))
        if "seconds" in m:
            n, secs, units = n + 1, secs + m["seconds"], units + len(z["unit_id"])
            pairs += sum(m.get("pairs", {}).values())
            slow.append((m["seconds"], f.stem))
    print(f"index build: {ib.get('seconds', '?')} s")
    print(f"similarities: {n} bundles, {units:,} bundle units, {pairs:,} unit-unit similarities, "
          f"{secs:.0f} s summed over bundles ({secs / 60:.1f} min; wall time is about this / number of shards)")
    for s, b in sorted(slow, reverse=True)[:5]:
        print(f"  slowest: {b} {s:.0f} s")
    return 0


def check(a) -> int:
    files = cache_files(a)
    cells = units = pairs = 0
    for f in files:
        d = load(f)
        units, pairs = units + len(d["unit_id"]), pairs + len(d["packages"])
        cells += sum(x["M"].size for x in d["packages"].values())
    print(f"{len(files)} bundles, {units} units, {pairs} (bundle, package) pairs, {cells:,} unit x version "
          f"similarities, {sum(f.stat().st_size for f in files) / 1e9:.2f} GB in "
          f"{cache_dir(a.root.resolve(), a.pkg_prefix, a.bundle_prefix)}")
    return 0


def load(path: Path) -> dict:
    """One bundle's cache: {"meta", "unit_id", "kind", "ntok", "truth_pkg", "truth_ver",
    "packages": {name: {"M": float32 units x versions, "best", "row", "versions": list}}}"""
    z = np.load(path)
    d = {k: z[k] for k in ("unit_id", "kind", "ntok", "truth_pkg", "truth_ver")}
    d["meta"] = json.loads(str(z["meta"]))
    d["packages"] = {str(n): {"M": z[f"M_{j}"].astype(np.float32), "best": z[f"best_{j}"].astype(np.float32),
                              "row": z[f"row_{j}"], "versions": [str(v) for v in z[f"versions_{j}"]]}
                     for j, n in enumerate(z["packages"])}
    return d


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["build", "check", "index", "timing"])
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--run", default="jina-code-0.5b")
    ap.add_argument("--pkg-prefix", default="units-complete")
    ap.add_argument("--bundle-prefix", default="bundle-units-complete")
    ap.add_argument("--bundles", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--shard", default="", help="I/N: compute only every N-th bundle from I (parallel jobs)")
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s", datefmt="%H:%M:%S")
    return {"build": build, "check": check, "index": make_index, "timing": timing}[a.command](a)


if __name__ == "__main__":
    sys.exit(main())
