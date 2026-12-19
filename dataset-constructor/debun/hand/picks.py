"""Hand file selection (decided by the agent, Claude, after reviewing hand/overview/<pkg>.txt group by group).

A rule applies to the versions of one package whose major.minor is in `groups` and whose source is in `sources`
(npm | cdnjs | github; repaired versions count as their source). `alts` is an ordered list of alternatives; the FIRST
alternative whose files all exist in the version folder is taken. Every version of a group + source therefore gets
the same files wherever its layout allows; apply.py reports every group where versions ended up differently.
Tokens inside an alternative:
  KEEP            the files the existing selection took (original fileSelector for npm, cdn-main-v1 / github-* rules)
  TREE:<dir>      every .js under <dir>, sorted, without i18n/ locale/ test folders
  GLOB:<pattern>  files matching the pattern in the version folder (not *.min.js), sorted
  REFS:<file>     the files listed (quoted 'src/...js' paths) in <file>, in that order
The first matching rule of a package wins; a version that no rule matches keeps its existing selection.
VERSION_PICKS overrides single versions after the per-version review (hand/versions.txt).
"""

ALL = "*"


def R(groups, alts, why, sources=ALL):
    return {"groups": groups, "alts": alts, "why": why, "sources": sources}


PICKS = {
    "backbone": [R(ALL, [["KEEP"]], "single backbone.js in every version and source")],
    "bootstrap": [
        R(["1.4"], [["KEEP"]], "only the js/bootstrap-*.js sources exist in the tag"),
        R(["2.0"], [["docs/assets/js/bootstrap.js"], ["KEEP"]],
          "the built file where the tag has it, else the plugin sources (2.0.0-2.0.2 have no build)"),
        R(ALL, [["dist/js/bootstrap.js"], ["docs/assets/js/bootstrap.js"]],
          "the shipped build; replaces dist .min duplicates (3.1, 3.2) and the js/*.js sources + npm.js (3.3, 3.4)"),
    ],
    "core-js": [R(ALL, [["KEEP"]], "the index.js closure is the whole library; files grow with real new modules")],
    "d3": [
        R(("2.8", "2.10"), [["d3.v2.js"], ["KEEP"]], "the full d3.v2.js build (index.js is a 1-line loader)"),
        R(("1.0", "3.5"), [["d3.js"], ["d3.min.js"], ["KEEP"]],
          "the core build d3.js; replaces npm's sets of d3.*.min.js modules (1.29, 2.2-2.4) and the index.js stub (3.2, 3.3)"),
        R(("4.0", "4.13"), [["build/d3.js"], ["build/d3.min.js"]], "the UMD bundle, unminified where present"),
        R(ALL, [["dist/d3.js"], ["dist/d3.min.js"]], "the UMD bundle, unminified where present (selector took the .min)"),
    ],
    "flexslider": [R(ALL, [["jquery.flexslider.js"]], "the plugin; drops npm 2.6.x's nested copies of older versions")],
    "flot": [
        R(("0.1", "0.8"), [["jquery.flot.js"], ["jquery.flot.min.js"]], "the core plugin build"),
        R(ALL, [["TREE:source"], ["GLOB:jquery.*.js"]],
          "core + all plugins as untranspiled source files: npm source/ (every 2.x-4.x version has it; dist/es5 is a "
          "babel-transpiled bundle that only 2.1.6+ ship), cdnjs the same files at its root"),
    ],
    "gsap": [
        R(("1.8", "2.1"), [["src/uncompressed/TweenMax.js"], ["TweenMax.js"], ["umd/TweenMax.js"], ["TweenMax.min.js"]],
          "TweenMax, the full classic build, unminified where present"),
        R(ALL, [["dist/gsap.js"]], "the UMD build; replaces the 2-file index.js stub of 3.14/3.15"),
    ],
    "hammerjs": [
        R(["0.6"], [["KEEP"]], "only hammer.js"),
        R(ALL, [["hammer.js"], ["dist/hammer.js"], ["hammer.min.js"]], "the library build; drops the jquery plugin"),
    ],
    "handlebars": [R(ALL, [["dist/handlebars.js"], ["handlebars.js"], ["KEEP"]],
                     "the browser build (compiler + runtime); replaces the 4.9 KB stub of 4.7.8+ and the cjs closure")],
    "jquery-ui": [
        R(("1.12", "1.14"), [["TREE:ui"]], "npm ships no build since 1.12: all of ui/ (core, widgets, effects)"),
        R(ALL, [["KEEP"]], "cdnjs build / GitHub ui sources, as selected"),
    ],
    "jquery": [
        R(("1.0", "1.4"), [["KEEP"]], "GitHub src/ files or the cdnjs build"),
        R(("1.5", "1.8"), [["jquery.js"], ["dist/jquery.js"], ["KEEP"]],
          "jquery.js where the folder has it; npm 1.5-1.8 is node-jquery (the same code in a jsdom wrapper)"),
        R(ALL, [["dist/jquery.js"], ["jquery.js"], ["jquery.min.js"]],
          "the full build; drops jquery-migrate (1.9.1) and the slim/factory duplicates (4.x)"),
    ],
    "knockout": [
        R(["1.0"], [["REFS:build/source-references.js"]],
          "build/knockout-debug.js is a 1 KB loader: the sources it loads, in its order"),
        R(ALL, [["build/output/knockout-latest.debug.js"], ["knockout-debug.js"], ["build/output/knockout-latest.js"],
                ["KEEP"]], "the debug (unminified) build; replaces lib/knockout.js (2.1)"),
    ],
    "leaflet": [R(ALL, [["dist/leaflet-src.js"], ["leaflet-src.js"], ["dist/leaflet.js"], ["leaflet.js"], ["TREE:src"]],
                  "the unminified build; replaces the 106 source files + Jakefile of npm 0.5")],
    "lodash": [
        R(("0.1", "0.10"), [["lodash.js"]], "lodash.js; drops vendor/ qunit, benchmark, uglify (0.1-0.3)"),
        R(("1.0", "2.4"), [["dist/lodash.js"]], "the build"),
        R(("3.0", "3.10"), [["index.js"]], "index.js is the full build in 3.x"),
        R(ALL, [["lodash.js"]], "the full build; drops index.js, package/ copies and the 621 module files (4.17.x)"),
    ],
    "modernizr": [R(ALL, [["KEEP"]], "cdnjs build / GitHub sources, as selected")],
    "moment-timezone": [R(ALL, [["moment-timezone.js"]],
                          "the library code; zone data (JSON) left out in every version")],
    "moment": [R(ALL, [["KEEP"]], "one moment.js (underscore.date.js before 1.0) in every version")],
    "preact": [
        R(("10.0", "11.9"), [["dist/preact.js"], ["dist/preact.mjs"]],
          "core build only; replaces the race picks with test-utils/debug/devtools/compat/hooks and the .min/.umd mix"),
        R(ALL, [["dist/preact.js"], ["preact.js"], ["dist/preact.min.js"]], "core build"),
    ],
    "react": [
        R(["0.0", "0.1", "0.2", "0.3", "0.4", "0.5"], [["KEEP"]],
          "npm react 0.0-0.7 is a different library (a flow-control package); cdnjs 0.3/0.4 is Facebook React: as selected"),
        R(["0.6", "0.7"], [["dist/react.js"]], "that library's build; lib/react.js is a 1-line stub"),
        R(("0.8", "15.7"), [["KEEP"]], "the react.js closure over lib/ (React's CommonJS modules)"),
        R(("16.0", "16.13"), [["index.js", "cjs/react.production.min.js", "cjs/react.development.js"]],
          "the cjs builds (production + development) behind index.js"),
        R(("16.14", "18.3"), [["index.js", "jsx-runtime.js", "jsx-dev-runtime.js", "cjs/react.production.min.js",
                               "cjs/react.development.js", "cjs/react-jsx-runtime.production.min.js",
                               "cjs/react-jsx-runtime.development.js", "cjs/react-jsx-dev-runtime.production.min.js",
                               "cjs/react-jsx-dev-runtime.development.js"]],
          "cjs builds incl. the JSX runtime (exists from 16.14), the same set in 16.14, 17 and 18"),
        R(ALL, [["index.js", "jsx-runtime.js", "jsx-dev-runtime.js", "cjs/react.production.js", "cjs/react.development.js",
                 "cjs/react-jsx-runtime.production.js", "cjs/react-jsx-runtime.development.js",
                 "cjs/react-jsx-dev-runtime.production.js", "cjs/react-jsx-dev-runtime.development.js"]],
          "the same set as 16.14-18 (19 renamed .production.min.js to .production.js); compiler-runtime left out"),
    ],
    "requirejs": [R(ALL, [["require.js"], ["require.min.js"]],
                    "the loader; replaces bin/r.js (the Node optimizer, npm 0.26+)")],
    "riot": [
        R(["0.9"], [["KEEP"]], "jquery.riot.js (GitHub) / riot.js (cdnjs)"),
        R(ALL, [["riot.js"], ["dist/riot.js"]], "the runtime (dist/riot.js in 2.0.0/2.0.1); drops compiler/ (2.0.x) and riot+compiler.js / esm/ tree (9.x, 10.x)"),
    ],
    "spf": [R(ALL, [["dist/spf.js"]], "the shipped (compiled) build; drops boot/trace/debug variants")],
    "swfobject": [R(ALL, [["KEEP"]], "swfobject.js")],
    "three": [R(ALL, [["build/three.js"], ["build/three.cjs"], ["build/three.module.js"], ["KEEP"]],
                "the core build (UMD, CJS from r160); drops examples/jsm Addons, Nodes, webgpu, tsl")],
    "underscore": [R(ALL, [["underscore-umd.js"], ["underscore.js"], ["KEEP"]],
                     "the UMD build; drops package.json and the 157 modules/ files (1.13)")],
    "vue": [
        R(["0.0"], [["KEEP"]], "placeholder release"),
        R(("3.0", "3.9"), [["dist/vue.global.js"]], "the full browser build; replaces the 29-59 fp stubs (race)"),
        R(ALL, [["dist/vue.js"], ["vue.js"], ["KEEP"]],
          "the full build; replaces vue.common / runtime.common (1.0-2.1), compiler-sfc picks (2.7) and src/ closures"),
    ],
}


