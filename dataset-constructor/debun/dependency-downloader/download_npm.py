"""Download every plain version (x.y.z) of the npm packages in dataset/debun/bundles/npm-packages.txt.

Download only. Uses our resumable downloader (dataset-constructor/top-packages/archive/download__archive.py) with the settings of
detection-methods/aletheia/configs/debun/aletheia.yaml, into
  dataset/debun/dependencies-of-bundles-downloads/npm/mirror/<pkg>@<version>/   (+ meta/, manifests/, report.md)
Already downloaded versions are skipped, so it can be rerun after an interruption.

Next: index them with detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py.

Usage (repository root):  .venv/bin/python dataset-constructor/debun/dependency-downloader/download_npm.py [--packages a,b]
"""
import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/run-aletheia"))
sys.path.insert(0, str(REPO / "dataset-constructor/top-packages/archive"))
from aletheia_runner.config import load_config  # noqa: E402
from download__archive import Downloader  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--packages", default="", help="comma-separated packages (default: all of npm-packages.txt)")
    a = ap.parse_args()
    cfg = load_config(str(REPO / "detection-methods/aletheia/configs/debun/aletheia.yaml"))
    pkgs = [p.strip() for p in a.packages.split(",") if p.strip()] or \
           [l.strip() for l in cfg.input.read_text().splitlines() if l.strip()]
    dl = Downloader(cfg.download_root, registry=cfg.npm_registry, workers=cfg.download_workers, log=print)
    for i, pkg in enumerate(pkgs, 1):
        print(f"[{i}/{len(pkgs)}] {pkg}: download", flush=True)
        dl.run({pkg: None})  # every plain version, as local_version_fetcher.py lists them


if __name__ == "__main__":
    main()
