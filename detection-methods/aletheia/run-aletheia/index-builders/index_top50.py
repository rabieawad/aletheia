#!/usr/bin/env python3
"""Build the top-50 fingerprint index (indexes/top-50/fingerprints/, used by top-50 and its 7 bundler variants) with
the ORIGINAL code (version list, download, preprocessor, dolospy). Works with any config.

  # every package the bundles need (their ground truth, and their compartments if "compartments" is a mode):
  python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml --from-bundles
  # given packages:
  python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml --packages react,lodash
  # add the versions the index lacks, from a folder of downloaded versions, into a copy of the index:
  python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml --complete --mirror DIR [--index-out DIR]

Index only: the versions come from a folder downloaded before (config mirror_dir, or --mirror) by
  python dataset-constructor/top-packages/download_versions.py <config>
(our downloader: retries, resumes, checks each tarball). Aletheia's own npm_mirror.py is not used: it skips versions
silently on errors. Output, as the config sets it (top-50):
  index_path         indexes/top-50/fingerprints/<pkg>.index.json (+ _manifest.json)
  pseudobundles_path indexes/top-50/pseudobundles/ (every pseudo-bundle)
  work_dir           runs/top-50/selected-files/ (the files of each pseudo-bundle), logs/
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # run-aletheia/ (aletheia_runner)
import os  # noqa: E402
os.environ["PATH"] = str(Path(__file__).resolve().parents[4] / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")  # the repository's Node
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.index import Preprocessor, bundle_requirements, cleanup_scratch, ensure_index  # noqa: E402
from aletheia_runner.util import log, setup_logging  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    ap.add_argument("--from-bundles", action="store_true", help="index what the bundles in <work>/bundles need")
    ap.add_argument("--packages", default="", help="comma-separated packages to index")
    ap.add_argument("--mirror", default=None, help="folder of downloaded versions (<pkg>@<version>/); overrides mirror_dir")
    ap.add_argument("--complete", action="store_true", help="add the versions of --mirror that the index lacks")
    ap.add_argument("--index-out", default=None, help="--complete: the completed copy (default <work>/index-complete)")
    ap.add_argument("--batch", type=int, default=8, help="--complete: packages per dolospy run")
    ap.add_argument("--chunk", type=int, default=0, help="--complete: at most this many versions per dolospy run")
    ap.add_argument("--dry-run", action="store_true", help="--complete: only list what would be added")
    a = ap.parse_args()
    cfg = load_config(a.config)
    if a.mirror:
        cfg.mirror_dir = str(Path(a.mirror).resolve())
    if not cfg.mirror or not cfg.mirror.is_dir():
        sys.exit(f"no downloaded versions ({cfg.mirror or 'mirror_dir not set'}). This script only indexes: download first with\n"
                 f"  python dataset-constructor/top-packages/download_versions.py {a.config}\n"
                 "then set mirror_dir in the config (or pass --mirror DIR).")
    cfg.ensure_dirs()
    setup_logging(cfg)
    pkgs = [p.strip() for p in a.packages.split(",") if p.strip()]

    if a.complete:
        from aletheia_runner.reindex import complete_index
        if not cfg.mirror:
            sys.exit("--complete needs --mirror (or mirror_dir in the config)")
        out = Path(a.index_out).resolve() if a.index_out else cfg.work / "index-complete"
        r = complete_index(cfg, cfg.mirror, out, pkgs or None, batch=a.batch, chunk=a.chunk, dry_run=a.dry_run,
                           pseudo_dir=cfg.work / "pseudobundles-complete")
        log.info("complete: %s", {k: v for k, v in r.items() if k != "todo"})
        if a.dry_run:
            for fs, vs in sorted(r["todo"].items()):
                print(f"{fs}: {len(vs)} new ({vs[0]} .. {vs[-1]})")
        sys.exit(1 if r.get("failed") else 0)

    req: dict[str, set] = {p: set() for p in pkgs}
    if a.from_bundles:
        for pkg, vers in bundle_requirements(cfg).items():
            req.setdefault(pkg, set()).update(vers)
    if not req:
        sys.exit("nothing to index: give --from-bundles or --packages")
    pre = Preprocessor(cfg)
    try:
        done = ensure_index(cfg, req, pre)
        log.info("Indexed %d package(s)", len(done))
    finally:
        pre.stop()
        if not cfg.keep_mirror:
            cleanup_scratch(cfg)


if __name__ == "__main__":
    main()
