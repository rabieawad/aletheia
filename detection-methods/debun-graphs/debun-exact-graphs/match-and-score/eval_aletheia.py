"""Step 4: score a method's detected versions with Aletheia's own evaluation, next to Aletheia on the same instances.

Aletheia's own scoring, real_version_detection() from the authors' notebook (aletheia_score.py loads it unchanged),
scores both. Aletheia's results are <aletheia>/<bundle>/result.<mode>.json; the method's result is written in the
same format: per package the detected versions score 1, every other version 0, so the notebook's "top-scoring
versions" are exactly the detected ones (ties count as correct, as for Aletheia).

  --matched   one version database for both: per package only the versions that have fingerprints in Aletheia's
              index (rightTotal > 0) and units in the method's index; Aletheia's results are restricted to them
  modes       compartments (the bundle split by package with its source map; a package is scored only if Aletheia
              has a compartment for it) and no-compartments (the whole bundle)
  instances   "common" = the (bundle, package) pairs both methods can score; "all" = all each method can score

  python eval_aletheia.py --root <run folder> --aletheia <Aletheia's detections> --matched --tau 0.8 [--pkg-prefix units]
  options: --tokens 20 --kinds functions --methods intersection (comma lists: every combination is scored)
Output: <root>/match/eval-aletheia[-matched]<--out-suffix>/ report.md, summary.json, instances.json (per instance:
the detected versions)
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import simcache  # noqa: E402
from aletheia_score import NOTEBOOK, ORIG_EVAL, _instance_rows, _load_original_functions, _summarise  # noqa: E402
from versions import detect_versions  # noqa: E402

MODES = ("compartments", "no-compartments")
BRACKETS = ("1", "2-3", "4-9", "10-23", "24+")   # packages in the bundle


def bracket(n: int) -> str:
    return "1" if n == 1 else "2-3" if n <= 3 else "4-9" if n <= 9 else "10-23" if n <= 23 else "24+"


def load_aletheia() -> dict:
    """The notebook's functions (real_version_detection, metric, ...) with ITS common.py. Our embeddings/common
    package has the same name, so it is moved out of the way meanwhile."""
    ours = {k: sys.modules.pop(k) for k in list(sys.modules) if k == "common" or k.startswith("common.")}
    path = sys.path[:]
    sys.path[:] = [str(ORIG_EVAL)] + [x for x in path if Path(x).resolve() != HERE]
    try:
        return _load_original_functions()
    finally:
        sys.path[:] = path
        for k in [k for k in sys.modules if k == "common" or k.startswith("common.")]:
            del sys.modules[k]
        sys.modules.update(ours)


def notebook_report_cells() -> list[str]:
    """The notebook's two cells that print its report (Metrics 1-3 and the package distribution)."""
    cells = ["".join(c["source"]) for c in json.loads(NOTEBOOK.read_text())["cells"] if c["cell_type"] == "code"]
    first = next(i for i, c in enumerate(cells) if c.startswith('print(f"Total results'))
    return cells[first:first + 2]


REPORT_CELLS = notebook_report_cells()


def score(ns: dict, results: list[dict], mode: str) -> dict:
    """Aletheia's real_version_detection() on these results, its own printed report, and our summary of it."""
    with contextlib.redirect_stdout(io.StringIO()) as printed:
        stats = ns["real_version_detection"](results, nocomp=(mode == "no-compartments"))
    s = _summarise(stats, results, printed.getvalue())
    with contextlib.redirect_stdout(io.StringIO()) as report:
        try:
            g = dict(ns, stats=stats)
            for cell in REPORT_CELLS:
                exec(cell, g)
        except ValueError as e:   # the notebook's compute_statistics() fails on an empty subset
            print(f"(no report: {e})")
    keys = ("instances", "packages", "correct_major_minor_patch", "correct_by_pkg_major_minor_patch",
            "correct_and_unique_pct", "mean_tied_versions")
    return {"notebook": report.getvalue()} | {k: s[k] for k in keys} | {"median_tied": (s.get("tied_versions") or {}).get("median")}


def with_sims(r: dict, sims: dict) -> dict:
    """A copy of result r with other similarities."""
    out = copy.deepcopy({k: v for k, v in r.items() if k != "similarities"})
    out["similarities"] = sims
    return out


def bundle_results(r: dict, d: dict | None, mode: str, setup: tuple, a) -> tuple[dict, dict]:
    """For one bundle: (Aletheia's result, restricted to the matched database if --matched; the method's result)."""
    kinds, min_tokens, method = setup
    al_sims = {} if a.matched else r.get("similarities", {})
    me_sims = {}
    for pkg in (d["packages"] if d else []):
        theirs = r.get("similarities", {}).get(pkg)
        if mode == "compartments" and pkg not in r.get("similarities", {}):
            continue   # Aletheia has no compartment for it: not scored in this mode
        allowed = None
        if a.matched:
            allowed = {v for v, x in (theirs or {}).items() if x.get("rightTotal", 0) > 0} & set(d["packages"][pkg]["versions"])
            if not allowed:
                continue
            al_sims[pkg] = {v: x for v, x in theirs.items() if v in allowed}
        versions, det = detect_versions(d, pkg, mode, a.tau, a.eps, kinds, min_tokens, method, allowed)
        me_sims[pkg] = {v: {"covered": int(v in det), "leftTotal": 1, "rightTotal": 1} for v in versions}
    return with_sims(r, al_sims), with_sims(r, me_sims)


