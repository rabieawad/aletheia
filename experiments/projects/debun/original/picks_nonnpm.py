"""Pseudo-bundle selection: npm versions -> Aletheia's ORIGINAL fileSelector() (use_file_selector, no override);
cdnjs + GitHub versions (no package.json, or a repository package.json that is not the package's) -> picked by hand
(Claude, after reviewing every folder) the way fileSelector() would pick if the folder were the package:
the file the package's entry field (unpkg/jsdelivr/browser/main, as the library's npm releases declare it) names,
unminified where present (the .min copy only when the folder has nothing else); a GitHub tag without a build: the
source files the library's build concatenates (fileSelector() follows only require/import, which these do not use).
Each pick is the first existing candidate of its list below. -> original/selection-full.json
Usage: python3 projects/debun/original/picks_nonnpm.py
"""
import json, re
from pathlib import Path
PROJ = Path(__file__).resolve().parents[1]
EXCL = re.compile(r"(^|/)(test|tests|i18n|minified)(/|$)|Test\.js$|\.min\.js$|(^|/)(intro|outro)\.js$")


def mm(v):
    return tuple(int(x) for x in v.split(".")[:2])


def tree(root, pattern):
    """source files of a tag without a build (sorted, no tests / i18n / .min / intro-outro)"""
    return sorted(str(p.relative_to(root)) for p in root.glob(pattern) if p.is_file() and not EXCL.search(str(p.relative_to(root))))


def cands(pkg, v, src):
    m = mm(v)
    if src == "cdnjs":
        return {
            "flexslider": [["jquery.flexslider.js"]],
            "flot": [["jquery.flot.js"], ["jquery.flot.min.js"]],
            "gsap": [["TweenMax.js"], ["TweenMax.min.js"]],
            "hammerjs": [["hammer.js"], ["hammer.min.js"]],
            "handlebars": [["handlebars.js"]],
            "jquery": [["jquery.js"], ["jquery.min.js"]],
            "jquery-ui": [["jquery-ui.js"], ["jquery-ui.min.js"]],
            "knockout": [["knockout-debug.js"]],
            "leaflet": [["leaflet-src.js"], ["leaflet.js"]],
            "modernizr": [["modernizr.js"], ["modernizr.min.js"], ["modernizr-1.7.min.js"]],
            "moment": [["moment.js"]],
            "react": [["react.js"]],
            "requirejs": [["require.js"], ["require.min.js"]],
            "riot": [["riot.js"]],
            "three": [["three.js"], ["Three.js"], ["ROME/Three.js"]],
            "underscore": [["underscore.js"]],
            "vue": [["vue.js"]],
        }[pkg]
    return {
        "backbone": [["backbone.js"]],
        "bootstrap": [["dist/js/bootstrap.js"], ["docs/assets/js/bootstrap.js"], ["TREE:js/bootstrap-*.js"]],
        "d3": [["d3.v2.js"], ["d3.js"]],
        "jquery": [["jquery.js"], ["TREE:src/**/*.js"]],
        "jquery-ui": [["TREE:ui/*.js"]],
        "knockout": [["build/output/knockout-latest.debug.js"], ["build/output/knockout-latest.js"], ["build/output/knockout.js"]],
        "leaflet": [["dist/leaflet-src.js"], ["dist/leaflet.js"]],
        "modernizr": [["modernizr.js"], ["TREE:src/*.js", "TREE:feature-detects/**/*.js"]],
        "moment": [["moment.js"], ["underscore.date.js"], ["lib/underscore.date.js"]],
        "moment-timezone": [["moment-timezone.js"]],
        "riot": [["jquery.riot.js"]],
        "swfobject": [["swfobject/src/swfobject.js"]],
        "three": [["TREE:src/**/*.js"]],
    }[pkg]


def resolve(alt, root):
    out = []
    for t in alt:
        if t.startswith("TREE:"):
            got = tree(root, t[5:])
            if not got:
                return None
            out += got
        elif (root / t).is_file():
            out.append(t)
        else:
            return None
    return out


def main():
    out, fail = [], []
    for e in json.loads((PROJ / "original/selection-original.json").read_text()):
        src = {"npm-repaired": "npm", "cdnjs-repair": "cdnjs"}.get(e["source"], e["source"])
        if src == "npm":
            out.append(e)
            continue
        root = Path(e["source_dir"])
        files = next((r for r in (resolve(a, root) for a in cands(e["package"], e["version"], src)) if r), None)
        if not files:
            fail.append((e["package"], e["version"], src))
            continue
        out.append({k: e[k] for k in ("package", "version", "source", "source_dir")} | {
            "files": files, "method": "hand-as-fileSelector", "by": "Claude (agent), projects/debun/original/picks_nonnpm.py",
            "note": "built file the package's entry field names" if len(files) == 1 else "tag without a build: source files"})
    (PROJ / "original/selection-full.json").write_text(json.dumps(out, indent=1))
    print(len(out), "entries;", sum(1 for e in out if e.get("files")), "picked by hand; no pick:", fail)


if __name__ == "__main__":
    main()
