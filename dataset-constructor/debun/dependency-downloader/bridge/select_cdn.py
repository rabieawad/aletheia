"""File selection for the cdnjs versions (cdn-download/files/), where Aletheia's fileSelector() cannot run (no
package.json). Rule decided by the agent (Claude) after comparing each library's CDN folders with what the original
fileSelector() chose for the same library's npm versions (work/selected-files/), see docs in ../../BRIDGE-REPORT.md:

  rule "cdn-main-v1": take the FIRST file of the library's priority list that exists in the version folder.
  The list is the library's main browser build, unminified first (Aletheia's fallback, too, uses .min files only when
  nothing else exists), then its minified form when the CDN serves only that. One file per version (cdnjs builds are
  self-contained UMD files; Aletheia would follow relative imports, and these files have none to follow).

Version labels: cdnjs name normalised to x.y.z ("1.7" -> "1.7.0"; three.js revision "N" -> "0.N.0", as npm names it).
Two cdnjs versions with the same label (flot 0.7 / 0.7.0, 0.8 / 0.8.0): the x.y.z one is used; the other is recorded
as a duplicate (with whether its selected file is byte-identical).

-> plans/selection-cdn.json  [{package, version, source, source_dir, source_version, files, method, by, rule, note}]
"""
import hashlib
import json
import os
import re
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[4] / "results/debun")
PLANS = Path(__file__).resolve().parents[1] / "plans"  # dependency-downloader/plans/
FILES = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/cdn/files"
RULE = "cdn-main-v1"
PRIORITY = {
    "flexslider": ["jquery.flexslider.js", "jquery.flexslider-min.js", "jquery.flexslider.min.js"],
    "flot": ["jquery.flot.js", "jquery.flot.min.js"],
    "gsap": ["gsap.js", "TweenMax.js", "gsap.min.js", "TweenMax.min.js"],
    "hammer.js": ["hammer.js", "hammer.min.js"],
    "handlebars.js": ["handlebars.js", "handlebars.min.js"],
    "jquery": ["jquery.js", "jquery.min.js"],
    "jqueryui": ["jquery-ui.js", "jquery-ui.min.js"],
    "knockout": ["knockout-debug.js", "knockout.debug.js", "knockout.js", "knockout-min.js", "knockout.min.js"],
    "leaflet": ["leaflet-src.js", "leaflet.js", "leaflet.min.js"],
    "modernizr": ["modernizr.js", "modernizr.min.js"],
    "moment.js": ["moment.js", "moment.min.js"],
    "react": ["react.js", "react.min.js"],
    "require.js": ["require.js", "require.min.js"],
    "riot": ["riot.js", "riot.min.js"],
    "three.js": ["three.js", "Three.js", "three.min.js", "Three.min.js"],  # r16-r49 call it Three.js
    "underscore.js": ["underscore.js", "underscore-min.js", "underscore.min.js"],
    "vue": ["vue.js", "vue.min.js"],
}

# Per-version choices made by hand by the agent, where the rule's list does not fit the folder (method "agent-hand")
HAND = {
    ("three.js", "41"): (["ROME/Three.js"], "r41 on cdnjs has its build only under ROME/ (Three.js and Three.min.js)"),
    ("modernizr", "1.7"): (["modernizr-1.7.min.js"], "the only file of this version; minified"),
}


def norm(lib, v):
    if lib == "three.js" and re.fullmatch(r"\d+", v):
        return f"0.{v}.0"
    p = v.split(".")
    return ".".join(p + ["0"] * (3 - len(p))) if len(p) < 3 else v


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    npm_name = {lib: d["npm_package"] for lib, d in json.loads((PLANS / "cdn-plan.json").read_text())["libraries"].items()}
    out, by_label = [], {}
    for d in sorted(os.listdir(FILES)):
        lib, v = d.rsplit("@", 1)
        folder = FILES / d
        pick = next((f for f in PRIORITY[lib] if (folder / f).is_file()), None)
        hand = HAND.get((lib, v))
        if hand:
            pick = hand[0][0]
        e = {"package": npm_name[lib], "version": norm(lib, v), "source": "cdnjs", "library_cdnjs": lib,
             "source_dir": str(folder), "source_version": v, "files": [pick] if pick else [],
             "method": "agent-rule", "by": "Claude (agent), applied by scripts/bridge/select_cdn.py", "rule": RULE,
             "note": ("" if not pick else "only a minified build on cdnjs" if ".min" in pick or "-min" in pick else "")}
        if hand:
            e.update(method="agent-hand", rule=None, note=hand[1])
        if not pick:
            e["note"] = "no file of the rule's list in this folder: " + ", ".join(sorted(os.listdir(folder))[:10])
        key = (e["package"], e["version"])
        if key in by_label:  # e.g. flot 0.7 and 0.7.0
            a, b = by_label[key], e
            keep, drop = (a, b) if a["source_version"] == a["version"] else (b, a)
            same = bool(keep["files"] and drop["files"]) and sha(Path(keep["source_dir"]) / keep["files"][0]) == \
                sha(Path(drop["source_dir"]) / drop["files"][0])
            drop["duplicate_of"] = f"{keep['library_cdnjs']}@{keep['source_version']}"
            mins = all(".min." in f or "-min." in f for f in os.listdir(drop["source_dir"]) if f.endswith("js"))
            drop["note"] = (f"same release as cdnjs {keep['source_version']}" +
                            (" (this folder holds only its minified files)" if mins else "") +
                            f"; selected file byte-identical: {same}; not indexed")
            drop["files_selected_but_not_indexed"], drop["files"] = drop["files"], []
            by_label[key] = keep
            out.append(drop) if drop is b else out[out.index(a)].update(drop)
            if drop is a:
                out.append(keep)
            continue
        by_label[key] = e
        out.append(e)
    (PLANS / "selection-cdn.json").write_text(json.dumps(out, indent=1))
    ok = [e for e in out if e["files"]]
    print(f"{len(out)} cdn versions: {len(ok)} selected ({sum('minified' in e['note'] for e in ok)} only minified), "
          f"{sum(1 for e in out if 'duplicate_of' in e)} duplicates, "
          f"{sum(1 for e in out if not e['files'] and 'duplicate_of' not in e)} without a selectable file")
    for e in out:
        if not e["files"]:
            print(" ", e["library_cdnjs"], e["source_version"], "->", e["note"][:150])


if __name__ == "__main__":
    main()
