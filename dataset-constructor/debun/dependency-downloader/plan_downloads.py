"""Plan the debun downloads and write down the expected numbers BEFORE anything is downloaded.

Libraries: those of the clean ground truth (dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv), npm names from ../npm-mapping.json.

npm part (indexed by the pipeline): every library whose npm package IS the library, i.e. all except modernizr (npm
'modernizr' is the build tool, not the prebuilt library). Expected versions = npm versions matching Aletheia's
PLAIN_VERSION_RE ^[0-9]+(\\.[0-9]+)*$ (local_version_fetcher.py), as the pipeline will list them.
-> dataset/debun/bundles/npm-packages.txt (one npm name per line), plans/npm-plan.json

CDN part (downloaded only, NOT fingerprinted for now): cdnjs versions of the same libraries that npm does not have.
cdnjs plain versions only (^[0-9]+(\\.[0-9]+)*$, as DEBUN), compared with npm after normalising: "1.7" = "1.7.0";
three.js "N" (revision rN) = npm "0.N.0". modernizr: all its cdnjs versions (npm has no prebuilt library).
-> plans/cdn-plan.json

Usage: python3 plan_downloads.py
"""
from __future__ import annotations

import csv
import datetime
import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2] / "results/debun"
PLANS = Path(__file__).resolve().parent / "plans"  # the download plans and file selections (this folder)
PLAIN = re.compile(r"^[0-9]+(\.[0-9]+)*$")
NOT_THE_LIBRARY_ON_NPM = {"modernizr"}


def get(url: str):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.npm.install-v1+json",
                                               "User-Agent": "aletheia-pipeline"})
    with urllib.request.urlopen(req, timeout=120) as fh:
        return json.load(fh)


def norm(lib: str, v: str) -> str:
    if lib == "three.js" and re.fullmatch(r"\d+", v):
        return f"0.{v}.0"
    parts = v.split(".")
    return ".".join(parts + ["0"] * (3 - len(parts))) if len(parts) < 3 else v


def main() -> int:
    mapping = json.loads((PROJ / "npm-mapping.json").read_text())["libraries"]
    libs = sorted({r["library_cdnjs"] for r in csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv"))})
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    npm_plan, cdn_plan = {}, {}
    for lib in libs:
        pkg = mapping[lib]["npm"]
        npm_all = set(get("https://registry.npmjs.org/" + pkg.replace("/", "%2F"))["versions"])
        npm_plain = sorted(v for v in npm_all if PLAIN.match(v))
        if lib not in NOT_THE_LIBRARY_ON_NPM:
            npm_plan[pkg] = {"library_cdnjs": lib, "versions": npm_plain}
        cdn = [v for v in get(f"https://api.cdnjs.com/libraries/{lib}?fields=versions").get("versions", [])
               if PLAIN.match(v)]
        npm_norm = {norm(lib, v) for v in npm_all} if lib not in NOT_THE_LIBRARY_ON_NPM else set()
        npm_raw = npm_all if lib not in NOT_THE_LIBRARY_ON_NPM else set()
        only = sorted((v for v in cdn if v not in npm_raw and norm(lib, v) not in npm_norm),
                      key=lambda v: [int(x) for x in v.split(".")])
        cdn_plan[lib] = {"npm_package": pkg, "cdnjs_plain": len(cdn), "versions": only}
    PLANS.mkdir(exist_ok=True)
    (PROJ.parents[1] / "dataset/debun/bundles").mkdir(exist_ok=True)
    (PROJ.parents[1] / "dataset/debun/bundles/npm-packages.txt").write_text("".join(p + "\n" for p in npm_plan))
    (PLANS / "npm-plan.json").write_text(json.dumps(
        {"made_at": now, "rule": "npm versions matching ^[0-9]+(\\.[0-9]+)*$ (local_version_fetcher.py)",
         "excluded": {"modernizr": "npm package is the build tool, not the library"},
         "packages": len(npm_plan), "versions": sum(len(d["versions"]) for d in npm_plan.values()),
         "libraries": npm_plan}, indent=1))
    (PLANS / "cdn-plan.json").write_text(json.dumps(
        {"made_at": now, "rule": "cdnjs plain versions not on npm (1.7 = 1.7.0; three N = 0.N.0); modernizr: all",
         "libraries_with_versions": sum(1 for d in cdn_plan.values() if d["versions"]),
         "versions": sum(len(d["versions"]) for d in cdn_plan.values()), "libraries": cdn_plan}, indent=1))
    print(f"npm: {len(npm_plan)} packages, {sum(len(d['versions']) for d in npm_plan.values())} versions")
    print(f"cdn: {sum(1 for d in cdn_plan.values() if d['versions'])} libraries, "
          f"{sum(len(d['versions']) for d in cdn_plan.values())} versions not on npm")
    for lib, d in cdn_plan.items():
        print(f"  {lib:16s} npm {len(npm_plan.get(d['npm_package'], {}).get('versions', [])):4d}  cdn-only {len(d['versions']):3d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
