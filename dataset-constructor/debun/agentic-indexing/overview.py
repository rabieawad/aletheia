"""Overview for the hand selection: per package and major.minor group, its versions, sources, the current pick
(provenance.csv, all runs) and the candidate build files of the group's LAST version (the folder it would be read from).
Read-only. -> hand/overview/<pkg>.txt

Usage (repository root): python3 dataset-constructor/debun/agentic-indexing/overview.py [pkg ...]
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
PLANS = Path(__file__).resolve().parents[1] / "dependency-downloader/plans"  # the file selections of the downloads
OUT = PROJ / "hand/overview"
SEL = {"cdnjs": "selection-cdn.json", "github": "selection-github.json",
       "npm-repaired": "selection-repair.json", "cdnjs-repair": "selection-repair.json"}
SKIP = re.compile(r"(^|/)(test|tests|__tests__|spec|node_modules|docs?|examples?|demos?|benchmarks?|coverage|fixtures)(/|$)")


def vkey(v):
    return [int(x) if x.isdigit() else 0 for x in re.split(r"[.\-+ ]", v)[:3]]


def source_dirs():
    d = {}
    for f in set(SEL.values()):
        for e in json.loads((PLANS / f).read_text()):
            if e.get("source_dir"):
                d[(e["package"], e["version"])] = e["source_dir"]
    return d


def js_files(root):
    out = []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root)
        if SKIP.search(rel.replace(os.sep, "/")):
            dn[:] = []
            continue
        for f in fn:
            if f.endswith((".js", ".mjs", ".cjs")):
                p = os.path.normpath(os.path.join(rel, f))
                out.append((p, os.path.getsize(os.path.join(dp, f))))
    return sorted(out)


def main(pkgs):
    sd = source_dirs()
    rows = defaultdict(list)
    for r in csv.DictReader(open(PROJ.parents[1] / "dataset/debun/provenance.csv")):
        if r["indexed"] == "yes" and r["files"]:
            rows[r["package"]].append(r)
    OUT.mkdir(parents=True, exist_ok=True)
    for pkg in pkgs or sorted(rows):
        groups = defaultdict(list)
        for r in sorted(rows[pkg], key=lambda r: vkey(r["version"])):
            v = r["version"].split(" ")[0]
            groups[".".join(v.split(".")[:2])].append(r)
        lines = [f"# {pkg}: {len(rows[pkg])} versions, {len(groups)} groups"]
        for g, rs in groups.items():
            picks = defaultdict(list)
            for r in rs:
                picks[r["files"]].append(r["version"].split(" ")[0] + ("" if r["source"] == "npm" else f"[{r['source']}]"))
            last = rs[-1]
            v = last["version"].split(" ")[0]
            folder = sd.get((pkg, v)) or str(PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/npm/mirror" / f"{pkg.replace('/', '+')}@{v}")
            lines.append(f"\n## {pkg} {g}  ({len(rs)} versions: {rs[0]['version']} .. {rs[-1]['version']})")
            for files, vs in picks.items():
                fl = files.split(";")
                fps = [r["fingerprints"] for r in rs if r["files"] == files]
                lines.append(f"  pick ({len(vs)}): {';'.join(fl[:4])}{f' ...(+{len(fl) - 4})' if len(fl) > 4 else ''}"
                             f"  fp {min(fps, key=int)}-{max(fps, key=int)}  [{', '.join(vs[:6])}{' ...' if len(vs) > 6 else ''}]")
            if os.path.isdir(folder):
                fs = js_files(folder)
                big = sorted(fs, key=lambda x: -x[1])[:12]
                lines.append(f"  files in {v} ({len(fs)} js): " + ", ".join(f"{p} {s // 1024}K" for p, s in big))
        (OUT / f"{pkg}.txt").write_text("\n".join(lines) + "\n")
        print(pkg, len(groups))


if __name__ == "__main__":
    main(sys.argv[1:])
