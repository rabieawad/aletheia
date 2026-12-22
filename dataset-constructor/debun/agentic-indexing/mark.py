"""Record the per-version review of one package in hand/explicit.tsv: every row of the package gets
reason "checked: <reason>"; edits (JSON on stdin: {"<version>": {"files": [...], "reason": "..."}}) replace a row's files.
Usage: python3 dataset-constructor/debun/agentic-indexing/mark.py <package> [< edits.json]
"""
import csv
import json
import sys
from pathlib import Path

TSV = (Path(__file__).resolve().parents[3] / "results/debun") / "hand/explicit.tsv"
pkg = sys.argv[1]
edits = json.loads(sys.stdin.read() or "{}") if not sys.stdin.isatty() else {}
rows = list(csv.DictReader(open(TSV), delimiter="\t"))
n = 0
for r in rows:
    if r["package"] != pkg:
        continue
    e = edits.pop(r["version"], None)
    base = r["reason"].removeprefix("draft: ").removeprefix("checked: ")
    if e:
        miss = [f for f in e["files"] if not (Path(r["source_dir"]) / f).is_file()]
        if miss:
            raise SystemExit(f"{pkg}@{r['version']}: missing {miss}")
        r["files"], base = ";".join(e["files"]), e["reason"]
    r["reason"] = "checked: " + base
    n += 1
if edits:
    raise SystemExit(f"unknown versions: {list(edits)}")
with open(TSV, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader()
    w.writerows(rows)
print(pkg, n, "rows checked")
