# ARCHIVE: the earlier version, replaced by the files in match-and-score/ (see archive/README.md). Kept runnable.
"""Head-to-head with Aletheia, scored by Aletheia's OWN evaluation (real_version_detection() from the authors'
notebook, loaded unchanged by aletheia_score.py, as Aletheia's own evaluate.py does), in both of Aletheia's modes.

Aletheia's results: <aletheia>/<bundle>/result.<mode>.json (similarities per package and version). The embedding
method's results are written in the SAME format, so the same function scores both: for each package, the detected
versions get score 1 ("covered" 1 of "leftTotal" 1), every other indexed version 0, so real_version_detection's
"top-scoring versions" are exactly the detected ones (ties count as correct there, as for Aletheia).

Modes, as in Aletheia:
  compartments      the bundle is split by package with its source map; a package is scored only if it has a
                    compartment (Aletheia skips bundles without compartments). Embeddings: the package's units are
                    the bundle units whose source-map package is that package.
  no-compartments   the whole bundle (as with scope hoisting, module boundaries unknown). Embeddings: a unit belongs
                    to the given package whose best variant is the most similar (>= tau).
Then, for both: kinds / minimum tokens filter, birth bound, intersection (optionally then weighting), as
simcache_grid.py.

Instances: "common" = the (bundle, package) pairs BOTH methods can score (package and true version indexed by both,
bundle in the similarity cache); also each method on all it can score.

  python <method>/match-and-score/eval_aletheia.py --root hpc_results/embed_runs_af --aletheia detection-methods/aletheia/runs/top-50/detections
Output: <root>/match/eval-aletheia/report.md, summary.json
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import io
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))   # aletheia_score.py (unchanged, in match-and-score/)
sys.path.insert(0, str(HERE))   # the archived simcache, match, simcache_grid
import simcache__archive as simcache  # noqa: E402
from simcache_grid__archive import KIND_SETS, bracket, detect, vkey  # noqa: E402
from aletheia_score import _instance_rows, _load_original_functions, _summarise  # noqa: E402

MODES = ("compartments", "no-compartments")
SETUPS = {  # name: (kinds, min tokens, method, birth threshold)
    "best correct: functions >=20, intersection, birth 0.9": ("functions", 20, "intersection", 0.9),
    "best unique: all >=10, intersection+weight, birth 0.95": ("all", 10, "intersection+weight", 0.95),
}


def embed_versions(d: dict, pkg: str, mode: str, setup, tau: float, eps: float, allowed: set | None = None,
                   lineage: dict | None = None) -> tuple[list[str], list[str]]:
    """(all indexed versions of pkg, detected versions) by the embedding method from one bundle's cache.
    allowed: only these versions exist (the matched database); the others are removed before anything else."""
    ks, mn, meth, th = setup
    names = list(d["packages"])
    x = d["packages"][pkg]
    vers = x["versions"]
    keep = [i for i in range(len(vers)) if allowed is None or vers[i] in allowed]
    order = np.asarray(sorted(keep, key=lambda i: vkey(vers[i])), dtype=np.int64)
    M, best = x["M"][:, order], x["best"]
    vs = [vers[i] for i in order]
    if mode == "compartments":
        sel = d["truth_pkg"] == pkg
        sel &= best >= tau
    else:
        B = np.stack([d["packages"][n]["best"] for n in names])
        top = B.max(0)
        sel = (best >= tau) & (best >= top - eps)
    sel &= d["ntok"] >= mn
    if KIND_SETS[ks] is not None:
        sel &= np.isin(d["kind"], list(KIND_SETS[ks]))
    q = np.flatnonzero(sel)
    allv = np.arange(len(vs))
    cand = allv
    R = None
    if meth.startswith("lineage-"):   # a unit's range = all versions of its function lineage (edits are no new birth)
        meth = meth[len("lineage-"):]
        lin = (lineage or {}).get(pkg, {})
        R = M >= (best - eps)[:, None]          # fallback and union: the versions holding its best variant
        pos = {v: i for i, v in enumerate(vs)}
        for i in q:
            for v in lin.get(str(int(x["row"][i])), ()):
                if v in pos:
                    R[i, pos[v]] = True
    if th is not None and len(q):
        qb = q[best[q] >= th]
        if len(qb):
            born = (M[qb] >= th) if R is None else (R[qb] | (M[qb] >= th))
            cand = allv[int(born.argmax(1).max()):]
    w = np.minimum(1.0, np.log2(1 + d["ntok"].astype(np.float32)) / math.log2(257)).astype(np.float32)
    if meth == "weight-spec":   # a unit shared by more packages weighs less: idf over the index's packages
        meth = "weight"
        r = x["row"]
        w = w * np.where(r >= 0, SPEC[np.maximum(r, 0)], 1.0).astype(np.float32)
    det = detect(M[q], best[q], w[q], meth, cand, eps, None if R is None else R[q])
    return vs, [vs[i] for i in det]


def behind_ok(vs: list[str], v: str, group: str) -> bool:
    """Is version v (in vs) `group` versions behind the latest of vs? group: '' (any), '0', '1-5', '6+'."""
    if not group:
        return True
    b = len(vs) - 1 - sorted(vs, key=vkey).index(v)
    return {"0": b == 0, "1-5": 1 <= b <= 5, "6+": b >= 6}[group]


def _notebook_print_cells() -> list[str]:
    """The notebook's two report cells (after the compartments run): the totals/metrics and the package distribution."""
    from aletheia_score import NOTEBOOK
    cells = ["".join(c["source"]) for c in json.loads(NOTEBOOK.read_text())["cells"] if c["cell_type"] == "code"]
    first = next(i for i, c in enumerate(cells) if c.startswith('print(f"Total results'))
    return [cells[first], cells[first + 1]]


