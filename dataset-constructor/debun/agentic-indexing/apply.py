"""Apply the hand picks (picks.py) to every indexed version (all runs) -> hand/selection-hand.json (index-builders/index_debun_custom.py
format) and hand/report.md (per group + source: the alternative taken; groups where versions differ; versions
no alternative fits). Read-only towards the existing work folders.

Usage (repository root): python3 dataset-constructor/debun/agentic-indexing/apply.py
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
sys.path.insert(0, str(Path(__file__).parent))
from picks import ALL, PICKS, VERSION_PICKS  # noqa: E402

SEL = {"cdnjs": "selection-cdn.json", "github": "selection-github.json",
       "npm-repaired": "selection-repair.json", "cdnjs-repair": "selection-repair.json"}
SRC = {"npm-repaired": "npm", "cdnjs-repair": "cdnjs"}
EXCL = re.compile(r"(^|/)(i18n|locale|locales|test|tests|__tests__)(/|$)")


def mm(v):
    return tuple(int(x) for x in v.split(".")[:2])


def in_groups(spec, v):
    if spec == ALL:
        return True
    if isinstance(spec, tuple):
        return mm(spec[0]) <= mm(v) <= mm(spec[1])
    return ".".join(v.split(".")[:2]) in spec


def resolve(alt, root, keep):
    out = []
    for tok in alt:
        if tok == "KEEP":
            if not keep:
                return None
            out += keep
        elif tok.startswith("TREE:"):
            d = root / tok[5:]
            if not d.is_dir():
                return None
            out += sorted(str(p.relative_to(root)) for p in d.rglob("*.js") if not EXCL.search(str(p.relative_to(root))))
        elif tok.startswith("GLOB:"):
            got = sorted(str(p.relative_to(root)) for p in root.glob(tok[5:]) if not p.name.endswith(".min.js"))
            if not got:
                return None
            out += got
        elif tok.startswith("REFS:"):
            f = root / tok[5:]
            if not f.is_file():
                return None
            refs = re.findall(r"'([^']+\.js)'", f.read_text(encoding="utf-8-sig"))
            if not refs or not all((root / r).is_file() for r in refs):
                return None
            out += refs
        else:
            if not (root / tok).is_file():
                return None
            out.append(tok)
    return out


def main():
    sd = {}
    for f in set(SEL.values()):
        for e in json.loads((PLANS / f).read_text()):
            if e.get("source_dir"):
                sd[(e["package"], e["version"])] = e["source_dir"]
    rows = [r for r in csv.DictReader(open(PROJ.parents[1] / "dataset/debun/provenance.csv")) if r["indexed"] == "yes" and r["files"]]
    selection, groups, unmatched = [], defaultdict(list), []
    for r in rows:
        pkg, v = r["package"], r["version"].split(" ")[0]
        src = SRC.get(r["source"], r["source"])
        root = Path(sd.get((pkg, v)) or PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/npm/mirror" / f"{pkg.replace('/', '+')}@{v}")
        keep = r["files"].split(";")
        rule = next((x for x in PICKS.get(pkg, []) if in_groups(x["groups"], v)
                     and (x["sources"] == ALL or src in x["sources"])), None)
        files, alt_i = keep, "no rule"
        if rule:
            for i, alt in enumerate(rule["alts"]):
                got = resolve(alt, root, keep)
                if got:
                    files, alt_i = got, i
                    break
            else:
                unmatched.append((pkg, v, src))
                alt_i = "none fits: kept"
        if (pkg, v) in VERSION_PICKS:
            files, why = VERSION_PICKS[(pkg, v)]
            if not all((root / f).is_file() for f in files):
                raise SystemExit(f"VERSION_PICKS {pkg}@{v}: missing file(s)")
            alt_i, rule = "version", {"why": why}
        g = (pkg, ".".join(v.split(".")[:2]), src)
        groups[g].append((v, alt_i, files, keep))
        selection.append({"package": pkg, "version": v, "source": r["source"], "source_dir": str(root), "files": files,
                          "method": "agent-hand", "by": "Claude (agent), dataset-constructor/debun/agentic-indexing/picks.py",
                          "rule": f"hand:{alt_i}", "note": rule["why"] if rule else "no rule: existing selection",
                          "same_as_before": files == keep})
    out = PROJ / "hand"
    with open(out / "versions.txt", "w") as fh:
        for e in selection:
            root = Path(e["source_dir"])
            kb = sum((root / f).stat().st_size for f in e["files"]) // 1024
            f = e["files"]
            fh.write(f"{e['package']}\t{e['version']}\t{SRC.get(e['source'], e['source'])}\t{e['rule']}\t{len(f)}f\t{kb}K\t"
                     f"{';'.join(f[:3])}{f' (+{len(f) - 3})' if len(f) > 3 else ''}\n")
    (out / "selection-hand.json").write_text(json.dumps(selection, indent=1))
    lines = ["# Hand selection: report\n",
             f"{len(selection)} versions; changed {sum(not e['same_as_before'] for e in selection)}; "
             f"groups (package x major.minor x source) {len(groups)}; no alternative fits: {len(unmatched)}\n"]
    mixed = [(g, l) for g, l in sorted(groups.items()) if len({tuple(x[2]) if x[1] != 0 or True else 0 for x in l}) > 1
             and len({x[1] for x in l}) > 1]
    lines.append(f"\n## Groups whose versions took different alternatives ({len(mixed)})\n")
    for g, l in mixed:
        lines.append(f"- {g[0]} {g[1]} [{g[2]}]: " + ", ".join(f"{v}->alt {a} ({';'.join(f[:2])}{'...' if len(f) > 2 else ''})" for v, a, f, _ in l))
    lines.append(f"\n## No alternative fits ({len(unmatched)})\n")
    lines += [f"- {p} {v} [{s}]" for p, v, s in unmatched]
    lines.append("\n## Changed groups\n")
    for g, l in sorted(groups.items()):
        ch = [x for x in l if x[2] != x[3]]
        if ch:
            f = ch[0][2]
            lines.append(f"- {g[0]} {g[1]} [{g[2]}] {len(ch)}/{len(l)}: {';'.join(f[:3])}{f' (+{len(f) - 3})' if len(f) > 3 else ''}"
                         f"  (was {';'.join(ch[0][3][:2])}{'...' if len(ch[0][3]) > 2 else ''})")
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print(lines[1])
    print("\n".join(lines[2:lines.index(f'\n## No alternative fits ({len(unmatched)})\n') + 1 + len(unmatched)]))


if __name__ == "__main__":
    main()
