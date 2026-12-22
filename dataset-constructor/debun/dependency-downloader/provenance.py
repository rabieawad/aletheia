"""One CSV that says, for every version of the clean-ground-truth libraries, where it comes from and how it was
processed: ../provenance.csv. Built only from the records the runs wrote (never from what was intended):

  work/          standard run (index-builders/index_debun_npm.py): npm via download.py, ORIGINAL fileSelector()
  work-cdn/      cdnjs versions npm lacks (scripts/download_cdn.py + scripts/bridge/select_cdn.py + index-builders/index_debun_custom.py)
  work-github/   GitHub-only tags (scripts/download_github.py + scripts/bridge/select_github.py + index-builders/index_debun_custom.py)
  work-repair/   npm versions the standard run lost (scripts/bridge/select_repair.py + index-builders/index_debun_custom.py)
  plans/version-sources.csv  every known version (npm / cdnjs / GitHub), for the versions never processed

Columns
  library_cdnjs, package, version          version as indexed (x.y.z; three.js revisions as 0.N.0)
  source                                   npm | cdnjs | github | npm-repaired | cdnjs-repair | -
  source_version                           the source's own name (cdnjs "1.7", GitHub tag "v2.8.3", ...)
  download_script                          what fetched the files
  selection                                fileSelector       the ORIGINAL Aletheia fileSelector() chose the files
                                           agent-rule:<id>    a rule decided by the agent (Claude), applied by a script
                                           agent-hand         a per-version choice made by the agent
                                           none               nothing selected (see status)
  selection_script                         the script that applied an agent selection (empty for fileSelector)
  files                                    the selected files, ";"-separated (from the selection record)
  pseudo_bundle                            built | empty (selected nothing) | -
  index_script, work_dir, indexed          the indexing run, its folder, yes/no (in that index's manifest)
  fingerprints                             number of distinct fingerprints (winnowed k-gram hashes) of the version in
                                           its index; 0 = the pseudo-bundle minified to nothing
  units                                    yes if function units were extracted from exactly these files
  in_ground_truth                          sites of ground-truth-clean.csv that use the version
  status, note                             why something was not processed, the agent's note, etc.
"""
import csv
import glob
import json
import os
import re
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
PLANS = Path(__file__).resolve().parent / "plans"  # the download plans and file selections (this folder)
RUNS = {
    "work": ("npm", "index-builders/index_debun_npm.py (pipeline: aletheia_pipeline.steps.ensure_index)", "pipeline download.py (download_source: mirror)"),
    "work-cdn": ("cdnjs", "index-builders/index_debun_custom.py", "scripts/download_cdn.py"),
    "work-github": ("github", "index-builders/index_debun_custom.py", "scripts/download_github.py"),
    "work-repair": ("repair", "index-builders/index_debun_custom.py", "scripts/bridge/select_repair.py"),
}
SEL_FILES = {"work-cdn": "selection-cdn.json", "work-github": "selection-github.json",
             "work-repair": "selection-repair.json"}


def norm(lib, v):
    if lib == "three.js" and re.fullmatch(r"r?\d+", v):
        return f"0.{v.lstrip('r')}.0"
    v = v.lstrip("vV")
    p = v.split(".")
    return ".".join(p + ["0"] * (3 - len(p))) if len(p) < 3 and all(x.isdigit() for x in p) else v