# Per-version decisions from the review of every version (hand/versions.txt): (package, version) -> (files, why)
VERSION_PICKS = {
    ("riot", "2.0.1"): (["lib/observable.js", "lib/router.js", "lib/tmpl.js", "lib/view.js"],
                        "no built riot.js in this release: the four lib/ sources the build concatenates"),
    ("three", "0.186.0"): (["build/three.core.js", "build/three.module.js"],
                           "three.cjs is a 631-byte re-export stub from r186: core + module (ESM only from here)"),
    ("three", "0.186.1"): (["build/three.core.js", "build/three.module.js"],
                           "three.cjs is a 631-byte re-export stub from r186: core + module (ESM only from here)"),
    ("three", "0.187.0"): (["build/three.core.js", "build/three.module.js"],
                           "three.cjs is a 631-byte re-export stub from r186: core + module (ESM only from here)"),
}

# lodash 4.17.16 was published as the modular build only (lodash.js is a 20 KB module that requires the others):
# its existing selection (lodash.js + every module it reaches, 625 files) is the same code as the full lodash.js
def _lodash_41716():
    import csv
    from pathlib import Path
    for r in csv.DictReader(open((Path(__file__).resolve().parents[3] / "results/debun").parents[1] / "dataset/debun/provenance.csv")):
        if r["package"] == "lodash" and r["version"] == "4.17.16":
            return r["files"].split(";")


VERSION_PICKS[("lodash", "4.17.16")] = (_lodash_41716(), "modular-only release: lodash.js and the modules it requires "
                                        "(the existing selection), the same code as the full build")
