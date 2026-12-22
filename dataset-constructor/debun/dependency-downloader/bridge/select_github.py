"""File selection for the GitHub-only tags (github-download/files/). Decided by the agent (Claude) after a dry run of
the ORIGINAL fileSelector() on every tag (probe_selector.mjs) and a look at what each library's tags contain.
See ../../BRIDGE-REPORT.md.

Per version, the first tier that applies:
  1. fileSelector   the ORIGINAL fileSelector() ran without crash or fallback AND its pick was reviewed by the agent as
                    the library's own code: accepted for backbone.js, d3, moment.js, moment-timezone, and bootstrap when
                    it picks dist/js/bootstrap.js. (Rejected picks: bootstrap docs/build/index.js = a docs build
                    script; modernizr lib/cli.js = the build tool; jqueryui / d3 fallback = demos, tests, .min files.)
                    -> the version is indexed with "use_file_selector": the original selector runs again in the real
                    pipeline (no override).
  2. agent rule github-built-v1    the library's committed build file, first existing of BUILT[lib].
  3. agent rule github-sources-v1  no build committed: the library's source files, SOURCES[lib] (sorted paths). A
                    pseudo-bundle of sources is NOT what a site ships (no build step was run); noted on every such row.
  skip              react 1.2.5 (the tag belongs to React DevTools, merged into facebook/react, not React);
                    bootstrap 1.0.0-1.3.0 (CSS-only releases: no library JavaScript in the tag).

-> plans/selection-github.json
usage: python3 select_github.py <probe.json from probe_selector.mjs>
"""
import json
import os
import re
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[4] / "results/debun")
PLANS = Path(__file__).resolve().parents[1] / "plans"  # dependency-downloader/plans/
FILES = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/github/files"
NPM = {"backbone.js": "backbone", "bootstrap": "bootstrap", "d3": "d3", "jquery": "jquery", "jqueryui": "jquery-ui",
       "knockout": "knockout", "leaflet": "leaflet", "modernizr": "modernizr", "moment-timezone": "moment-timezone",
       "moment.js": "moment", "react": "react", "riot": "riot", "swfobject": "swfobject", "three.js": "three"}
ACCEPT_FILESELECTOR = {"backbone.js", "d3", "moment.js", "moment-timezone", "bootstrap"}
BUILT = {
    "backbone.js": ["backbone.js"],
    "bootstrap": ["dist/js/bootstrap.js", "docs/assets/js/bootstrap.js"],
    "d3": ["d3.js", "d3.v2.js", "d3.v3.js"],
    "jquery": ["jquery.js", "dist/jquery.js"],
    "knockout": ["build/output/knockout-latest.debug.js", "build/knockout-debug.js", "build/output/knockout.js"],
    "leaflet": ["dist/leaflet-src.js", "dist/leaflet.js"],
    "modernizr": ["modernizr.js"],
    "moment.js": ["moment.js", "lib/underscore.date.js", "underscore.date.js"],
    "moment-timezone": ["moment-timezone.js"],
    "riot": ["jquery.riot.js", "riot.js"],
    "swfobject": ["swfobject/src/swfobject.js", "swfobject/swfobject.js"],
    "three.js": ["build/three.js", "build/Three.js"],
}
SOURCES = {  # (regex on the path relative to the version folder, excluded regex)
    "bootstrap": (r"^js/bootstrap-[^/]+\.js$", r"\.min\.js$"),
    "jquery": (r"^src/.+\.js$", r"(^|/)(intro|outro)\.js$|Test\.js$|/test/"),
    "jqueryui": (r"^ui/[^/]+\.js$", r"\.min\.js$"),
    "modernizr": (r"^(src/[^/]+|feature-detects/.+)\.js$", r"\.min\.js$"),
    "three.js": (r"^src/.+\.js$", r"\.min\.js$"),
}
SKIP = {("react", "1.2.5"): "the tag v1.2.5 of facebook/react belongs to React DevTools (merged into the repository), "
                            "not React; React never had a 1.x"}
SKIP.update({("bootstrap", v): "CSS-only release: no library JavaScript in the tag" for v in ("1.0.0", "1.1.0", "1.1.1",
                                                                                            "1.2.0", "1.3.0")})


def files_of(folder):
    return sorted(os.path.relpath(os.path.join(a, f), folder) for a, _, fs in os.walk(folder) for f in fs)


def main(probe_file):
    probe = json.loads(Path(probe_file).read_text())
    out = []
    for d in sorted(os.listdir(FILES)):
        lib, v = d.rsplit("@", 1)
        folder = FILES / d
        man = json.loads((PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/github/manifest" / f"{d}.json").read_text())
        e = {"package": NPM[lib], "version": v, "source": "github", "library_cdnjs": lib, "source_dir": str(folder),
             "source_version": v, "tag": man["tag"], "repo": man["repo"], "commit": man["commit"], "files": [],
             "method": None, "by": None, "rule": None, "note": ""}
        p = probe.get(d, {})
        if (lib, v) in SKIP:
            e.update(method="none", status="skipped", note=SKIP[(lib, v)])
        elif lib in ACCEPT_FILESELECTOR and p.get("files") and not p.get("fallback") and not p.get("error") and \
                (lib != "bootstrap" or p["files"] == ["dist/js/bootstrap.js"]):
            e.update(use_file_selector=True, files=None, method="fileSelector",
                     by="original fileSelector(); pick reviewed by the agent", note="probe pick: " + ", ".join(p["files"]))
        else:
            why = ("fileSelector crashed: " + p["error"][:80]) if p.get("error") else \
                ("fileSelector fell back" if p.get("fallback") else
                 ("fileSelector picked " + ", ".join(p.get("files", [])[:3]) + " (not the library's code)") if p.get("files")
                 else "fileSelector selected nothing")
            built = next((f for f in BUILT.get(lib, []) if (folder / f).is_file()), None)
            if built:
                e.update(files=[built], method="agent-rule", rule="github-built-v1",
                         by="Claude (agent), applied by scripts/bridge/select_github.py", note=why)
            elif lib in SOURCES:
                inc, exc = SOURCES[lib]
                fs = [f for f in files_of(folder) if re.search(inc, f) and not re.search(exc, f)]
                e.update(files=fs, method="agent-rule", rule="github-sources-v1",
                         by="Claude (agent), applied by scripts/bridge/select_github.py",
                         note=why + f"; no build committed: {len(fs)} source files (not a shipped build)")
            else:
                e.update(method="none", status="no_rule", note=why + "; no build file and no source rule")
        out.append(e)
    (PLANS / "selection-github.json").write_text(json.dumps(out, indent=1))
    from collections import Counter
    print(len(out), "github versions:", Counter((e["method"], e["rule"]) for e in out))
    for e in out:
        if e["method"] == "none" or (e["files"] == [] and not e.get("use_file_selector")):
            print("  not indexed:", e["library_cdnjs"], e["version"], "-", e["note"][:110])


if __name__ == "__main__":
    main(sys.argv[1])
