"""Experiment: react versions 15+ indexed together with the react-dom of the same version (react and react-dom are
released in lockstep; sites bundle both, and the ground truth names react). react-dom comes from the local npm mirror
of results/top-50 (read-only). Per react version a combined folder hand/react-combined/react@<v>/ holds the react
picks of hand/explicit.tsv plus react-dom/<files>. Output: hand/selection-react-dom.json (all 2,989 versions; only
react 15+ changed).
  15.x   react-dom/dist/react-dom.js
  16-18  react-dom/cjs/react-dom.production.min.js, react-dom/cjs/react-dom.development.js
  19     react-dom/cjs/react-dom{,-client}.{production,development}.js
"""
import json, os, shutil
from pathlib import Path
PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
RD = PROJ.parent / "top-50/work/download/mirror"
OUT = PROJ / "hand/react-combined"


def rd_files(v):
    m = int(v.split(".")[0])
    if m == 15:
        return ["dist/react-dom.js"]
    if m <= 18:
        return ["cjs/react-dom.production.min.js", "cjs/react-dom.development.js"]
    return ["cjs/react-dom.production.js", "cjs/react-dom.development.js",
            "cjs/react-dom-client.production.js", "cjs/react-dom-client.development.js"]


sel = json.loads((PROJ / "hand/selection-explicit.json").read_text())
n = 0
for e in sel:
    if e["package"] != "react" or int(e["version"].split(".")[0]) < 15:
        continue
    v = e["version"]
    d = OUT / f"react@{v}"
    for f in e["files"]:
        (d / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(Path(e["source_dir"]) / f, d / f)
    add = []
    for f in rd_files(v):
        src = RD / f"react-dom@{v}" / f
        if not src.is_file():
            raise SystemExit(f"missing {src}")
        (d / "react-dom" / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, d / "react-dom" / f)
        add.append("react-dom/" + f)
    e["source_dir"], e["files"] = str(d), e["files"] + add
    e["note"] = e["note"] + "; + react-dom of the same version (" + ", ".join(rd_files(v)) + ")"
    n += 1
(PROJ / "hand/selection-react-dom.json").write_text(json.dumps(sel, indent=1))
print(n, "react versions combined;", len(sel), "versions ->", PROJ / "hand/selection-react-dom.json")
