# ARCHIVE: the earlier version, replaced by the files in match-and-score/ (see archive/README.md). Kept runnable.
"""Version detection methods on the similarity cache (simcache.py), as a grid over two dimensions, plus a birth bound.

Known packages (Aletheia's no-compartments setting). A bundle unit is ASSIGNED to the given package whose best
variant is the most similar (within --eps of the best package), if that similarity is >= --tau.

Dimension 1, which units are used (of the assigned ones):
  kinds  all | functions | functions+classes | no-exports
  size   at least N tokens (--sizes, e.g. 0,10,20,50)

Dimension 2, how the versions are chosen among the candidate versions:
  weight        score(v) = sum over units of size(u) x sim(u, v), sim(u, v) = best similarity of u to a unit of
                version v; size(u) = min(1, log2(1 + tokens) / log2(1 + 256)) (as match.py). Detected = the versions
                tied for the top score.
  intersection  the version range of a unit = the versions holding its best variant (sim >= best - eps); the
                ranges are intersected; if that is empty, the versions in the most ranges ("relaxed").
  intersection+weight  intersection, then the versions it keeps are ranked by the weight score (size x
                similarity, as weight); the top ones are detected.

Birth bound (--births, "off" or thresholds theta):
  birth(u)  = the first version (semver order) holding a variant of u with sim >= theta. A function that was edited
              later is still the same function (its variants stay above theta), so its birth is when it FIRST
              appeared. Only units whose best similarity is >= theta have a birth.
  bound     = the latest birth among the package's units: the bundle cannot be older than its newest function, so
              only versions >= bound stay candidates; then dimension 2 chooses among them.

No usable unit for a package: every version is detected (Aletheia does the same when everything scores 0).
Evaluation per instance (bundle, true package) as Aletheia's real_version_detection: correct = the true version is
detected, correct & unique = it is the only one. Compared with Aletheia's no-compartments results on the SAME
instances (--aletheia: the bundles folder of the completed index).

  python <method>/match-and-score/simcache_grid.py --root hpc_results/embed_runs_af \
      --aletheia detection-methods/aletheia/runs/top-50/detections
Output: <root>/match/grid-<pkg-prefix>/  grid.csv (one row per cell), brackets.csv, instances.csv.gz, report.md
"""
from __future__ import annotations

import argparse
import csv
import gzip
import itertools
import json
import math
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simcache__archive as simcache  # noqa: E402
from match__archive import KIND_ID  # noqa: E402

KIND_SETS = {
    "all": None,
    "functions": {KIND_ID["function"]},
    "functions+classes": {KIND_ID["function"], KIND_ID["class"]},
    "no-exports": {k for n, k in KIND_ID.items() if n != "exports"},
}


def vkey(v: str):
    return [int(x) if x.isdigit() else x for x in re.split(r"[.+-]", v)]


def bracket(n: int) -> str:
    return "1" if n == 1 else "2-3" if n <= 3 else "4-9" if n <= 9 else "10-23" if n <= 23 else "24+"


