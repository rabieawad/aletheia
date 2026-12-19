"""Sensitivity check: Aletheia's metrics WITHOUT the instances where nothing was found (top score 0).

Aletheia's original real_version_detection() counts an instance as correct when the true version is among the
top-scoring versions. If every version scores 0 (no fingerprint of the package matched, e.g. the versions have no
fingerprints at all), every version is "top", so the instance counts as correct although nothing was detected.

Here the ORIGINAL function is run again (same code as aletheia/pipeline/aletheia_pipeline/evaluate.py) on the same results,
after removing the similarities of every package whose top score is 0 in that bundle. The original function then
skips those instances as "not indexed" (its own rule), so nothing else changes.

    .venv/bin/python projects/top-50/work-complete/evaluate_nonzero.py
    -> <work>/results/metrics-nonzero.json for the original (work/) and the completed (work-complete/) index,
       work-complete/results/nonzero.md (comparison table + the excluded instances)
"""
import contextlib
import copy
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "pipeline"))
from aletheia_pipeline.config import load_config  # noqa: E402
from aletheia_pipeline.detect import _score, collect_results  # noqa: E402
from aletheia_pipeline.evaluate import _load_original_functions, _summarise  # noqa: E402
from aletheia_pipeline.util import write_json  # noqa: E402

PROJECT = ROOT / "projects" / "top-50"
SETS = [("original", PROJECT / "config.yaml"), ("completed", PROJECT / "config-complete.yaml")]
KEYS = ["instances", "correct_major_minor_patch", "correct_by_pkg_major_minor_patch", "correct_and_unique_pct"]


def drop_zero(results):
    """Copy of the results without the similarities of packages whose best version scores 0."""
    out, dropped = [], []
    for r in results:
        r = copy.deepcopy(r)
        sims = r.get("similarities") or {}
        for pkg in list(sims):
            if sims[pkg] and max(_score(s) for s in sims[pkg].values()) == 0:
                del sims[pkg]
                dropped.append((r.get("id") or r.get("bundle") or "?", pkg))
        out.append(r)
    return out, dropped


ns = _load_original_functions()
table, excluded = [], {}
for name, conf in SETS:
    cfg = load_config(str(conf))
    res = {}
    for mode in cfg.modes:
        results = collect_results(cfg, mode)
        for label, rs in (("all", results), ("nonzero", None)):
            if rs is None:
                rs, dropped = drop_zero(results)
                excluded[(name, mode)] = dropped
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                stats = ns["real_version_detection"](rs, nocomp=(mode == "no-compartments"))
            res.setdefault(mode, {})[label] = _summarise(stats, rs, buf.getvalue())
    write_json(cfg.results_dir / "metrics-nonzero.json",
               {m: v["nonzero"] for m, v in res.items()} | {"_note": __doc__.strip().splitlines()[0]})
    for mode, v in res.items():
        for label in ("all", "nonzero"):
            x = v[label]
            t = x["tied_versions"]
            table.append(f"| {mode} | {name} | {'as Aletheia' if label == 'all' else 'without score-0'} | "
                         f"{x['instances']} | {' / '.join(map(str, x['correct_major_minor_patch']))} | "
                         f"{x['correct_and_unique_pct']} | {t['mean']} | {t['median']} |")

lines = ["# Aletheia's metrics with and without the instances where nothing was found (top score 0)", "",
         "| Mode | Index | Instances counted | Instances | Correct maj/min/patch % | Correct & unique % | Tied mean | "
         "Tied median |", "|---|---|---|---|---|---|---|---|"] + table + [""]
for (name, mode), d in excluded.items():
    lines += [f"## Excluded, {name} index, {mode}: {len(d)}", ""] + [f"- {b}: {p}" for b, p in sorted(d)] + [""]
out = PROJECT / "work-complete" / "results" / "nonzero.md"
out.write_text("\n".join(lines) + "\n")
print("\n".join(lines))
