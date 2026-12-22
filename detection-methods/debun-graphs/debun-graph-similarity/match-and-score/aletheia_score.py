"""Aletheia's scoring, for the methods other than Aletheia: real_version_detection() and metric() executed from the
authors' notebook (aletheia-eval/real-aletheia.ipynb, with its common.py: byte-identical copies of
detection-methods/aletheia/aletheia-original-code/evaluation/), plus our summary of what it returns.

Every function below is a verbatim copy of the same function in detection-methods/aletheia/run-aletheia/aletheia_runner/
(evaluate.py, detect.py); detection-methods/sync_match_and_score.py --check verifies that, and the notebook copies, so this
scores exactly as Aletheia's own evaluate.py.
"""
from __future__ import annotations

import collections
import json
import statistics
import sys
from functools import reduce
from pathlib import Path

ORIG_EVAL = Path(__file__).resolve().parent / "aletheia-eval"
NOTEBOOK = ORIG_EVAL / "real-aletheia.ipynb"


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


def _score(s: dict) -> float:
    # identical to the metric() redefined in the original notebooks
    return s["covered"] / s["leftTotal"] if s["leftTotal"] > 0 else 0


class _NoVulnDB:
    def is_vulnerable(self, pkg, version):
        return False


def _load_original_functions() -> dict:
    nb = json.loads(NOTEBOOK.read_text())
    cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
    metric_src = next(c for c in cells if "def metric(" in c)
    detect_src = next(c for c in cells if "def real_version_detection(" in c)
    if str(ORIG_EVAL) not in sys.path:
        sys.path.insert(0, str(ORIG_EVAL))
    ns: dict = {"collections": collections, "reduce": reduce, "vulndb": _NoVulnDB()}
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True  # do not create __pycache__ inside the original folder
    try:
        exec("from common import *", ns)  # original evaluation/common.py
    finally:
        sys.dont_write_bytecode = old
    exec(metric_src, ns)
    exec(detect_src, ns)
    return ns


def _summarise(stats, results, printed: str) -> dict:
    t = stats.total

    def pct(err):
        return round(100 * (1 - err / t), 2) if t else None

    def by_pkg(counter):
        vals = []
        for pkg in stats.packages:
            denom = stats.hasNoError.get(pkg, 0) + stats.hasPatchError.get(pkg, 0)
            if denom:
                vals.append(1 - counter.get(pkg, 0) / denom)
        return round(100 * statistics.mean(vals), 2) if vals else None

    diffs = stats.versionDifferences
    mean_err = [round(statistics.mean(d[i] for d in diffs), 3) if diffs else None for i in range(3)]
    return {
        "bundles": len(results),
        "bundles_without_compartments": sum(1 for r in results if r.get("noCompartments")),
        "instances": t,
        "packages": len(stats.packages),
        "correct_major_minor_patch": [pct(stats.majorError), pct(stats.minorError), pct(stats.patchError)],
        "correct_by_pkg_major_minor_patch": [by_pkg(stats.hasMajorError), by_pkg(stats.hasMinorError),
                                             by_pkg(stats.hasPatchError)],
        "mean_error_major_minor_patch": mean_err,
        "errors": {"major": stats.majorError, "minor": stats.minorError, "patch": stats.patchError,
                   "none": stats.noError},
        # Ties count as correct in the original metric. These show how often the result was a single version.
        "correct_and_unique_pct": round(100 * sum(stats.hasNoErrorAndUnique.values()) / t, 2) if t else None,
        "tied_versions": (tied := _tied_summary(results)),
        "mean_tied_versions": tied and tied["mean"],
        "median_tied_versions": tied and tied["median"],
        "skipped_not_indexed": printed.count("WARNING Skipping"),
    }


def _tied_counts(results) -> list[int]:
    """Per instance: how many versions share the top score."""
    counts = []
    for r in results:
        sims = r.get("similarities", {})
        for pkg, _ver in truth_pairs(r):
            if sims.get(pkg):
                scores = [_score(s) for s in sims[pkg].values()]
                counts.append(scores.count(max(scores)))
    return counts


def _tied_summary(results) -> dict | None:
    """Mean, median, and Q1/Q3 as the median of the lower/upper half (median itself excluded when n is odd)."""
    xs = sorted(_tied_counts(results))
    if not xs:
        return None
    n = len(xs)
    lower, upper = (xs[: n // 2], xs[(n + 1) // 2:]) if n > 1 else (xs, xs)
    q1, q3 = statistics.median(lower), statistics.median(upper)
    r = lambda v: round(v, 2)  # noqa: E731
    return {"n": n, "mean": r(statistics.mean(xs)), "median": r(statistics.median(xs)),
            "q1_lower_half_median": r(q1), "q3_upper_half_median": r(q3), "iqr": r(q3 - q1),
            "min": xs[0], "max": xs[-1]}


def _instance_rows(results, mode):
    rows = []
    for r in results:
        sims = r.get("similarities", {})
        for pkg, ver in truth_pairs(r):
            entry = sims.get(pkg) or {}
            if not entry:
                status, detected, score = "not_indexed_or_not_found", [], None
            else:
                scores = {v: _score(s) for v, s in entry.items()}
                top = max(scores.values())
                detected = sorted(v for v, s in scores.items() if s == top)
                score = round(top, 4)
                status = ("correct" if ver in detected else "wrong") if ver in scores else "true_version_not_indexed"
            if mode == "compartments" and r.get("noCompartments"):
                status = "no_compartments"
            rows.append({"bundle": r["id"], "mode": mode, "package": pkg, "true_version": ver,
                         "detected_versions": " ".join(detected), "score": score, "status": status})
    return rows