def detect(M: np.ndarray, best: np.ndarray, w: np.ndarray, method: str, cand: np.ndarray, eps: float,
           R: np.ndarray | None = None) -> np.ndarray:
    """Detected version indices among the candidate versions `cand` (sorted indices), for the units' rows of M.
    R (units x versions, bool): each unit's range given from outside (e.g. its function lineage) instead of
    "the versions holding its best variant"."""
    if not len(M):
        return cand
    Mc = M[:, cand]
    if method == "weight" or method.startswith("weight~"):
        # weight~d: relaxed ties, every version scoring at least (1 - d) x the top score is detected
        rel = float(method.split("~", 1)[1]) if "~" in method else 0.0
        sc = (w[:, None] * Mc).sum(0)
        top = sc.max()
        return cand[sc >= top - max(1e-6 * max(1.0, abs(top)), rel * abs(top))]
    inr = Mc >= (best - eps)[:, None] if R is None else R[:, cand]   # units x candidates: in the unit's range
    has = inr.any(1)
    if not has.any():                              # no unit's best variant is among the candidates
        return cand
    inr = inr[has]
    if method == "anchor":
        # the anchor unit: the highest ceiling (last version of its range), ties -> the latest birth (first version).
        # Only the anchor's span [birth, ceiling] is considered, with only the units whose range has a version in it.
        lo = inr.argmax(1)
        hi = inr.shape[1] - 1 - inr[:, ::-1].argmax(1)
        top = hi == hi.max()
        a = np.flatnonzero(top)[lo[top].argmax()]
        span = np.arange(lo[a], hi[a] + 1)
        sub = inr[:, span]
        sub = sub[sub.any(1)]
        cnt = sub.sum(0)
        return cand[span[cnt == cnt.max()]]
    cnt = inr.sum(0)
    keep = cnt == cnt.max()                        # == strict intersection when some version is in every range
    if method == "intersection+weight" and keep.sum() > 1:   # break the tie: size x similarity among the kept
        sc = (w[:, None] * Mc[:, keep]).sum(0)
        top = sc.max()
        return cand[keep][sc >= top - 1e-6 * max(1.0, abs(top))]
    return cand[keep]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--pkg-prefix", default="units-complete")
    ap.add_argument("--aletheia", type=Path, default=None, help="bundles folder of Aletheia's results (no-compartments)")
    ap.add_argument("--tau", type=float, default=0.8)
    ap.add_argument("--eps", type=float, default=1e-3)
    ap.add_argument("--kinds", default="all,functions,functions+classes,no-exports")
    ap.add_argument("--sizes", default="0,10,20,50")
    ap.add_argument("--methods", default="weight,intersection,intersection+weight")
    ap.add_argument("--births", default="off,0.9,0.95", help="'off' and/or birth similarity thresholds")
    a = ap.parse_args(argv)
    cache = a.root.resolve() / "match" / f"simcache-{a.pkg_prefix}"
    out = a.root.resolve() / "match" / f"grid-{a.pkg_prefix}"
    out.mkdir(parents=True, exist_ok=True)
    kinds = a.kinds.split(",")
    sizes = [int(s) for s in a.sizes.split(",")]
    methods = a.methods.split(",")
    births = [None if b == "off" else float(b) for b in a.births.split(",")]
    cells = list(itertools.product(kinds, sizes, methods, births))

    # Aletheia's no-compartments detection per instance
    alet = {}
    if a.aletheia:
        for f in sorted(a.aletheia.glob("*/result.no-compartments.json")):
            d = json.loads(f.read_text())
            for g in d.get("groundTruth", []):
                if "@" not in g[1:]:
                    continue
                p, v = g.rsplit("@", 1)
                det = (d.get("detected") or {}).get(p)
                if det is not None:
                    alet[(d["id"], p)] = (v in det["versions"], det["versions"] == [v], len(det["versions"]))

    rows = []          # one per (cell, instance)
    t0 = time.time()
    files = sorted(cache.glob("*.npz"))
    files = [f for f in files if not f.name.endswith(".tmp.npz")]
    for fi, f in enumerate(files, 1):
        d = simcache.load(f)
        bid, truth = d["meta"]["bundle"], d["meta"]["truth"]
        names = list(d["packages"])
        if not names:
            continue
        B = np.stack([d["packages"][n]["best"] for n in names])
        top = B.max(0)
        kind, ntok = d["kind"], d["ntok"].astype(np.float32)
        size_w = np.minimum(1.0, np.log2(1 + ntok) / math.log2(257)).astype(np.float32)
        for j, n in enumerate(names):
            x = d["packages"][n]
            vers = x["versions"]
            tv = truth[n]
            if tv not in vers:
                continue
            order = np.asarray(sorted(range(len(vers)), key=lambda i: vkey(vers[i])))   # semver order
            M, best = x["M"][:, order], x["best"]
            vs = [vers[i] for i in order]
            ti = vs.index(tv)
            assigned = (B[j] >= a.tau) & (B[j] >= top - a.eps)
            allv = np.arange(len(vs))
            for ks, mn, meth, th in cells:
                sel = assigned & (ntok >= mn)
                if KIND_SETS[ks] is not None:
                    sel &= np.isin(kind, list(KIND_SETS[ks]))
                q = np.flatnonzero(sel)
                cand, bound = allv, None
                if th is not None and len(q):
                    qb = q[best[q] >= th]
                    if len(qb):
                        births_ = (M[qb] >= th).argmax(1)      # first version (semver) with a variant >= theta
                        bound = int(births_.max())
                        cand = allv[bound:]
                det = detect(M[q], best[q], size_w[q], meth, cand, a.eps)
                dv = [vs[i] for i in det]
                maj, mnr = tv.split(".")[0], ".".join(tv.split(".")[:2])
                rows.append({"kinds": ks, "min_tokens": mn, "method": meth, "birth": th if th is not None else "off",
                             "bundle": bid, "package": n, "bracket": bracket(len(truth)), "truth": tv,
                             "units": len(q), "bound": vs[bound] if bound is not None else "",
                             "bound_ok": (bound is None) or ti >= bound,
                             "n_detected": len(det), "correct": ti in set(det.tolist()), "unique": dv == [tv],
                             "correct_major": any(v.split(".")[0] == maj for v in dv),
                             "correct_minor": any(".".join(v.split(".")[:2]) == mnr for v in dv),
                             "aletheia": (bid, n) in alet})
        if fi % 20 == 0 or fi == len(files):
            print(f"{fi}/{len(files)} bundles ({time.time() - t0:.0f} s)", flush=True)

    # summaries: on the instances Aletheia also scored
    key = lambda r: (r["kinds"], r["min_tokens"], r["method"], str(r["birth"]))  # noqa: E731
    by = defaultdict(list)
    for r in rows:
        if r["aletheia"]:
            by[key(r)].append(r)
    pct = lambda xs, k: round(100 * sum(bool(x[k]) for x in xs) / len(xs), 1) if xs else None  # noqa: E731
    grid = []
    for (ks, mn, meth, th), xs in by.items():
        nd = sorted(x["n_detected"] for x in xs)
        grid.append({"kinds": ks, "min_tokens": mn, "method": meth, "birth": th, "instances": len(xs),
                     "correct": pct(xs, "correct"), "unique": pct(xs, "unique"), "major": pct(xs, "correct_major"),
                     "minor": pct(xs, "correct_minor"), "median_detected": nd[len(nd) // 2],
                     "mean_detected": round(sum(nd) / len(nd), 2), "bound_wrong": sum(not x["bound_ok"] for x in xs)})
    grid.sort(key=lambda g: (-g["correct"], -g["unique"]))
    inst = sorted({(r["bundle"], r["package"]) for r in rows if r["aletheia"]})
    A = [alet[k] for k in inst]
    al_row = {"instances": len(A), "correct": round(100 * sum(c for c, _, _ in A) / len(A), 1),
              "unique": round(100 * sum(u for _, u, _ in A) / len(A), 1),
              "median_detected": sorted(n for _, _, n in A)[len(A) // 2]} if A else {}
    _write_csv(out / "grid.csv", grid)
    # brackets for every cell
    br = defaultdict(list)
    for r in rows:
        if r["aletheia"]:
            br[key(r) + (r["bracket"],)].append(r)
    brows = [{"kinds": k[0], "min_tokens": k[1], "method": k[2], "birth": k[3], "bracket": k[4], "instances": len(xs),
              "correct": pct(xs, "correct"), "unique": pct(xs, "unique")} for k, xs in sorted(br.items())]
    abr = defaultdict(list)
    for r in rows:
        if r["aletheia"] and key(r) == key(rows[0]):
            abr[r["bracket"]].append(alet[(r["bundle"], r["package"])])
    for b_, xs in sorted(abr.items()):
        brows.append({"kinds": "ALETHEIA", "min_tokens": "", "method": "", "birth": "", "bracket": b_, "instances": len(xs),
                      "correct": round(100 * sum(c for c, _, _ in xs) / len(xs), 1),
                      "unique": round(100 * sum(u for _, u, _ in xs) / len(xs), 1)})
    _write_csv(out / "brackets.csv", brows)
    with gzip.open(out / "instances.csv.gz", "wt", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    lines = [f"# Version detection grid on the similarity cache ({len(files)} bundles)", "",
             f"tau {a.tau}, eps {a.eps}. Instances: those Aletheia (no-compartments, completed index) also scored "
             f"and whose true version is in the embedding index.", "",
             f"**Aletheia**: {al_row.get('instances')} instances, correct {al_row.get('correct')} %, correct & unique "
             f"{al_row.get('unique')} %, median detected {al_row.get('median_detected')}", "",
             "| kinds | min tokens | method | birth | instances | correct % | unique % | major % | minor % | "
             "median det. | birth bound wrong |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {g['kinds']} | {g['min_tokens']} | {g['method']} | {g['birth']} | {g['instances']} | {g['correct']} | "
              f"{g['unique']} | {g['major']} | {g['minor']} | {g['median_detected']} | {g['bound_wrong']} |" for g in grid]
    lines += ["", "birth bound wrong = instances where the latest birth is AFTER the true version (the bound cut the "
              "true version out). Per bracket: brackets.csv; per instance: instances.csv.gz."]
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:9] + lines[9:9 + 15]))
    print(f"... {len(grid)} cells -> {out}")
    return 0


def _write_csv(path: Path, rows: list[dict]):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    sys.exit(main())
