"""The "max" file selector, run on every npm version of the standard run (work/): for each version, every plausible
entry point is built into a pseudo-bundle (dataset-constructor/debun/selector_max/select_max_candidates.mjs: the original wrapper,
rewriteImports() and swc minify) and its fingerprints are counted with dolospy (k, w of config.yaml). The selection is
then made per version: the candidate with the MOST fingerprints wins (ties: the original's files are kept).
Candidates with Node-only code (fs, child_process, vm, ...) are used only when nothing else exists. Excluded folders
(test, server, examples, ...) and JSON data never enter a candidate (select_max_candidates.mjs).
The ORIGINAL selection (work/selected-files/) is counted the same way for comparison but is never selectable.
Nothing in work/ or any other existing folder is changed; everything goes to work-selector/.

  work-selector/candidates/<pkg>@<v>/candidates.json   every candidate with files, node flag, fingerprints
  work-selector/candidates.csv                         one row per candidate
  work-selector/selection.json                         the choice per version, in index_custom.py's format
  work-selector/report.md                              per package: chosen type order, changed versions, outliers

Usage (repository root): .venv/bin/python dataset-constructor/debun/selector_max/select.py [--jobs 6]
"""
import argparse
import csv
import json
import os
import re
import statistics
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/tools"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
from aletheia_tools.config import load_config  # noqa: E402
from aletheia_tools.util import fs_name, load_dolospy  # noqa: E402

WORK = PROJ / "work"
OUT = PROJ / "work-selector"
CAND = OUT / "candidates"


def vkey(v):
    return [int(x) if x.isdigit() else 0 for x in re.split(r"[.\-+]", v)[:3]] + [v]


def jobs():
    man = json.loads((WORK / "index/_manifest.json").read_text())["packages"]
    out = []
    for pkg, ent in sorted(man.items()):
        for v in ent["versions"]:
            rec = WORK / "selected-files" / fs_name(pkg) / f"{v}.json"
            orig = [f["path"] for f in json.loads(rec.read_text())["files"] if f["exists"]] if rec.exists() else []
            out.append({"dir": str(WORK / "download/mirror" / f"{fs_name(pkg)}@{v}"), "id": f"{fs_name(pkg)}@{v}",
                        "pkg": pkg, "version": v, "original": orig})
    return out


def run_candidates(js, n):
    CAND.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PATH=str(REPO / ".deps/node/bin") + os.pathsep + os.environ["PATH"],
               NODE_OPTIONS=f"--import {REPO / 'detection-methods/aletheia/tools/js/alias-hook.mjs'}")
    procs = []
    for i in range(n):
        part = OUT / f"jobs-{i}.json"
        part.write_text(json.dumps(js[i::n]))
        log = open(OUT / f"candidates-{i}.log", "w")
        procs.append(subprocess.Popen(["node", "--max-old-space-size=4000", "--stack-size=20000",
                                       str(REPO / "dataset-constructor/debun/selector_max/select_max_candidates.mjs"), str(part), str(CAND)],
                                      env=env, stdout=log, stderr=subprocess.STDOUT))
    bad = [i for i, p in enumerate(procs) if p.wait() != 0]
    if bad:
        raise SystemExit(f"candidate stage failed in shard(s) {bad}; see work-selector/candidates-*.log")


_dp = _cfg = None


def count_dir(d):
    global _dp, _cfg
    if _dp is None:
        _cfg = load_config(str(PROJ.parents[1] / "configs/debun/aletheia.yaml"))
        _dp = load_dolospy(_cfg)
    d = Path(d)
    cs = json.loads((d / "candidates.json").read_text())
    if all("fp" in c for c in cs):
        return
    for c in cs:
        if c.get("code"):
            f = d / c["code"]
            ix = _dp.Index(_cfg.k, _cfg.w)
            ix.addToGroup("x", f.read_text())
            c["fp"] = len(json.loads(ix.serialize())["index"])
            f.unlink()
        else:
            c["fp"] = 0
    (d / "candidates.json").write_text(json.dumps(cs))


