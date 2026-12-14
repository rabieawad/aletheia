"""Review of Aletheia's ORIGINAL fileSelector() pick for every npm version (by Claude, version by version, from
original/npm-compare.txt). Principle: keep the original pick; remove only files that are not the library's code
(tests, vendored tools, nested copies of older releases, build tools, server-only / compiler / dev-tool entry points,
package.json, duplicate variants of the same build), and add only what the selector missed (it stopped at a stub or
loader, or did not follow the entry's imports). Minified vs unminified is NOT changed: a .min file the selector chose
is the library's code.
-> original/npm-review.tsv  (package, version, verdict ok|removed|added|replaced, original files, corrected files, reason)
Usage: python3 projects/debun/original/npm_review.py
"""
import json, re
from pathlib import Path
P = Path(__file__).resolve().parents[1]
key = lambda v: tuple(int(x) for x in re.findall(r"\d+", v)[:3])
REQ = re.compile(r"""(?:require\(\s*|import\s*(?:[\w*{}\s,$]+from\s*)?|export\s*[*{][^;]*?from\s*)["'](\.[^"']+)["']""")


def closure(root, entries):
    """relative require()/import closure from the entries, as fileSelector() follows it"""
    seen, stack = [], list(entries)
    while stack:
        f = stack.pop(0)
        if f in seen or not (root / f).is_file():
            continue
        seen.append(f)
        for m in REQ.findall((root / f).read_text(errors="ignore")):
            base = (Path(f).parent / m)
            for c in (str(base), f"{base}.js", f"{base}/index.js"):
                c = str(Path(c)).replace("\\", "/")
                c = re.sub(r"(^|/)\./", r"\1", c)
                import os
                c = os.path.normpath(c)
                if (root / c).is_file():
                    stack.append(c)
                    break
    return seen


