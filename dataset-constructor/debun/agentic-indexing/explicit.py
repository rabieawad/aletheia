"""Explicit hand selection: hand/explicit.tsv has ONE line per version (package, version, source, files, reason),
each decided by hand in the per-version review (hand/explicit-review.txt). No rules: this table alone is the selection.

  python3 dataset-constructor/debun/agentic-indexing/explicit.py init     # first draft of the table from hand/selection-hand.json
  python3 dataset-constructor/debun/agentic-indexing/explicit.py review   # folder candidates next to every version's pick
  python3 dataset-constructor/debun/agentic-indexing/explicit.py build    # check the table (files exist) -> hand/selection-explicit.json
"""
import csv
import json
import os
import re
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
H = PROJ / "hand"
TSV = H / "explicit.tsv"
COLS = ["package", "version", "source", "files", "reason", "source_dir"]
SKIP = re.compile(r"(^|/)(node_modules|tests?|__tests__|spec|docs?|examples?|demos?|benchmarks?|coverage|fixtures|"
                  r"externalDocs|oldExamples|vendor|i18n|locales?|types|typings)(/|$)")


def vkey(v):
    return [int(x) if x.isdigit() else 0 for x in re.split(r"[.\-+]", v)[:3]]


def load():
    return list(csv.DictReader(open(TSV), delimiter="\t"))


def init():
    rows = []
    for e in json.loads((H / "selection-hand.json").read_text()):
        rows.append({"package": e["package"], "version": e["version"], "source": e["source"],
                     "files": ";".join(e["files"]), "reason": "draft: " + e["note"], "source_dir": e["source_dir"]})
    rows.sort(key=lambda r: (r["package"], vkey(r["version"])))
    with open(TSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "rows ->", TSV)


def candidates(root):
    """Entry-like .js files of a version folder: top level, dist/, build/, umd/, lib/ root, cjs/ (no tests, docs ...)."""
    out = []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root).replace(os.sep, "/")
        rel = "" if rel == "." else rel
        if SKIP.search(rel) or rel.count("/") > 1:
            dn[:] = []
            continue
        for f in fn:
            if f.endswith((".js", ".cjs", ".mjs")):
                p = f"{rel}/{f}" if rel else f
                out.append((p, os.path.getsize(os.path.join(dp, f))))
    out.sort(key=lambda x: -x[1])
    return out


def review():
    rows = load()
    lines, prev = [], None
    run = []

    def flush():
        if not run:
            return
        r0 = run[0]
        vs = ", ".join(r["version"] for r in run)
        f = r0["files"].split(";")
        lines.append(f"  [{r0['source']}] {vs}\n      pick ({len(f)}): {';'.join(f[:4])}{f' (+{len(f) - 4})' if len(f) > 4 else ''}"
                     f"\n      folder: {run[0]['_cand']}")

    for r in rows:
        if prev != r["package"]:
            flush()
            run = []
            lines.append(f"\n# {r['package']}")
            prev = r["package"]
        c = candidates(r["source_dir"])
        sig = ", ".join(f"{p} {s // 1024}K" for p, s in c[:8]) + (f" (+{len(c) - 8} more)" if len(c) > 8 else "")
        names = tuple(sorted(p for p, _ in c[:8]))
        r["_cand"], r["_key"] = sig, (r["source"], names, r["files"])
        if run and run[-1]["_key"] == r["_key"]:
            run.append(r)
        else:
            flush()
            run = [r]
    flush()
    (H / "explicit-review.txt").write_text("\n".join(lines) + "\n")
    print(len(lines), "lines ->", H / "explicit-review.txt")


def build():
    rows, bad = load(), []
    sel = []
    for r in rows:
        files = [f for f in r["files"].split(";") if f]
        root = Path(r["source_dir"])
        miss = [f for f in files if not (root / f).is_file()]
        if not files or miss:
            bad.append((r["package"], r["version"], miss or "no files"))
            continue
        sel.append({"package": r["package"], "version": r["version"], "source": r["source"], "source_dir": r["source_dir"],
                    "files": files, "method": "agent-hand", "by": "Claude (agent), hand/explicit.tsv",
                    "rule": "explicit", "note": r["reason"]})
    if bad:
        raise SystemExit(f"{len(bad)} rows with missing files: {bad[:10]}")
    (H / "selection-explicit.json").write_text(json.dumps(sel, indent=1))
    print(len(sel), "versions ->", H / "selection-explicit.json")


if __name__ == "__main__":
    {"init": init, "review": review, "build": build}[sys.argv[1]]()