NOTEBOOK_PRINT_CELLS = _notebook_print_cells()


SPEC = None   # per index row: specificity of its text, 1 / df; df = number of index packages holding the same text


def load_spec(root: Path, prefix: str) -> np.ndarray:
    idx = next(p for p in (root / "match" / "_index").iterdir() if prefix in p.name)
    cache = root / "match" / f"spec-inv-df-{idx.name}.npy"
    if cache.exists():
        return np.load(cache)
    z = np.load(idx / "rows.npz")
    _, inv, cnt = np.unique(z["id"], return_inverse=True, return_counts=True)
    spec = (1.0 / cnt[inv]).astype(np.float32)
    np.save(cache, spec)
    return spec


def relax_copy(ns, result: dict, d: float) -> None:
    """In this copy of an Aletheia result: versions within d (relative) of the top score get the top entry."""
    for pkg, sims in result.get("similarities", {}).items():
        if not sims:
            continue
        sc = {v: ns["metric"](x) for v, x in sims.items()}
        top_v = max(sc, key=sc.get)
        top = sc[top_v]
        for v, x in sc.items():
            if x >= top - d * abs(top):
                sims[v] = dict(sims[top_v])


def load_original():
    """real_version_detection() with ITS common.py: embeddings/common (a package of ours) has the same name, so it is
    taken out of the way while the original evaluation/common.py is imported, then put back."""
    from aletheia_score import ORIG_EVAL
    saved = {k: sys.modules.pop(k) for k in list(sys.modules) if k == "common" or k.startswith("common.")}
    path = sys.path[:]
    sys.path[:] = [str(ORIG_EVAL)] + [x for x in path if Path(x).resolve() != HERE]
    try:
        return _load_original_functions()
    finally:
        sys.path[:] = path
        for k in [k for k in sys.modules if k == "common" or k.startswith("common.")]:
            del sys.modules[k]
        sys.modules.update(saved)