def main():
    vs = list(csv.DictReader(open(PLANS / "version-sources.csv")))
    lib_of = {r["npm_package"]: r["library_cdnjs"] for r in vs}
    gt = {}
    for r in csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv")):
        gt.setdefault((r["library_cdnjs"], norm(r["library_cdnjs"], r["version"])), []).append(r["site"])
    rows = {}  # (library, version) -> row ; later runs (repair) override earlier "not indexed" rows

    def put(row):
        key = (row["library_cdnjs"], row["version"])
        old = rows.get(key)
        if old and old["indexed"] == "yes" and row["indexed"] != "yes":
            # e.g. a repair that found nothing to do: its finding goes onto the existing row
            old["status"] = "; ".join(x for x in (old["status"], f"{row['work_dir']}: {row['status']}") if x)
            old["note"] = "; ".join(x for x in (old["note"], row["note"]) if x)
            return
        if old and old["indexed"] == "yes" and row["indexed"] == "yes":
            rows[(key[0], key[1] + f" ({row['source']})")] = row  # two sources indexed: keep both
            return
        rows[key] = row

    for work, (source, script, dl) in RUNS.items():
        wd = PROJ / work
        if not (wd / "index/_manifest.json").exists():
            continue
        man = json.loads((wd / "index/_manifest.json").read_text())["packages"]
        plan, dups = {}, []
        if work in SEL_FILES and (PLANS / SEL_FILES[work]).exists():
            for e in json.loads((PLANS / SEL_FILES[work]).read_text()):
                (dups.append(e) if e.get("duplicate_of") else plan.__setitem__((e["package"], e["version"]), e))
        units = {}
        for f in glob.glob(str(wd / "dataset/before-min/packages/*.summary.json")):
            s = json.loads(Path(f).read_text())
            units[s["package"]] = set(s.get("versionList", []))
        fps = {}
        for f in glob.glob(str(wd / "index/*.index.json")):
            d = json.loads(Path(f).read_text())
            cnt = {}
            for _h, members in d["index"]:
                for m in members:
                    cnt[m] = cnt.get(m, 0) + 1
            pk = Path(f).name.removesuffix(".index.json").replace("+", "/")
            for name, i in d["identifiers"]:
                fps[(pk, name)] = cnt.get(i, 0)
        fails = {(r["package"], r["version"]): r for r in csv.DictReader(open(wd / "selected-files/failures.csv"))} \
            if (wd / "selected-files/failures.csv").exists() else {}
        seen = set()
        for pkg, ent in man.items():
            idx = set(ent.get("versions", []))
            cand = set(idx) | set(ent.get("unavailable", [])) | {v for (p, v) in plan if p == pkg}
            for v in cand:
                rec_f = wd / "selected-files" / pkg.replace("/", "+") / f"{v}.json"
                rec = json.loads(rec_f.read_text()) if rec_f.exists() else None
                e = plan.get((pkg, v), {})
                lib = lib_of.get(pkg, e.get("library_cdnjs", pkg))
                files = [f["path"] for f in rec["files"] if f["exists"]] if rec else []
                if rec and rec.get("selected_by") == "override":
                    o = rec["override"]
                    selection = "agent-hand" if o["method"] == "agent-hand" else f"agent-rule:{o['rule']}"
                    sel_script = o["by"].split("applied by ")[-1] if o.get("by") and "applied by" in o["by"] else (o.get("by") or "")
                elif rec:
                    selection, sel_script = "fileSelector", ""
                else:
                    selection, sel_script = "none", ""
                src = source if source != "repair" else ("npm-repaired" if e.get("use_file_selector") else "cdnjs-repair")
                status = e.get("status", "")
                if (pkg, v) in fails:
                    status = f"{fails[(pkg, v)]['stage']} failed: {fails[(pkg, v)]['error'][:120]}"
                if not rec and not status:
                    status = e.get("note", "") and "not indexed: " + e.get("note", "")
                put({"library_cdnjs": lib, "package": pkg, "version": v, "source": src,
                     "source_version": e.get("source_version", v) if work != "work-github" else e.get("tag", v),
                     "download_script": dl, "selection": selection, "selection_script": sel_script,
                     "files": ";".join(files), "pseudo_bundle": ("built" if files else "empty (no fingerprints)") if rec else "-",
                     "index_script": script, "work_dir": work, "indexed": "yes" if v in idx else "no",
                     "fingerprints": fps.get((pkg, v), "") if v in idx else "",
                     "units": "yes" if v in units.get(pkg, ()) and files else "no",
                     "in_ground_truth": ";".join(sorted(gt.get((lib, v), []))), "status": status,
                     "note": (rec or {}).get("override", {}).get("note") or e.get("note", "")})
                seen.add((pkg, v))
        # selection entries of this run that never reached the index (duplicates, no code, ...)
        for (pkg, v), e in list(plan.items()) + [((d["package"], d["version"]), d) for d in dups]:
            if (pkg, v) in seen and not e.get("duplicate_of"):
                continue
            lib = lib_of.get(pkg, e.get("library_cdnjs", pkg))
            put({"library_cdnjs": lib, "package": pkg, "version": v + ("" if not e.get("duplicate_of") else f" ({e['source_version']})"),
                 "source": source if source != "repair" else "npm", "source_version": e.get("source_version", v),
                 "download_script": dl, "selection": "none", "selection_script": "", "files": "", "pseudo_bundle": "-",
                 "index_script": "", "work_dir": work, "indexed": "no", "fingerprints": "", "units": "no",
                 "in_ground_truth": ";".join(sorted(gt.get((lib, v), []))),
                 "status": e.get("status") or ("duplicate of " + e["duplicate_of"] if e.get("duplicate_of") else "not selected"),
                 "note": e.get("note", "")})

    # versions known (npm / cdnjs / GitHub) but processed nowhere
    have = {(r["library_cdnjs"], r["version"]) for r in rows.values()}
    for r in vs:
        key = (r["library_cdnjs"], r["version"])
        if key in have:
            continue
        why = {"npm": "npm version not downloaded", "cdnjs_only": "cdnjs lists it but it was not downloaded",
               "github_only": "GitHub tag not downloaded"}[r["where"]]
        if r["library_cdnjs"] == "modernizr" and r["where"] == "npm":
            why = "npm 'modernizr' is the build tool, not the library: not used"
        dl_state = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/cdn/state.jsonl"
        rows[key] = {"library_cdnjs": r["library_cdnjs"], "package": r["npm_package"], "version": r["version"],
                     "source": "-", "source_version": r["npm_name"] or r["cdnjs_name"] or r["github_tag"],
                     "download_script": "", "selection": "none", "selection_script": "", "files": "", "pseudo_bundle": "-",
                     "index_script": "", "work_dir": "", "indexed": "no", "fingerprints": "", "units": "no",
                     "in_ground_truth": r["in_ground_truth"], "status": why, "note": ""}
    ZERO = {("vue", "0.0.0"): "npm placeholder: its only file is '// placeholder, sorry'",
            ("hammerjs", "0.6.4"): "ORIGINAL preprocessor limit: the file only declares a global function Hammer(); "
                                   "inside Aletheia's module wrapper it is an unused local and swc minify removes it. "
                                   "Not bridged (would change Aletheia's preprocessing)"}
    for r in rows.values():
        if r["indexed"] == "yes" and r["fingerprints"] == 0:
            why = ZERO.get((r["package"], r["version"].split(" ")[0]), "")
            r["status"] = "; ".join(x for x in (r["status"], "0 fingerprints" + (": " + why if why else "")) if x)
    out = sorted(rows.values(), key=lambda r: (r["library_cdnjs"], [int(x) if x.isdigit() else 0
                                                                    for x in re.split(r"[.\s]", r["version"])[:3]], r["version"]))
    with open(PROJ.parents[1] / "dataset/debun/provenance.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    from collections import Counter
    print(f"{len(out)} rows -> {PROJ / 'provenance.csv'}")
    print("indexed by source/selection:", Counter((r["source"], r["selection"].split(":")[0]) for r in out if r["indexed"] == "yes"))
    print("not indexed:", Counter(r["status"].split(":")[0][:60] for r in out if r["indexed"] != "yes"))


if __name__ == "__main__":
    main()
