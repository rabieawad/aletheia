"""Function units for the hand-picked database (hand/selection-react-dom.json, indexed as work-react-dom/), one
extraction per package over ALL its versions from every source (npm, cdnjs, GitHub, repairs): a function that occurs
in versions from several sources is ONE unit whose `versions` / `where` list all of them (as scripts/unify_units.py
did for the old selection). The files are exactly the hand-picked ones each version's pseudo-bundle was made of: the
selection records work-react-dom wrote (sha256-checked by the extractor). react 15+ includes the react-dom files.

  work-units-hand/tmp/staging/<pkg>@<v>/      hard links to the version's source folder
  work-units-hand/selected-files/<pkg>/<v>.json  copied from work-react-dom
  work-units-hand/dataset/{before,after}-min/packages/<pkg>.units.jsonl   (unit_kinds of config.yaml: function)
  work-units-hand/version-sources.json        {pkg: {version: source}}
Usage (repository root): .venv/bin/python dataset-constructor/debun/agentic-indexing/units_hand.py
"""
import dataclasses, json, os, shutil, sys
from pathlib import Path
PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/run-aletheia"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
os.environ["PATH"] = str(REPO / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")
from aletheia_runner import index as steps  # noqa: E402
from aletheia_runner.config import load_config  # noqa: E402
from units import extract  # noqa: E402
from aletheia_runner.util import clear_dir, fs_name, log, setup_logging  # noqa: E402

SEL = PROJ / "hand/selection-react-dom.json"
RUN = PROJ / "work-react-dom"


def main():
    cfg = load_config(str(PROJ.parents[1] / "detection-methods/aletheia/configs/debun/aletheia.yaml"))
    cfg = cfg.with_work_dir(str(PROJ / "work-units-hand"), units_overwrite=True)
    cfg.ensure_dirs()
    setup_logging(cfg)
    clear_dir(cfg.staging_dir)
    if cfg.selection_dir.exists():
        shutil.rmtree(cfg.selection_dir)
    versions, src, seen = {}, {}, set()
    for e in json.loads(SEL.read_text()):
        pkg, v = e["package"], e["version"]
        if (pkg, v) in seen:
            raise SystemExit(f"{pkg}@{v} twice in the selection")
        seen.add((pkg, v))
        rec = RUN / "selected-files" / fs_name(pkg) / f"{v}.json"
        if not rec.exists():
            raise SystemExit(f"{pkg}@{v}: no selection record in {RUN.name}")
        if not any(f["exists"] for f in json.loads(rec.read_text())["files"]):
            continue
        shutil.copytree(e["source_dir"], cfg.staging_dir / f"{fs_name(pkg)}@{v}", copy_function=steps._link_or_copy)
        dest = cfg.selection_dir / fs_name(pkg) / f"{v}.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(rec, dest)
        versions.setdefault(pkg, []).append(v)
        src.setdefault(pkg, {})[v] = e["source"]
    (cfg.work / "version-sources.json").write_text(json.dumps(src, indent=1))
    log.info("hand units: %d versions of %d packages", sum(map(len, versions.values())), len(versions))
    ok = extract(cfg, cfg.staging_dir, sorted(versions), versions)
    clear_dir(cfg.staging_dir)
    log.info("hand units: extraction %s", "ok" if ok else "FAILED (see logs/pipeline.log)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