def choose(js):
    by_pkg = defaultdict(list)
    for j in js:
        by_pkg[j["pkg"]].append(j)
    selection, rows, report = [], [], ["# Max file selector: choices per package\n"]
    for pkg, vs in sorted(by_pkg.items()):
        vs.sort(key=lambda j: vkey(j["version"]))
        cands = {}
        for j in vs:
            cs = json.loads((CAND / j["id"] / "candidates.json").read_text())
            cands[j["version"]] = cs
            for c in cs:
                rows.append({"package": pkg, "version": j["version"], "candidate": c["name"], "alias": ";".join(c["alias"]),
                             "files": len(c["files"]), "bytes": c["bytes"], "node": c["node"], "fp": c["fp"],
                             "error": c.get("error", "")})
        n = len(vs)
        types = lambda c: ([c["name"]] if c["name"] != "original" else []) + c["alias"]
        report.append(f"\n## {pkg} ({n} versions)\n")
        changed = []
        for j in vs:
            v = j["version"]
            cs = cands[v]
            orig = next((c for c in cs if c["name"] == "original"), None)
            # selectable: every candidate but the bare original (an original whose files equal a candidate's is
            # selectable under that candidate's name, kept in its alias list)
            sel = [c for c in cs if types(c) and c["fp"]]
            ok = [c for c in sel if not c["node"]] or sel
            flag = ""
            if not ok:
                pick, flag = orig, "no candidate: original kept"
            else:
                # most fingerprints wins; on a tie the original's files are kept
                pick = max(ok, key=lambda c: (c["fp"], c["name"] == "original"))
                if pick["node"]:
                    flag = "node-only code"
            if pick is not None:
                pick = dict(pick, name=types(pick)[0] if types(pick) else "original")
            if pick is None or not pick["files"]:
                continue
            same = orig is not None and pick["files"] == orig["files"]
            selection.append({"package": pkg, "version": v, "source": "npm", "source_dir": j["dir"],
                              "files": pick["files"], "method": "max-selector", "rule": pick["name"],
                              "by": "dataset-constructor/debun/selector_max/select.py",
                              "note": flag, "fp_candidate": pick["fp"], "fp_original": orig["fp"] if orig else None,
                              "same_as_original": same})
            if not same:
                changed.append((v, orig["fp"] if orig else None, pick["fp"], pick["name"], len(pick["files"]), flag))
        report.append(f"Changed: {len(changed)} of {n} versions\n")
        if changed:
            report.append("| version | fp original | fp new | chosen | files | note |\n|---|---|---|---|---|---|")
            report += [f"| {v} | {a} | {b} | `{c}` | {f} | {fl} |" for v, a, b, c, f, fl in changed]
    with open(OUT / "candidates.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (OUT / "selection.json").write_text(json.dumps(selection, indent=1))
    # neighbour check, before and after
    def outliers(key):
        res = 0
        groups = defaultdict(list)
        for e in selection:
            groups[e["package"]].append(e)
        for pkg, l in groups.items():
            l.sort(key=lambda e: vkey(e["version"]))
            vals = [e[key] or 0 for e in l]
            for i, x in enumerate(vals):
                nb = vals[max(0, i - 4):i] + vals[i + 1:i + 5]
                m = statistics.median(nb) if nb else 0
                if m and (x < 0.5 * m or x > 2 * m):
                    res += 1
        return res
    summary = (f"\n\n# Summary\n\n{len(selection)} versions; changed {sum(not e['same_as_original'] for e in selection)}; "
               f"neighbour outliers (fp < 0.5x or > 2x the median of 4 versions each side): original "
               f"{outliers('fp_original')}, new {outliers('fp_candidate')}; node-only "
               f"{sum('node-only' in e['note'] for e in selection)}\n")
    (OUT / "report.md").write_text(report[0] + summary + "\n".join(report[1:]) + "\n")
    print(summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    js = jobs()
    print(f"{len(js)} npm versions")
    run_candidates(js, a.jobs)
    dirs = [str(CAND / j["id"]) for j in js]
    with ProcessPoolExecutor(a.jobs) as ex:
        for i, _ in enumerate(ex.map(count_dir, dirs, chunksize=4), 1):
            if i % 200 == 0:
                print(f"counted {i}/{len(dirs)}", flush=True)
    choose(js)


if __name__ == "__main__":
    main()