def common(al: dict, me: dict, truth: dict) -> tuple[dict, dict]:
    """Both results restricted to the packages both can score (the true version is a candidate for both)."""
    both = {p for p in me["similarities"] if al["similarities"].get(p) and truth.get(p) in me["similarities"][p]
            and truth.get(p) in al["similarities"][p]}
    pick = lambda r: with_sims(r, {p: x for p, x in r["similarities"].items() if p in both})  # noqa: E731
    return pick(al), pick(me)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True, help="run folder with match/simcache-<pkg-prefix>/")
    ap.add_argument("--aletheia", type=Path, required=True, help="Aletheia's detections: <bundle>/result.<mode>.json")
    ap.add_argument("--pkg-prefix", default="units-complete")
    ap.add_argument("--tau", type=float, default=0.8, help="minimum similarity for a bundle unit to count")
    ap.add_argument("--eps", type=float, default=1e-3, help="similarities this close count as equal")
    ap.add_argument("--matched", action="store_true", help="one version database for both (see above)")
    ap.add_argument("--tokens", "--sweep-tokens", default="20", help="minimum tokens of a unit, e.g. 10,20")
    ap.add_argument("--kinds", "--sweep-kinds", default="functions", help="all, functions, functions+classes, no-exports")
    ap.add_argument("--methods", "--sweep-methods", default="intersection", help="intersection, weight, intersection+weight")
    ap.add_argument("--out-suffix", default="", help="added to the output folder name")
    a = ap.parse_args(argv)
    setups = {f"{k} >={n}, {m}": (k, int(n), m) for k in a.kinds.split(",") for m in a.methods.split(",")
              for n in a.tokens.split(",")}
    cache = a.root.resolve() / "match" / f"simcache-{a.pkg_prefix}"
    out = a.root.resolve() / "match" / ("eval-aletheia" + ("-matched" if a.matched else "") + a.out_suffix)
    out.mkdir(parents=True, exist_ok=True)
    ns = load_aletheia()
    lines = ["# Method vs Aletheia, scored by Aletheia's own real_version_detection()", "",
             f"Aletheia: {a.aletheia}. Method: similarity cache {cache.name}, tau {a.tau}. Correct = the true version is "
             "among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.", ""]
    if a.matched:
        lines += ["**Matched database:** per package, both methods choose only among the versions with fingerprints in "
                  "Aletheia's index AND units in the method's index; an instance counts only if its true version is one "
                  "of them.", ""]
    summary, instances = {}, {}
    for mode in MODES:
        aletheia = [json.loads(f.read_text()) for f in sorted(a.aletheia.glob(f"*/result.{mode}.json"))]
        for name, setup in setups.items():
            al_all, me_all, al_common, me_common = [], [], [], []
            for r in aletheia:
                f = cache / f"{r['id']}.npz"
                d = simcache.load(f) if f.exists() else None
                al, me = bundle_results(r, d, mode, setup, a)
                ac, mc = common(al, me, d["meta"]["truth"] if d else {})
                al_all.append(al), me_all.append(me), al_common.append(ac), me_common.append(mc)
            res = {"aletheia_common": score(ns, al_common, mode), "embeddings_common": score(ns, me_common, mode),
                   "aletheia_all": score(ns, al_all, mode), "embeddings_all": score(ns, me_all, mode), "brackets": {}}
            for br in BRACKETS:   # by the number of packages in the bundle
                ac = [r for r in al_common if bracket(len(r["groundTruth"])) == br]
                mc = [r for r in me_common if bracket(len(r["groundTruth"])) == br]
                res["brackets"][br] = {"bundles": sum(1 for r in ac if r["similarities"]),
                                       "aletheia": score(ns, ac, mode), "embeddings": score(ns, mc, mode)}
            summary.setdefault(mode, {})[name] = res
            instances.setdefault(mode, {})[name] = {"aletheia": _instance_rows(al_all, mode),
                                                    "method": _instance_rows(me_all, mode)}
            lines += section(mode, name, res)
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    (out / "instances.json").write_text(json.dumps(instances))
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


def row(name: str, s: dict) -> str:
    mmp = " / ".join(str(x) for x in s["correct_major_minor_patch"])
    return f"| {name} | {s['instances']} | {mmp} | {s['correct_and_unique_pct']} | {s['mean_tied_versions']} / {s['median_tied']} |"


def section(mode: str, name: str, res: dict) -> list[str]:
    lines = [f"## {mode}: {name}", "",
             "| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |",
             "|---|---|---|---|---|",
             row("**Aletheia** (common instances)", res["aletheia_common"]),
             row("**Method** (common instances)", res["embeddings_common"]),
             row("Aletheia (all it scores)", res["aletheia_all"]),
             row("Method (all it scores)", res["embeddings_all"]), "",
             "| packages in bundle | bundles | instances | Aletheia patch % | Method patch % | Aletheia unique % | "
             "Method unique % |", "|---|---|---|---|---|---|---|"]
    for br, x in res["brackets"].items():
        lines.append(f"| {br} | {x['bundles']} | {x['aletheia']['instances']} | {x['aletheia']['correct_major_minor_patch'][2]} | "
                     f"{x['embeddings']['correct_major_minor_patch'][2]} | {x['aletheia']['correct_and_unique_pct']} | "
                     f"{x['embeddings']['correct_and_unique_pct']} |")
    return lines + [""]


if __name__ == "__main__":
    sys.exit(main())
