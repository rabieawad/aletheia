"""Download (our downloader), build pseudo-bundles, fingerprint (dolospy) and extract function units for the npm
packages in input/npm-packages.txt, one package at a time (a failure stops only that package).

Per package, with this project's config.yaml: (1) download every plain version with our downloader
(dataset-constructor/top-packages/download.py) -> work/download/mirror/; (2) Aletheia's index tool
(aletheia_tools.index.ensure_index) with that mirror -> work/index/, work/selected-files/, work/pseudobundles/;
(3) units of the indexed versions from the files each pseudo-bundle was made of (dataset-constructor/units/units.py)
-> work/dataset/. A package already in work/index/_manifest.json is skipped, so the script can be rerun after an
interruption. Progress: work/logs/aletheia.log, work/index_npm.json.

Usage (from the repository root):  .venv/bin/python dataset-constructor/debun/index_npm.py
"""
import datetime
import json
import os
import sys
import time
import traceback
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[2] / "results/debun")
sys.path.insert(0, str(PROJ.parents[1] / "detection-methods/aletheia/tools"))
sys.path.insert(0, str(PROJ.parents[1] / "dataset-constructor/units"))
sys.path.insert(0, str(PROJ.parents[1] / "dataset-constructor/top-packages"))
# the preprocessor and the unit extractor run node: use the repository's own copy
os.environ["PATH"] = str(PROJ.parents[1] / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")
from aletheia_tools import index as steps  # noqa: E402
from aletheia_tools.config import load_config  # noqa: E402
from aletheia_tools.util import log, setup_logging  # noqa: E402
from download import Downloader  # noqa: E402
from units import extract as extract_units  # noqa: E402

cfg = load_config(str(PROJ.parents[1] / "configs/debun/aletheia.yaml"))
cfg.mirror_dir = str(cfg.download_root / "mirror")  # the index tool links versions from here
cfg.ensure_dirs()
dl = Downloader(cfg.download_root, registry=cfg.npm_registry, workers=cfg.download_workers, log=log.info)
setup_logging(cfg)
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
            dl.run({pkg: None})  # every plain version, as local_version_fetcher.py lists them
            steps.ensure_index(cfg, {pkg: set()}, pre)
            e = steps.load_manifest(cfg)["packages"].get(pkg, {})
            if e.get("versions"):
                extract_units(cfg, cfg.mirror, [pkg], {pkg: e["versions"]})
            status[pkg] = {"state": "ok", "indexed_versions": len(e.get("versions", [])), "seconds": round(time.time() - t0)}
        except Exception as ex:  # noqa: BLE001
            status[pkg] = {"state": "failed", "error": str(ex), "trace": traceback.format_exc()[-2000:]}
            log.error("%s failed: %s", pkg, ex)
        status[pkg]["at"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        status_file.write_text(json.dumps(status, indent=1))
        log.info("[%d/%d] %s: %s", i, len(pkgs), pkg, status[pkg])
finally:
    pre.stop()