def run_original(ns, results: list[dict], mode: str) -> dict:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        stats = ns["real_version_detection"](results, nocomp=(mode == "no-compartments"))
    s = _summarise(stats, results, buf.getvalue())
    # Aletheia's own report, printed by the notebook's own cells (Metric 1, Metric 2, Metric 3, perfect packages)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        g = dict(ns, stats=stats)
        try:
            for src in NOTEBOOK_PRINT_CELLS:
                exec(src, g)
        except ValueError as e:   # the notebook's compute_statistics() fails on an empty subset
            print(f"(no report: {e})")
    s["notebook"] = out.getvalue()
    return {"notebook": s["notebook"]} | {k: s[k] for k in ("instances", "packages", "correct_major_minor_patch", "correct_by_pkg_major_minor_patch",
                              "correct_and_unique_pct", "mean_tied_versions")} | {
        "median_tied": (s.get("tied_versions") or {}).get("median")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--aletheia", type=Path, required=True)
    ap.add_argument("--pkg-prefix", default="units-complete")
    ap.add_argument("--tau", type=float, default=0.8)
    ap.add_argument("--eps", type=float, default=1e-3)
    ap.add_argument("--matched", action="store_true",
                    help="one identical version database for both: per package only the versions with fingerprints "
                         "(rightTotal > 0 in Aletheia's results) AND units (in the embedding index)")
    ap.add_argument("--sweep-tokens", default="",
                    help="instead of SETUPS: the best setup (functions, intersection, birth 0.9) at these minimum "
                         "token counts, e.g. 20,25,30,35,40,45,50 (output folder gets a -tokens suffix)")
    ap.add_argument("--sweep-methods", default="intersection", help="with --sweep-tokens: e.g. intersection,anchor")
    ap.add_argument("--sweep-kinds", default="functions", help="with --sweep-tokens: e.g. functions,all")
    ap.add_argument("--sweep-births", default="0.9", help="with --sweep-tokens: e.g. off,0.9")
    ap.add_argument("--behind", default="", help="only instances whose true version is this many versions behind the "
                    "package's latest version in the database: 0, 1-5 or 6+ (output folder gets a -behind suffix)")
    ap.add_argument("--relax-aletheia", action="store_true",
                    help="for a weight~d setup, relax Aletheia's ties by the same d on a copy of its results: every "
                         "version scoring >= (1 - d) x its top score gets the top version's entry (Aletheia's code is "
                         "not changed; its unmodified real_version_detection() then counts them as tied)")
    ap.add_argument("--out-suffix", default="", help="added to the output folder name")
    a = ap.parse_args(argv)
    setups = SETUPS
    if a.sweep_tokens:
        setups = {f"{k} >={n}, {m}, birth {b}": (k, int(n), m, None if b == "off" else float(b))
                  for k in a.sweep_kinds.split(",")
                  for m in a.sweep_methods.split(",") for b in a.sweep_births.split(",")
                  for n in a.sweep_tokens.split(",")}
    cache = a.root.resolve() / "match" / f"simcache-{a.pkg_prefix}"
    out = a.root.resolve() / "match" / (("eval-aletheia-matched" if a.matched else "eval-aletheia")
                                        + ("-tokens" if a.sweep_tokens else "") + a.out_suffix
                                        + (f"-behind{a.behind}" if a.behind else ""))
    out.mkdir(parents=True, exist_ok=True)
    ns = load_original()
    global SPEC
    SPEC = load_spec(a.root.resolve(), a.pkg_prefix)
    lf = a.root.resolve() / "match" / f"lineage-{a.pkg_prefix}.json"
    lineage = json.loads(lf.read_text()) if lf.exists() else None
    summary, lines = {}, ["# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()", "",
                          f"Aletheia: {a.aletheia} (completed index). Embeddings: similarity cache {cache.name}, "
                          f"tau {a.tau}. Correct = true version among the top-scoring (tied) versions, at major / "
                          "minor / patch level; unique = only the true version.", ""] + (
        ["**Matched database:** for every package, both methods choose only among the versions that have fingerprints "
         "in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of "
         "them. Aletheia's results are restricted to those versions (its top-scoring versions among them).", ""]
        if a.matched else [])
    instances = {}
    for mode in MODES:
        al_all = [json.loads(f.read_text()) for f in sorted(a.aletheia.glob(f"*/result.{mode}.json"))]
        for setup_name, setup in setups.items():
            em_all, al_common, em_common = [], [], []
            al_used = []
            for r in al_all:
                orig_r = r
                f = cache / f"{r['id']}.npz"
                d = simcache.load(f) if f.exists() else None
                if a.matched:   # Aletheia keeps only packages and versions that are in the matched database
                    r = copy.deepcopy(orig_r)
                    r["similarities"] = {}
                em = copy.deepcopy(r)
                em["similarities"] = {}
                truth = d["meta"]["truth"] if d else {}
                if d:
                    for pkg in d["packages"]:
                        if mode == "compartments" and pkg not in orig_r.get("similarities", {}):
                            continue   # no compartment for it (as Aletheia): not scored in this mode
                        allowed = None
                        if a.matched:
                            al_sims = orig_r.get("similarities", {}).get(pkg) or {}
                            allowed = {v for v, x in al_sims.items() if x.get("rightTotal", 0) > 0} & set(d["packages"][pkg]["versions"])
                            if not allowed:
                                continue
                            r["similarities"][pkg] = {v: x for v, x in al_sims.items() if v in allowed}
                        vs, det = embed_versions(d, pkg, mode, setup, a.tau, a.eps, allowed, lineage)
                        em["similarities"][pkg] = {v: {"covered": int(v in det), "leftTotal": 1, "rightTotal": 1} for v in vs}
                em_all.append(em)
                al_used.append(r)
                both = {p for p in em["similarities"] if p in r.get("similarities", {}) and r["similarities"][p]
                        and truth.get(p) in em["similarities"][p] and truth.get(p) in r["similarities"][p]
                        and behind_ok(list(em["similarities"][p]), truth[p], a.behind)}
                ac, ec = copy.deepcopy(r), copy.deepcopy(em)
                ac["similarities"] = {p: v for p, v in r.get("similarities", {}).items() if p in both}
                ec["similarities"] = {p: v for p, v in em["similarities"].items() if p in both}
                if a.relax_aletheia and "~" in setup[2]:   # same tolerance as the embedding method, on a COPY
                    ac["similarities"] = copy.deepcopy(ac["similarities"])
                    relax_copy(ns, ac, float(setup[2].split("~", 1)[1]))
                al_common.append(ac), em_common.append(ec)
            res = {"aletheia_common": run_original(ns, al_common, mode), "embeddings_common": run_original(ns, em_common, mode),
                   "aletheia_all": run_original(ns, al_used, mode), "embeddings_all": run_original(ns, em_all, mode),
                   "brackets": {}}
            for br in ("1", "2-3", "4-9", "10-23", "24+"):
                pick = lambda rs: [r for r in rs if bracket(len(r["groundTruth"])) == br]  # noqa: E731
                res["brackets"][br] = {"bundles": len([r for r in pick(al_common) if r["similarities"]]),
                                       "aletheia": run_original(ns, pick(al_common), mode),
                                       "embeddings": run_original(ns, pick(em_common), mode)}
            summary.setdefault(mode, {})[setup_name] = res
            instances.setdefault(mode, {})[setup_name] = {"aletheia": _instance_rows(al_used, mode),
                                                          "method": _instance_rows(em_all, mode)}
            lines += _section(mode, setup_name, res)
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    (out / "instances.json").write_text(json.dumps(instances))   # per instance: detected versions (for voting)
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


def _row(name, s):
    mmp = " / ".join(str(x) for x in s["correct_major_minor_patch"])
    return f"| {name} | {s['instances']} | {mmp} | {s['correct_and_unique_pct']} | {s['mean_tied_versions']} / {s['median_tied']} |"


def _section(mode, setup_name, res):
    L = [f"## {mode}: {setup_name}", "",
         "| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |",
         "|---|---|---|---|---|",
         _row("**Aletheia** (common instances)", res["aletheia_common"]),
         _row("**Embeddings** (common instances)", res["embeddings_common"]),
         _row("Aletheia (all it scores)", res["aletheia_all"]),
         _row("Embeddings (all it scores)", res["embeddings_all"]), "",
         "| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | "
         "Embeddings unique % |", "|---|---|---|---|---|---|---|"]
    for br, x in res["brackets"].items():
        L.append(f"| {br} | {x['bundles']} | {x['aletheia']['instances']} | {x['aletheia']['correct_major_minor_patch'][2]} | "
                 f"{x['embeddings']['correct_major_minor_patch'][2]} | {x['aletheia']['correct_and_unique_pct']} | "
                 f"{x['embeddings']['correct_and_unique_pct']} |")
    return L + [""]


if __name__ == "__main__":
    sys.exit(main())