def review(pkg, v, o, root):
    k = key(v)
    def drop(pred, why):
        n = [f for f in o if not pred(f)]
        return (n, "removed", why) if n != o else (o, "ok", "")
    if pkg == "bootstrap" and (3, 1) <= k[:2] <= (3, 2):
        return drop(lambda f: f.startswith("docs/"), "docs/ copy of the same build")
    if pkg == "d3":
        if v == "2.1.3":
            return ["d3.js"], "replaced", "selector took _site/lib/uglifyjs (the docs site's minifier), not d3"
        if (2, 8) <= k[:2] <= (3, 5) and v not in ("3.5.7",) and k < (3, 5, 7):
            build = "d3.v2.js" if k[:2] <= (2, 10) else "d3.js"
            n = [build]
            return n, ("added" if build not in o else "removed"), \
                "index.js/globals.js are the Node loader (jsdom globals); " + ("the build it loads was missed" if build not in o else "the build is kept")
    if pkg == "flexslider":
        return drop(lambda f: re.match(r"\d+\.\d+\.\d+/", f), "nested copies of older releases (2.6.1/, 2.6.2/)")
    if pkg == "flot":
        return drop(lambda f: f in ("source/jquery.js",) or f.startswith("lib/"),
                    "vendored jQuery and lib/ third-party plugins (globalize, jquery.event.drag, jquery.mousewheel)")
    if pkg == "gsap" and o == ["index.js", "package.json"]:
        return closure(root, ["index.js"]), "added", "index.js imports gsap-core.js and CSSPlugin.js: the selector did not follow them; package.json removed"
    if pkg == "hammerjs":
        return drop(lambda f: f.startswith("plugins/"), "the separate jQuery plugin")
    if pkg == "handlebars" and o == ["dist/cjs/handlebars.js"]:
        return closure(root, ["dist/cjs/handlebars.js"]), "added", "browser field returned without its requires: the cjs modules it loads (as in 4.7.7)"
    if pkg == "jquery":
        if v == "1.9.1":
            return drop(lambda f: "migrate" in f, "jquery-migrate is a separate plugin")
        if k[0] >= 4:
            return drop(lambda f: ".slim." in f or ".factory." in f, "slim and factory variants of the same build")
    if pkg == "jquery-ui" and o == ["ui/widget.js"]:
        n = sorted(str(p.relative_to(root)) for p in (root / "ui").rglob("*.js") if "/i18n/" not in str(p) and not p.name.endswith(".min.js"))
        return n, "added", "main is ui/widget.js alone; no build ships since 1.12: the rest of ui/ (core, widgets, effects)"
    if pkg == "leaflet" and v == "0.5.1":
        return drop(lambda f: not f.startswith("src/"), "Jakefile, build/ and spec/ (tests)")
    if pkg == "lodash":
        return drop(lambda f: f.startswith(("vendor/", "package/")), "vendored qunit/benchmark/uglify, nested package/ copy")
    if pkg == "preact":
        n, verdict, why = drop(lambda f: f.startswith(("test-utils/", "debug/", "devtools/")) or f.endswith(".json") or "/server" in f,
                    "test-utils, debug, devtools (development tools), compat/server* (server only) and package.json files; core, compat, hooks and jsx-runtime are kept")
        if k[0] >= 10 and not any(f.startswith("dist/") for f in n):
            core = next(f for f in ("dist/preact.js", "dist/preact.mjs", "dist/preact.module.js") if (root / f).is_file())
            return [core] + n, ("added" if n else "replaced"), "the core was missed (only sub-entry points picked): " + core + " added"
        return n, verdict, why
    if pkg == "react":
        if (0, 6) <= k[:2] <= (0, 7):
            return ["dist/react.js"], "replaced", "lib/react.js is a 1-line stub of this (non-Facebook) package: its build"
        if (16, 14) <= k[:2] <= (17, 0):
            n = o + [f for f in ["jsx-runtime.js", "jsx-dev-runtime.js", "cjs/react-jsx-runtime.production.min.js", "cjs/react-jsx-runtime.development.js",
                                 "cjs/react-jsx-dev-runtime.production.min.js", "cjs/react-jsx-dev-runtime.development.js"] if (root / f).is_file() and f not in o]
            return n, "added", "the JSX runtime (exists from 16.14; the selector takes it from 18 via exports)"
        return drop(lambda f: f == "package.json", "package.json")
    if pkg == "requirejs":
        return ["require.js"], "replaced", "main is bin/r.js, the Node optimizer: the library is require.js"
    if pkg == "riot":
        if v == "2.0.0":
            return ["dist/riot.js"], "replaced", "main is compiler/make.js (the compiler): the runtime build"
        if v == "2.0.1":
            return ["lib/observable.js", "lib/router.js", "lib/tmpl.js", "lib/view.js"], "replaced", "main is the compiler; no built riot.js: the four lib/ sources"
        return drop(lambda f: "compiler" in f, "the compiler (riot+compiler.js, esm compiler modules)")
    if pkg == "spf":
        return drop(lambda f: f != "dist/spf.js", "boot / debug / trace variants of the same build")
    if pkg == "three":
        return drop(lambda f: f.startswith("examples/") or f in ("build/three.webgpu.js", "build/three.tsl.js"),
                    "examples/jsm Addons and Nodes, and the separate webgpu / tsl builds")
    if pkg == "underscore" and k[:2] == (1, 13):
        return ["underscore-umd.js"], "removed", "modules/ is the same code as underscore-umd.js (duplicate), package.json"
    if pkg == "vue":
        n, verdict, why = drop(lambda f: f.startswith(("compiler-sfc/", "packages/", "server-renderer/", "jsx-runtime/")) or f == "package.json",
                    "compiler-sfc (build tool), server-renderer, jsx-runtime and package.json")
        if k[0] >= 3 and n and all(f.endswith("esm-bundler.js") for f in n) and (root / "dist/vue.global.js").is_file():
            return ["dist/vue.global.js"], "replaced", ("the selector's pick is compiler-sfc / server-renderer plus dist/vue.runtime.esm-bundler.js, "
                    "a 580-byte re-export stub: the full build dist/vue.global.js (the unpkg file of the other vue 3 versions)")
        return n, verdict, why
    return o, "ok", ""


def main():
    rows = []
    for e in json.load(open(P / "original/selection-original.json")):
        if not e["source"].startswith("npm"):
            continue
        rec = json.loads((P / "work-original/selected-files" / e["package"] / f"{e['version']}.json").read_text())
        o = [f["path"] for f in rec["files"]]
        root = Path(e["source_dir"])
        n, verdict, why = review(e["package"], e["version"], o, root)
        if verdict == "ok" and n != o:
            verdict = "changed"
        if n != o:
            missing = [f for f in n if not (root / f).is_file()]
            assert not missing and n, (e["package"], e["version"], missing)
        rows.append((e["package"], e["version"], verdict if n != o else "ok", ";".join(o), ";".join(n), why if n != o else ""))
    with open(P / "original/npm-review.tsv", "w") as fh:
        fh.write("package\tversion\tverdict\toriginal\tcorrected\treason\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")
    from collections import Counter
    print(Counter(r[2] for r in rows))
    print(Counter(r[0] for r in rows if r[2] != "ok"))


if __name__ == "__main__":
    main()
