"""Compare Aletheia's detection with the ORIGINAL index (work/results) and with the COMPLETED index
(work-complete/results): overall metrics and every instance whose status or tied versions changed.

    python projects/top-50/work-complete/compare_results.py   -> work-complete/results/changes.md (+ printed)
"""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD, NEW = HERE.parent / "work" / "results", HERE / "results"
MODES = ["compartments", "no-compartments"]


def load(p):
    return {(r["bundle"], r["mode"], r["package"]): r for r in csv.DictReader(open(p / "detections.csv"))}


def nver(r):
    return len(r["detected_versions"].split()) if r and r["detected_versions"] else 0


mo, mn = json.loads((OLD / "metrics.json").read_text()), json.loads((NEW / "metrics.json").read_text())
o, n = load(OLD), load(NEW)
out = ["# Detection: original index vs completed index", "",
       "| Mode | Index | Instances | Correct maj/min/patch % | Correct & unique % | Tied mean | Tied median |",
       "|---|---|---|---|---|---|---|"]
for m in MODES:
    for name, x in (("original", mo[m]), ("completed", mn[m])):
        t = x["tied_versions"]
        out.append(f"| {m} | {name} | {x['instances']} | {' / '.join(map(str, x['correct_major_minor_patch']))} | "
                   f"{x['correct_and_unique_pct']} | {t['mean']} | {t['median']} |")
for m in MODES:
    rows, kinds = [], Counter()
    for k in sorted(set(o) | set(n)):
        if k[1] != m:
            continue
        a, b = o.get(k), n.get(k)
        sa, sb = (a or {}).get("status", "(not in run)"), (b or {}).get("status", "(not in run)")
        if sa != sb:
            kind = f"{sa} -> {sb}"
        elif a and b and a["detected_versions"] != b["detected_versions"]:
            kind = f"{sa}, ties {nver(a)} -> {nver(b)}"
        else:
            continue
        kinds[kind.split(",")[0] if "ties" in kind else kind] += 1
        rows.append(f"| {k[2]} | {(b or a)['true_version']} | {k[0]} | {sa} | {sb} | {nver(a)} | {nver(b)} |")
    out += ["", f"## {m}: {len(rows)} instances changed", "",
            ", ".join(f"{c}x {k}" for k, c in kinds.most_common()) or "none", "",
            "| Package | True version | Bundle | Status before | Status after | Tied before | Tied after |",
            "|---|---|---|---|---|---|---|"] + rows
text = "\n".join(out) + "\n"
(NEW / "changes.md").write_text(text)
print(text)
