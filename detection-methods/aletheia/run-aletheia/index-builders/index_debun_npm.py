"""Build the npm part of the DEBUN index: pseudo-bundles and fingerprints of every downloaded version of the npm
packages in dataset/debun/bundles/npm-packages.txt, one package at a time (a failure stops only that package).

Index only. Before: download the versions with dataset-constructor/debun/dependency-downloader/download_npm.py (into the mirror below).
After: the units come from the recorded file selection (dataset-constructor/debun/units-builder/unify_units.py).

Per package: Aletheia's index tool (aletheia_runner.index.ensure_index), ORIGINAL preprocessor and dolospy, reading
the downloaded mirror dataset/debun/dependencies-of-bundles-downloads/npm/mirror/
  -> indexes/debun/sources/npm/index/ (+ selected-files/, pseudobundles/, logs/, index_npm.json).
A package already in its index/_manifest.json is skipped, so the script can be rerun after an interruption.
The merged DEBUN index (indexes/debun/fingerprints/index/) is never written.

Usage (repository root):  .venv/bin/python detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py
"""
import datetime
import json
import os
import sys
import time
import traceback
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]          # run-aletheia/
REPO = RUN.parents[2]
WORK = RUN.parent / "indexes/debun/sources/npm"
sys.path.insert(0, str(RUN))
# the preprocessor runs node: use the repository's own copy
os.environ["PATH"] = str(REPO / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")
from aletheia_runner import index as steps  # noqa: E402
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.util import log, setup_logging  # noqa: E402


def main():
    cfg = load_config(str(RUN.parent / "configs/debun/aletheia.yaml"))
    mirror = cfg.download_root / "mirror"                # filled by dataset-constructor/debun/dependency-downloader/download_npm.py
    cfg = cfg.with_work_dir(str(WORK), mirror_dir=str(mirror))
    cfg.ensure_dirs()
    setup_logging(cfg)
    if not mirror.exists():
        sys.exit(f"no downloaded versions in {mirror}: run dataset-constructor/debun/dependency-downloader/download_npm.py first")
    pkgs = [l.strip() for l in cfg.input.read_text().splitlines() if l.strip()]
    status_file = cfg.work / "index_npm.json"
    status = json.loads(status_file.read_text()) if status_file.exists() else {}
    pre = steps.Preprocessor(cfg)
    try:
        for i, pkg in enumerate(pkgs, 1):
            if pkg in steps.load_manifest(cfg)["packages"]:
                log.info("[%d/%d] %s: already indexed, skipped", i, len(pkgs), pkg)
                continue
            t0 = time.time()
            log.info("[%d/%d] %s: start", i, len(pkgs), pkg)
            try:
                steps.ensure_index(cfg, {pkg: set()}, pre)
                e = steps.load_manifest(cfg)["packages"].get(pkg, {})
                status[pkg] = {"state": "ok", "indexed_versions": len(e.get("versions", [])),
                               "seconds": round(time.time() - t0)}
            except Exception as ex:  # noqa: BLE001
                status[pkg] = {"state": "failed", "error": str(ex), "trace": traceback.format_exc()[-2000:]}
                log.error("%s failed: %s", pkg, ex)
            status[pkg]["at"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
            status_file.write_text(json.dumps(status, indent=1))
            log.info("[%d/%d] %s: %s", i, len(pkgs), pkg, status[pkg])
    finally:
        pre.stop()


if __name__ == "__main__":
    main()
