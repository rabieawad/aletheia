"""OTHER KINDS (object, array, regex, class) of the same extraction as unify_units.py, into a NEW work dir
work-units-otherkinds/ (work-units/ is not touched). Everything else exactly as unify_units.py:

Function units per package across ALL sources in one extraction run: npm (work/), cdnjs (work-cdn/), GitHub
(work-github/) and repairs (work-repair/). Each package's versions from every source are extracted together, so a
function that occurs in, e.g., an npm version and a GitHub tag of jquery is ONE unit whose `versions` / `where` list
both. The files are exactly the ones each version's pseudo-bundle was made of: the selection records the runs wrote
(<run>/selected-files/<pkg>/<version>.json, sha256-checked by the extractor), not a new selection.

  1. staging   work-units/tmp/staging/<pkg>@<version>/  hard links to the version folder of the run that indexed it
  2. records   work-units/selected-files/<pkg>/<version>.json  copied from that run
  3. extract   the pipeline's unit extraction (units_files preprocessor, unit_kinds of config.yaml = function), plus
               its minified copies -> work-units/dataset/{before,after}-min/packages/<pkg>.units.jsonl
  4. sources   work-units/version-sources.json  {pkg: {version: run}} (a unit's `where` names the version, so every
               occurrence can be traced to its source)
Only versions that are in their run's index and have a non-empty selection are taken. A version present in two runs
would be an error (none is expected: the runs cover disjoint versions).

Usage (repository root): .venv/bin/python dataset-constructor/debun/units-builder/unify_units_otherkinds.py
"""
import dataclasses
import json
import os
import shutil
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
PLANS = Path(__file__).resolve().parents[1] / "dependency-downloader/plans"  # the file selections of the downloads
REPO = PROJ.parents[1]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/run-aletheia"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
os.environ["PATH"] = str(REPO / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")
from aletheia_runner import index as steps  # noqa: E402
from aletheia_runner.config import load_config  # noqa: E402
from units import extract  # noqa: E402
from aletheia_runner.util import clear_dir, fs_name, log, setup_logging  # noqa: E402

RUNS = ["work", "work-cdn", "work-github", "work-repair"]
# where each index run lives now (built by detection-methods/aletheia/run-aletheia/index-builders/)
SOURCES = REPO / "detection-methods/aletheia/indexes/debun/sources"
RUN_DIR = {"work": SOURCES / "npm", "work-cdn": SOURCES / "cdn", "work-github": SOURCES / "github",
           "work-repair": SOURCES / "repair"}
SEL = {"work-cdn": "selection-cdn.json", "work-github": "selection-github.json",
       "work-repair": "selection-repair.json"}


def main():
    cfg = load_config(str(PROJ.parents[1] / "detection-methods/aletheia/configs/debun/aletheia.yaml"))
    cfg = cfg.with_work_dir(str(PROJ / "work-units-otherkinds"), units_overwrite=True,
                              unit_kinds=["object", "array", "regex", "class"])
    cfg.ensure_dirs()
    setup_logging(cfg)
    clear_dir(cfg.staging_dir)
    if cfg.selection_dir.exists():
        shutil.rmtree(cfg.selection_dir)
    owner: dict[tuple[str, str], str] = {}
    versions: dict[str, list[str]] = {}
    for run in RUNS:
        wd = RUN_DIR[run]
        man = json.loads((wd / "index/_manifest.json").read_text())["packages"]
        src_dir = {}
        if run in SEL:
            for e in json.loads((PLANS / SEL[run]).read_text()):
                if e.get("source_dir") and (e.get("files") or e.get("use_file_selector")):
                    src_dir[(e["package"], e["version"])] = Path(e["source_dir"])
        for pkg, ent in man.items():
            for v in ent["versions"]:
                rec = wd / "selected-files" / fs_name(pkg) / f"{v}.json"
                if not rec.exists() or not any(f["exists"] for f in json.loads(rec.read_text())["files"]):
                    continue  # empty pseudo-bundle (no code): nothing to extract
                if (pkg, v) in owner:
                    raise SystemExit(f"{pkg}@{v} is in both {owner[(pkg, v)]} and {run}")
                folder = src_dir.get((pkg, v)) or (cfg.download_root / "mirror" / f"{fs_name(pkg)}@{v}")
                if not folder.is_dir():
                    raise SystemExit(f"{pkg}@{v}: source folder {folder} missing")
                shutil.copytree(folder, cfg.staging_dir / f"{fs_name(pkg)}@{v}", copy_function=steps._link_or_copy)
                dest = cfg.selection_dir / fs_name(pkg) / f"{v}.json"
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(rec, dest)
                owner[(pkg, v)] = run
                versions.setdefault(pkg, []).append(v)
    src = {}
    for (pkg, v), run in sorted(owner.items()):
        src.setdefault(pkg, {})[v] = run
    (cfg.work / "version-sources.json").write_text(json.dumps(src, indent=1))
    log.info("unified units: %d versions of %d packages from %s", len(owner), len(versions), ", ".join(RUNS))
    ok = extract(cfg, cfg.staging_dir, sorted(versions), versions)
    clear_dir(cfg.staging_dir)
    log.info("unified units: extraction %s", "ok" if ok else "FAILED (see logs/pipeline.log)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
