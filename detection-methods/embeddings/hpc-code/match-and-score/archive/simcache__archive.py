# ARCHIVE: the earlier version, replaced by the files in match-and-score/ (see archive/README.md). Kept runnable.
"""Similarity cache: every similarity a known-packages matching method needs, computed ONCE and saved, so new
matching methods (intersection, size x similarity, thresholds, ...) run in seconds without comparing vectors again.

For every bundle and every package of its ground truth (Aletheia's no-compartments setting: the packages are given),
with exact cosine similarity between the bundle unit vectors and the package unit vectors of the same kind:

  M[q, v]     best similarity of bundle unit q to ANY unit of version v of the package (0: the version has no unit
              of that kind). The "highest-scoring variant" per version.
  best[q]     best similarity of unit q to the package = max over v of M[q, v]
  row[q]      index row (match/_index/.../rows.npz) of the package unit that gave best[q] (-1: none)

Derived without recomputation: the versions of unit q's best variant(s) = {v : M[q, v] >= best[q] - eps} (a version
contains a variant that close exactly when its maximum is that close), the package a unit belongs to (argmax of
best over the packages), version scores of any weighting.

  python detection-methods/embeddings/run-embeddings/match-and-score/simcache.py build --root hpc_results/embed_runs_af        # resumable; [--bundles a,b]
  python detection-methods/embeddings/run-embeddings/match-and-score/simcache.py check --root hpc_results/embed_runs_af        # sizes, completeness
  python detection-methods/embeddings/run-embeddings/match-and-score/simcache.py build ... --shard 3/8    # one of 8 parallel jobs (slurm/run_simcache.sh)
  python detection-methods/embeddings/run-embeddings/match-and-score/simcache.py index --root ...         # build the package index first (once, before the shards)
  python detection-methods/embeddings/run-embeddings/match-and-score/simcache.py timing --root ...        # total time and number of similarities computed

Timing: index build -> match/simcache-<prefix>/index_build.json; per bundle its meta holds "seconds" (all its
packages), "package_seconds" and "pairs" (bundle units x package units of the same kind compared, per package).

Output: <root>/match/simcache-<pkg-prefix>/
  <bundle>.npz   unit_id, kind (KIND_ID), ntok, truth_pkg, truth_ver (source map, per unit; "" if none),
                 packages (given packages that are indexed), and per package j: M_j (float16, units x versions),
                 best_j (float16), row_j (int32), versions_j (str), plus meta (json: bundle, truth, not indexed)
  cache.json     index used, settings, bundles done
Load: simcache.load(path) -> dict (see load()).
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
from match__archive import KINDS, Index, build_index, load_bundles  # noqa: E402

log = logging.getLogger("simcache")
PAIRS = 60_000_000   # floats held at once per array (x 4 bytes)
QBLOCK = 4096        # bundle units per block


def index_dir(root: Path, run: str, prefix: str, skip=()) -> Path:
    key = {"run": run, "pkg_prefix": prefix, "kinds": list(KINDS), "skip_packages": sorted(skip)}
    h = hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:10]
    return root / "match" / "_index" / re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{run}_{prefix}_{len(KINDS)}k_{h}")


def _norm(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float32)
    x /= np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
    return x


def package_sims(index: Index, p: int, Q: np.ndarray, qkind: np.ndarray):
    """M (units x versions of p, float32), best (units), row (units) for normalized query vectors Q."""
    nq, nv, v0 = len(Q), index.n_versions(p), int(index.pkg_ver_start[p])
    M = np.zeros((nq, nv), np.float32)
    best = np.full(nq, -2.0, np.float32)
    row = np.full(nq, -1, np.int64)
    rows = index.rows_of_package(p)
    rk = index.row_kind[rows]
    for k in np.unique(qkind):
        qall = np.flatnonzero(qkind == k)
        rr = rows[rk == k]
        if not len(rr):
            continue
        cnt_all = (index.ver_ptr[rr + 1] - index.ver_ptr[rr]).astype(np.int64)
        for q0 in range(0, len(qall), QBLOCK):
            qi = qall[q0:q0 + QBLOCK]
            Qk = Q[qi]
            step = max(1, int(PAIRS // (len(qi) * (1 + cnt_all.mean()))))
            for r0 in range(0, len(rr), step):
                rc, cnt = rr[r0:r0 + step], cnt_all[r0:r0 + step]
                S = Qk @ _norm(index.emb[rc]).T                       # units x rows
                a = S.argmax(1)
                s = S[np.arange(len(qi)), a]
                better = s > best[qi]
                best[qi[better]] = s[better]
                row[qi[better]] = rc[a[better]]
                # rows -> their versions; per version the maximum over its rows
                starts = index.ver_ptr[rc]
                flat = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt) + np.repeat(starts, cnt)
                vloc = index.ver_idx[flat].astype(np.int64) - v0
                lr = np.repeat(np.arange(len(rc)), cnt)
                o = np.argsort(vloc, kind="stable")
                vs, cols = vloc[o], lr[o]
                cut = np.flatnonzero(np.r_[True, vs[1:] != vs[:-1]])
                R = np.maximum.reduceat(S[:, cols], cut, axis=1)       # units x distinct versions
                uv = vs[cut]
                sub = M[np.ix_(qi, uv)]
                M[np.ix_(qi, uv)] = np.maximum(sub, R)
    best[best < -1] = 0.0
    return M, best, row


def build(a) -> int:
    root = a.root.resolve()
    idx = index_dir(root, a.run, a.pkg_prefix)
    if not (idx / "meta.json").exists():
        raise SystemExit(f"no index at {idx}: build it first (match.py, or the index build)")
    out = cache_dir(root, a)
    out.mkdir(parents=True, exist_ok=True)
    index = Index(idx)
    work = root / "match" / f"_work_simcache-{a.pkg_prefix}"
    bundles = load_bundles(root, a.run, a.bundle_prefix, "bundle", work, tuple(KINDS))
    if a.bundles:
        want = set(a.bundles.split(","))
        bundles = [b for b in bundles if b.id in want]
    if a.shard:  # "I/N": this job computes every N-th bundle (sorted ids), starting at I; jobs never overlap
        i, n = (int(x) for x in a.shard.split("/"))
        bundles = sorted(bundles, key=lambda b: b.id)[i::n]
    todo = [b for b in bundles if a.force or not (out / f"{b.id}.npz").exists()]
    log.info("%d bundles, %d to compute (index %s)", len(bundles), len(todo), idx.name)
    t0 = time.time()
    for i, b in enumerate(sorted(todo, key=lambda b: len(b.ids)), 1):
        t1 = time.time()
        Q = _norm(b.emb)
        given = [p for p in sorted(b.truth) if p in index.pkg_of]
        arrays = {"unit_id": np.asarray(b.ids), "kind": b.kind, "ntok": b.ntok,
                  "truth_pkg": np.asarray([r.get("truth_pkg") or "" for r in b.recs]),
                  "truth_ver": np.asarray([r.get("truth_ver") or "" for r in b.recs]),
                  "packages": np.asarray(given)}
        secs, pairs = {}, {}
        for j, name in enumerate(given):
            p = index.pkg_of[name]
            t2 = time.time()
            rk = index.row_kind[index.rows_of_package(p)]
            pairs[name] = int(sum(int((b.kind == k).sum()) * int((rk == k).sum()) for k in np.unique(b.kind)))
            M, best, row = package_sims(index, p, Q, b.kind) if len(Q) else (np.zeros((0, index.n_versions(p))), np.zeros(0), np.zeros(0, int))
            secs[name] = round(time.time() - t2, 3)
            v0 = int(index.pkg_ver_start[p])
            arrays |= {f"M_{j}": M.astype(np.float16), f"best_{j}": best.astype(np.float16),
                       f"row_{j}": row.astype(np.int32), f"versions_{j}": np.asarray(index.versions[v0:v0 + index.n_versions(p)])}
        meta = {"bundle": b.id, "truth": b.truth, "not_indexed": sorted(p for p in b.truth if p not in index.pkg_of),
                "index": idx.name, "seconds": round(time.time() - t1, 3), "package_seconds": secs, "pairs": pairs}
        arrays["meta"] = np.asarray(json.dumps(meta))
        tmp = out / f"{b.id}.tmp.npz"
        np.savez(tmp, **arrays)
        os.replace(tmp, out / f"{b.id}.npz")
        log.info("%d/%d %s: %d units x %d packages, %.0f s (total %.1f min)", i, len(todo), b.id, len(b.ids),
                 len(given), time.time() - t1, (time.time() - t0) / 60)
    if a.shard:  # cache.json is written by the final unsharded call (it lists every bundle done)
        log.info("shard %s done in %.1f min -> %s", a.shard, (time.time() - t0) / 60, out)
        return 0
    (out / "cache.json").write_text(json.dumps({"index": str(idx), "run": a.run, "pkg_prefix": a.pkg_prefix,
                                                "bundle_prefix": a.bundle_prefix, "queries": "bundle",
                                                "bundles": sorted(p.stem for p in out.glob("*.npz") if not p.stem.endswith(".tmp"))},
                                               indent=1))
    log.info("done in %.1f min -> %s", (time.time() - t0) / 60, out)
    return 0


def cache_dir(root: Path, a) -> Path:
    """match/simcache-<pkg prefix>; another bundling of the same packages (bundle prefix bundle-units-<name>) gets
    its own folder match/simcache-<pkg prefix>--<name>, so bundles with the same id do not overwrite each other."""
    extra = a.bundle_prefix[len("bundle-units-"):] if a.bundle_prefix.startswith("bundle-units-") and \
        a.bundle_prefix != "bundle-units-complete" else ""
    return root / "match" / (f"simcache-{a.pkg_prefix}" + (f"--{extra}" if extra else ""))


def make_index(a) -> int:
    """Build the package index of the run (once, before the shard jobs), and record how long it took."""
    root = a.root.resolve()
    idx = index_dir(root, a.run, a.pkg_prefix)
    out = cache_dir(root, a)
    out.mkdir(parents=True, exist_ok=True)
    if (idx / "meta.json").exists():
        log.info("index exists: %s", idx)
        return 0
    t0 = time.time()
    build_index(root, a.run, a.pkg_prefix, idx, root / "match" / f"_work_index-{a.pkg_prefix}", set(), tuple(KINDS))
    (out / "index_build.json").write_text(json.dumps({"index": idx.name, "seconds": round(time.time() - t0, 1)}))
    log.info("index built in %.1f min -> %s", (time.time() - t0) / 60, idx)
    return 0


def timing(a) -> int:
    """Total similarity time: index build + every bundle's computation (sum = CPU time over all shard jobs)."""
    out = cache_dir(a.root.resolve(), a)
    ib = json.loads((out / "index_build.json").read_text()) if (out / "index_build.json").exists() else {}
    n = secs = pairs = units = 0
    slow = []
    for f in sorted(f for f in out.glob("*.npz") if not f.stem.endswith(".tmp")):
        z = np.load(f)
        m = json.loads(str(z["meta"]))
        if "seconds" not in m:
            continue
        n += 1
        secs += m["seconds"]
        pairs += sum(m.get("pairs", {}).values())
        units += len(z["unit_id"])
        slow.append((m["seconds"], f.stem))
    print(f"index build: {ib.get('seconds', '?')} s")
    print(f"similarities: {n} bundles, {units:,} bundle units, {pairs:,} unit-unit similarities, "
          f"{secs:.0f} s summed over bundles ({secs / 60:.1f} min; wall time is about this / number of shards)")
    for s_, b in sorted(slow, reverse=True)[:5]:
        print(f"  slowest: {b} {s_:.0f} s")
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


def check(a) -> int:
    out = cache_dir(a.root.resolve(), a)
    files = sorted(f for f in out.glob("*.npz") if not f.stem.endswith(".tmp"))
    size = sum(f.stat().st_size for f in files)
    cells = units = inst = 0
    for f in files:
        d = load(f)
        units += len(d["unit_id"])
        inst += len(d["packages"])
        cells += sum(x["M"].size for x in d["packages"].values())
    print(f"{len(files)} bundles, {units} units, {inst} (bundle, package) pairs, {cells:,} unit x version "
          f"similarities, {size / 1e9:.2f} GB in {out}")
    return 0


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
