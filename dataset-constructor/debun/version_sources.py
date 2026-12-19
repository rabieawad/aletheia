"""Where every version of each clean-ground-truth library exists: npm, cdnjs, GitHub tags.

-> ../plans/version-sources.csv, one line per (library, version), all plain versions (^[0-9]+(\\.[0-9]+)*$) found in
any of the three sources:

  library_cdnjs, npm_package, version      version normalised to x.y.z ("1.7" = "1.7.0", three.js "r148"/"148" =
                                           "0.148.0"); the spelling of each source is in npm_name / cdnjs_name / github_tag
  on_npm, on_cdnjs, on_github              yes / no
  where                                    npm | cdnjs_only (not on npm) | github_only (on neither npm nor cdnjs)
  npm_is_library                           no for modernizr (its npm package is the build tool, not the library)
  in_ground_truth                          sites of ground-truth-clean.csv that use this version (";"-separated)
  downloaded                               npm (work/download/mirror) / cdn (cdn-download/files) / no
  indexed                                  yes if the version is in work/index/_manifest.json (fingerprinted)

GitHub tags come from `git ls-remote --tags` (no API, no token) of the library's own repository (REPOS below; the npm
`repository` field, corrected where it points elsewhere). A tag counts as a version after stripping "v"/"V" and the
library's own prefix; only plain versions count.

Usage: python3 version_sources.py
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1] / "results/debun"
PLAIN = re.compile(r"^[0-9]+(\.[0-9]+)*$")

REPOS = {
    "backbone.js": ["jashkenas/backbone"], "bootstrap": ["twbs/bootstrap"], "core-js": ["zloirock/core-js"],
    "d3": ["d3/d3"], "flexslider": ["woocommerce/FlexSlider"], "flot": ["flot/flot"], "gsap": ["greensock/GSAP"],
    "hammer.js": ["hammerjs/hammer.js"], "handlebars.js": ["handlebars-lang/handlebars.js"],
    "jquery": ["jquery/jquery"], "jqueryui": ["jquery/jquery-ui"], "knockout": ["knockout/knockout"],
    "leaflet": ["Leaflet/Leaflet"], "lodash.js": ["lodash/lodash"], "modernizr": ["Modernizr/Modernizr"],
    "moment-timezone": ["moment/moment-timezone"], "moment.js": ["moment/moment"], "preact": ["preactjs/preact"],
    "react": ["facebook/react"],  # npm says react/react
    "require.js": ["requirejs/requirejs"],  # npm says jrburke/r.js, the optimizer
    "riot": ["riot/riot"], "spf": ["youtube/spfjs"],
    "swfobject": ["swfobject/swfobject"],  # npm says unshiftio/swfobject, a wrapper
    "three.js": ["mrdoob/three.js"], "underscore.js": ["jashkenas/underscore"],
    "vue": ["vuejs/vue", "vuejs/core"],  # Vue 2 and Vue 3
}
NOT_THE_LIBRARY_ON_NPM = {"modernizr"}


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.npm.install-v1+json",
                                               "User-Agent": "aletheia-pipeline"})
    with urllib.request.urlopen(req, timeout=120) as fh:
        return json.load(fh)


def norm(lib, v):
    if lib == "three.js" and re.fullmatch(r"\d+", v):
        return f"0.{v}.0"
    p = v.split(".")
    return ".".join(p + ["0"] * (3 - len(p))) if len(p) < 3 else v


def tags(lib):
    out = {}
    for repo in REPOS[lib]:
        r = subprocess.run(["git", "ls-remote", "--tags", f"https://github.com/{repo}.git"], capture_output=True,
                           text=True, timeout=300, env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin"})
        if r.returncode:
            print(f"  {repo}: git ls-remote failed: {r.stderr.strip()[:200]}")
            continue
        for line in r.stdout.splitlines():
            t = line.split("refs/tags/", 1)[-1].removesuffix("^{}")
            v = re.sub(r"^(v|V|release-|" + re.escape(lib.split(".")[0]) + r"[-@]?v?)", "", t)
            if lib == "three.js" and re.fullmatch(r"r\d+", t):
                v = t[1:]
            if PLAIN.match(v):
                out.setdefault(norm(lib, v), t)
    return out


def main():
    mapping = json.loads((PROJ / "npm-mapping.json").read_text())["libraries"]
    gt = {}
    for r in csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth/ground-truth-clean.csv")):
        gt.setdefault((r["library_cdnjs"], norm(r["library_cdnjs"], r["version"])), []).append(r["site"])
    libs = sorted({lib for lib, _ in gt})
    man = json.loads((PROJ / "work/index/_manifest.json").read_text())["packages"] \
        if (PROJ / "work/index/_manifest.json").exists() else {}
    npm_dl = PROJ.parents[1] / "dataset/debun/dependency-downloads/npm/mirror"
    cdn_dl = PROJ.parents[1] / "dataset/debun/dependency-downloads/cdn/files"
    rows = []
    for lib in libs:
        pkg = mapping[lib]["npm"]
        npm = {norm(lib, v): v for v in get("https://registry.npmjs.org/" + pkg)["versions"] if PLAIN.match(v)}
        cdn = {norm(lib, v): v for v in get(f"https://api.cdnjs.com/libraries/{lib}?fields=versions").get("versions", [])
               if PLAIN.match(v)}
        gh = tags(lib)
        indexed = set(man.get(pkg, {}).get("versions", []))
        print(f"{lib}: npm {len(npm)}, cdnjs {len(cdn)}, github {len(gh)}")
        for v in sorted(set(npm) | set(cdn) | set(gh), key=lambda x: [int(p) for p in x.split(".")]):
            on_npm = v in npm and lib not in NOT_THE_LIBRARY_ON_NPM
            where = "npm" if on_npm else ("cdnjs_only" if v in cdn else "github_only")
            dl = "npm" if v in npm and (npm_dl / f"{pkg}@{npm[v]}").is_dir() else \
                 "cdn" if v in cdn and (cdn_dl / f"{lib}@{cdn[v]}").is_dir() else "no"
            rows.append({"library_cdnjs": lib, "npm_package": pkg, "version": v,
                         "on_npm": "yes" if v in npm else "no", "on_cdnjs": "yes" if v in cdn else "no",
                         "on_github": "yes" if v in gh else "no", "where": where,
                         "npm_is_library": "no" if lib in NOT_THE_LIBRARY_ON_NPM else "yes",
                         "npm_name": npm.get(v, ""), "cdnjs_name": cdn.get(v, ""), "github_tag": gh.get(v, ""),
                         "in_ground_truth": ";".join(sorted(gt.get((lib, v), []))),
                         "downloaded": dl, "indexed": "yes" if npm.get(v) in indexed else "no"})
    out = PROJ / "plans/version-sources.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows -> {out}")


if __name__ == "__main__":
    main()
