"""Version detection by INTERSECTING version ranges (known packages, as Aletheia's no-compartments mode).

For every bundle the packages are given (its ground truth); only their versions are found:

  1 nearest variant  each bundle unit is compared with every unit (every variant) of the same kind of each given
                     package; the package unit with the highest cosine similarity wins (units within --eps of that
                     best are tied and all count)
  2 assignment       the bundle unit is assigned to the given package whose best variant is the most similar, if
                     that similarity is >= --tau (below: webpack glue or code of no given package; ignored)
  3 version range    the versions of the winning variant(s): the versions this bundle unit "points to"
  4 intersection     per package, the version ranges of all its assigned units are intersected; the result is the
                     detected set of versions. If the intersection is empty (some unit points elsewhere), the
                     versions contained in the MOST ranges are taken (largest consistent subset; "relaxed")
  5 no unit          a package with no assigned unit: every version is detected (nothing known; Aletheia does the
                     same when all versions score 0)

Evaluation per instance (bundle, true package), as Aletheia's real_version_detection(): correct = the true version
is detected; correct & unique = it is the only one detected; plus major / minor.

  python detection-methods/embeddings/hpc-code/helpers/match_intersect.py --root hpc_results/embed_runs_af --run jina-code-0.5b \
      --pkg-prefix units-complete --bundle-prefix bundle-units-complete --name complete-intersect
Output: <root>/match/<name>/  eval/report.md, eval/summary.json, eval/instances.csv, packages/<bundle>.json
The index is the one unit_index.py builds (<root>/match/_index/...), built here if missing.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import re
import shutil
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "match-and-score"))   # own copy of the shared code (unit_index, simcache, evaluation)
from unit_index import KIND_ID, KINDS, Index, build_index, load_bundles  # noqa: E402

log = logging.getLogger("intersect")
PAIRS = 40_000_000  # similarities computed at once (x 4 bytes)


def vkey(v: str):
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.+-]", v))


def nearest_variants(index: Index, p: int, Q: np.ndarray, qkind: np.ndarray, eps: float):
    """For every query row: best similarity to a unit of package p (same kind) and the union of the LOCAL version
    ids of all units within eps of that best. Returns (best[nq], versions: list[set])."""
    nq = len(Q)
    best = np.full(nq, -2.0, np.float32)
    cand_q, cand_r, cand_s = [], [], []
    rows = index.rows_of_package(p)
    rk = index.row_kind[rows]
    for k in np.unique(qkind):
        qi = np.flatnonzero(qkind == k)
        rr = rows[rk == k]
        if not len(rr):
            continue
        Qk = Q[qi]
        step = max(1, PAIRS // len(qi))
        for r0 in range(0, len(rr), step):
            rc = rr[r0:r0 + step]
            R = np.asarray(index.emb[rc], dtype=np.float32)
            R /= np.maximum(np.linalg.norm(R, axis=1, keepdims=True), 1e-12)
            S = Qk @ R.T
            cmax = S.max(1)
            nb = np.maximum(best[qi], cmax)
            qq, cc = np.nonzero(S >= (nb - eps)[:, None])
            best[qi] = nb
            cand_q.append(qi[qq]), cand_r.append(rc[cc]), cand_s.append(S[qq, cc])
    vers = [set() for _ in range(nq)]
    if cand_q:
        cq, cr, cs = np.concatenate(cand_q), np.concatenate(cand_r), np.concatenate(cand_s)
        keep = cs >= best[cq] - eps   # best only grew: drop what fell out of the window
        v0 = int(index.pkg_ver_start[p])
        for q, r in zip(cq[keep], cr[keep]):
            vers[q].update(int(v) - v0 for v in index.ver_idx[index.ver_ptr[r]:index.ver_ptr[r + 1]])
    return best, vers


def analyse(index: Index, b, a) -> dict:
    known = sorted(b.truth.items())
    pk = [(t, v, index.pkg_of[t]) for t, v in known if t in index.pkg_of]
    out = [{"bundle": b.id, "package": t, "truth_version": v, "status": "package_not_indexed"}
           for t, v in known if t not in index.pkg_of]
    nq = len(b.ids)
    if not pk or not nq:
        out += [{"bundle": b.id, "package": t, "truth_version": v, "status": "no_bundle_units"} for t, v, _ in pk]
        return {"bundle": b.id, "truth": b.truth, "instances": out}
    Q = np.asarray(b.emb, dtype=np.float32)
    Q /= np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-12)
    bests, vsets = np.full((len(pk), nq), -2.0, np.float32), []
    for j, (_, _, p) in enumerate(pk):
        bests[j], vs = nearest_variants(index, p, Q, b.kind, a.eps)
        vsets.append(vs)
    top = bests.max(0)
    # assigned to every given package whose best variant is (within eps) the most similar, if >= tau
    assigned = (bests >= a.tau) & (bests >= top[None, :] - a.eps)
    for j, (t, tv, p) in enumerate(pk):
        v0, nv = int(index.pkg_ver_start[p]), index.n_versions(p)
        names = index.versions[v0:v0 + nv]
        qs = np.flatnonzero(assigned[j])
        ranges = [vsets[j][q] for q in qs if vsets[j][q]]
        row = {"bundle": b.id, "package": t, "truth_version": tv, "n_versions": nv, "truth_indexed": tv in names,
               "units_assigned": len(ranges)}
        if not ranges:
            det, basis, cover = set(range(nv)), "no-units", 0.0
        else:
            inter = set.intersection(*ranges)
            if inter:
                det, basis, cover = inter, "intersection", 1.0
            else:   # relaxed: the versions contained in the most ranges
                cnt = Counter(v for r in ranges for v in r)
                m = max(cnt.values())
                det, basis, cover = {v for v, c in cnt.items() if c == m}, "relaxed", m / len(ranges)
        dn = sorted((names[i] for i in det), key=vkey)
        maj, minor = tv.split(".")[0], ".".join(tv.split(".")[:2])
        row |= {"basis": basis, "coverage": round(cover, 4), "n_detected": len(dn),
                "detected": " ".join(dn) if len(dn) <= 60 else " ".join(dn[:60]) + " ...",
                "correct": tv in dn, "correct_unique": dn == [tv],
                "correct_major": any(x.split(".")[0] == maj for x in dn),
                "correct_minor": any(".".join(x.split(".")[:2]) == minor for x in dn)}
        row["status"] = ("correct" if row["correct"] else "wrong") if row["truth_indexed"] else "true_version_not_indexed"
        out.append(row)
    return {"bundle": b.id, "truth": b.truth, "instances": out}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--run", default="jina-code-0.5b")
    ap.add_argument("--pkg-prefix", default="units-complete")
    ap.add_argument("--bundle-prefix", default="bundle-units-complete")
    ap.add_argument("--queries", choices=["bundle", "originals"], default="bundle")
    ap.add_argument("--name", default="complete-intersect")
    ap.add_argument("--tau", type=float, default=0.8, help="minimum similarity of a bundle unit to its best variant")
    ap.add_argument("--eps", type=float, default=1e-3, help="variants within eps of the best are tied")
    ap.add_argument("--bundles", default="", help="comma-separated bundle ids (default: all)")
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s", datefmt="%H:%M:%S")
    root = a.root.resolve()
    kinds = tuple(KINDS)
    key = {"run": a.run, "pkg_prefix": a.pkg_prefix, "kinds": list(kinds), "skip_packages": []}
    idx_dir = root / "match" / "_index" / re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{a.run}_{a.pkg_prefix}_{len(kinds)}k_{hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:10]}")
    work = root / "match" / f"_work_{a.name}"
    out = root / "match" / a.name
    t0 = time.time()
    if not (idx_dir / "meta.json").exists():
        build_index(root, a.run, a.pkg_prefix, idx_dir, work / "index", set(), kinds)
        (idx_dir / "key.json").write_text(json.dumps(key))
    index = Index(idx_dir)
    bundles = load_bundles(root, a.run, a.bundle_prefix, a.queries, work, kinds)
    if a.bundles:
        want = set(a.bundles.split(","))
        bundles = [b for b in bundles if b.id in want]
    (out / "packages").mkdir(parents=True, exist_ok=True)
    (out / "config.json").write_text(json.dumps(vars(a) | {"root": str(root), "index": str(idx_dir)}, indent=1, default=str))
    inst = []
    for i, b in enumerate(sorted(bundles, key=lambda b: len(b.ids)), 1):
        r = analyse(index, b, a)
        (out / "packages" / f"{b.id}.json").write_text(json.dumps(r, indent=1))
        inst += r["instances"]
        log.info("%d/%d %s: %d units, %s (%.0f s)", i, len(bundles), b.id, len(b.ids),
                 ", ".join(f"{x['package']} {x['status']}" for x in r["instances"])[:200], time.time() - t0)
    write_eval(out, inst, a, len(bundles))
    log.info("done in %.1f min -> %s", (time.time() - t0) / 60, out)
    return 0


def write_eval(out: Path, inst: list[dict], a, nb: int):
    ev = out / "eval"
    ev.mkdir(parents=True, exist_ok=True)
    cols = ["bundle", "package", "truth_version", "status", "n_versions", "truth_indexed", "units_assigned", "basis",
            "coverage", "n_detected", "detected", "correct", "correct_unique", "correct_major", "correct_minor"]
    with open(ev / "instances.csv", "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows({c: x.get(c, "") for c in cols} for x in inst)
    sc = [x for x in inst if x["status"] in ("correct", "wrong")]
    n = len(sc)
    pct = lambda xs, k: round(100 * sum(bool(x[k]) for x in xs) / len(xs), 2) if xs else None  # noqa: E731
    tied = sorted(x["n_detected"] for x in sc)
    by = defaultdict(list)
    for x in sc:
        by[x["basis"]].append(x)
    summary = {"method": "intersection of version ranges", "bundles": nb, "instances": len(inst),
               "status": dict(Counter(x["status"] for x in inst)), "scored_instances": n,
               "correct_pct": pct(sc, "correct"), "correct_unique_pct": pct(sc, "correct_unique"),
               "correct_major_pct": pct(sc, "correct_major"), "correct_minor_pct": pct(sc, "correct_minor"),
               "mean_tied_versions": round(sum(tied) / n, 2) if n else None,
               "median_tied_versions": tied[n // 2] if n else None,
               "by_basis": {k: {"instances": len(v), "correct_pct": pct(v, "correct"),
                                "correct_unique_pct": pct(v, "correct_unique")} for k, v in sorted(by.items())},
               "settings": {"tau": a.tau, "eps": a.eps, "queries": a.queries}}
    (ev / "summary.json").write_text(json.dumps(summary, indent=1))
    lines = [f"# Version detection by intersecting version ranges: {a.name}", "",
             f"{nb} bundles, {len(inst)} instances (bundle, true package), {n} scored. Status: {summary['status']}.",
             f"tau {a.tau}, eps {a.eps}, queries {a.queries}.", "",
             "| measure | % of scored instances |", "|---|---|",
             f"| correct (true version among the detected) | {summary['correct_pct']} |",
             f"| correct and unique | {summary['correct_unique_pct']} |",
             f"| correct major / minor | {summary['correct_major_pct']} / {summary['correct_minor_pct']} |",
             f"| detected versions, mean / median | {summary['mean_tied_versions']} / {summary['median_tied_versions']} |",
             "", "| how the versions were found | instances | correct % | correct & unique % |", "|---|---|---|---|"]
    lines += [f"| {k} | {v['instances']} | {v['correct_pct']} | {v['correct_unique_pct']} |" for k, v in summary["by_basis"].items()]
    lines += ["", "intersection = all assigned units agree on at least one version; relaxed = they do not, the versions "
              "in the most ranges are taken; no-units = no unit assigned, every version detected."]
    (ev / "report.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
