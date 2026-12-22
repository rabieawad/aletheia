"""Metrics, computed by the authors' own code.

real_version_detection() and the redefined metric() are executed from the ORIGINAL notebook
detection-methods/aletheia/aletheia-original-code/evaluation/real-aletheia.ipynb (cells are read from the .ipynb at runtime), together with
the original evaluation/common.py. Only the vulnerability lookups are stubbed (Metric 3 needs a vulndb).
"""
from __future__ import annotations

import collections
import contextlib
import csv
import io
import json
import statistics
import sys
from functools import reduce

from .config import MODES, ORIG_EVAL, Config
from .detect import _score, collect_results
from .detect import truth_pairs
from .util import write_json

NOTEBOOK = ORIG_EVAL / "real-aletheia.ipynb"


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


def evaluate(cfg: Config) -> dict:
    ns = _load_original_functions()
    summary = {}
    rows = []
    for mode in cfg.modes:
        results = collect_results(cfg, mode)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            stats = ns["real_version_detection"](results, nocomp=(mode == "no-compartments"))
        printed = buf.getvalue()
        summary[mode] = _summarise(stats, results, printed)
        rows += _instance_rows(results, mode)
    summary["_settings"] = {"k": cfg.k, "w": cfg.w, "query_transpile": cfg.query_transpile,
                            "webpack_version": cfg.webpack_version}
    summary["_note"] = ("Correct = difference-existence metric (Table 2). Computed by real_version_detection() "
                        "from the original real-aletheia.ipynb. Instances whose true version is not in the index "
                        "are skipped by that function ('skipped_not_indexed').")
    write_json(cfg.results_dir / "metrics.json", summary)
    _write_csv(cfg.results_dir / "detections.csv", rows)
    return summary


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


def _write_csv(path, rows):
    cols = ["bundle", "mode", "package", "true_version", "detected_versions", "score", "status"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def format_table(summary: dict) -> str:
    lines = ["| Mode | Instances | Correct (maj/min/patch) | Correct by pkg | Mean error | Correct & unique | "
             "Mean tied versions | Median tied versions (Q1–Q3) |", "|---|---|---|---|---|---|---|---|"]
    for mode in MODES:
        s = summary.get(mode)
        if not s:
            continue
        f = lambda xs, suf="%": "/".join("-" if x is None else f"{x}{suf}" for x in xs)  # noqa: E731
        lines.append(f"| {mode} | {s['instances']} | {f(s['correct_major_minor_patch'])} | "
                     f"{f(s['correct_by_pkg_major_minor_patch'])} | {f(s['mean_error_major_minor_patch'], '')} | "
                     f"{s['correct_and_unique_pct']}% | {s['mean_tied_versions']} | {_median_iqr(s)} |")
    return "\n".join(lines)


def _median_iqr(s: dict) -> str:
    t = s.get("tied_versions")
    if not t:
        return "-"
    return f"{t['median']} ({t['q1_lower_half_median']}–{t['q3_upper_half_median']})"


def evaluate_random_parts(cfg: Config, parts: int = 3, seed: int = 0) -> dict:
    """Shuffle the evaluated bundles (seeded) into `parts` equal-sized groups and evaluate each group separately.
    The same bundle ids are used for every mode. Nothing is written to disk."""
    import random

    ns = _load_original_functions()
    by_mode = {mode: {r["id"]: r for r in collect_results(cfg, mode)} for mode in cfg.modes}
    ids = sorted(set.intersection(*(set(d) for d in by_mode.values()))) if by_mode else []
    random.Random(seed).shuffle(ids)
    groups = [sorted(ids[i::parts]) for i in range(parts)]
    out = {"seed": seed, "parts": parts, "bundles": len(ids), "groups": []}
    for i, group in enumerate(groups, 1):
        g = {"part": i, "bundle_ids": group, "modes": {}}
        for mode, results_by_id in by_mode.items():
            results = [results_by_id[b] for b in group]
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                stats = ns["real_version_detection"](results, nocomp=(mode == "no-compartments"))
            g["modes"][mode] = _summarise(stats, results, buf.getvalue())
        out["groups"].append(g)
    return out
