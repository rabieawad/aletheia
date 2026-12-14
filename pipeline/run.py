#!/usr/bin/env python3
"""Aletheia pipeline CLI.

  python pipeline/run.py batch   --config pipeline/config.yaml [--steps bundle,deps,index,detect,evaluate]
  python pipeline/run.py stream  --config pipeline/config.yaml [--retry-failed]
        download options of the index step (config keys, see config.py; flags override them for one run):
          --download-source original|mirror   Aletheia's npm_mirror.py (default) / the persistent mirror (download.py)
          --redownload none|local|online       mirror: reuse what is there / re-download damaged / re-download all
          --keep-downloads | --no-keep-downloads   mirror: keep the downloaded versions after indexing, or delete them
          --keep-mirror | --no-keep-mirror     keep tmp/staging after indexing
          --units | --no-units                 extract embedding units while indexing/detecting
          --overwrite-units | --keep-units     re-extract packages that already have units, or keep them
  python pipeline/run.py evaluate --config pipeline/config.yaml
  python pipeline/run.py stop    --config pipeline/config.yaml     (graceful: finishes the current bundle)
  python pipeline/run.py status  --config pipeline/config.yaml
  python pipeline/run.py verify                                    (originals untouched, toolchain present)
  python pipeline/run.py complete-index --config pipeline/config.yaml [--packages a,b] [--batch N] [--chunk N] [--dry-run]
                                   (extension: fingerprint the versions of work/download/mirror that the index lacks,
                                    with the original preprocessor + dolospy, into a copy: work/index-complete)
  python pipeline/run.py download --config pipeline/config.yaml [--packages a,b] [--all-versions] [--workers 8]
                                   [--passes 3] [--repair local|online] [--retry-all] [--report-only]
                                   (extension: resumable download of the indexed versions into work/download/mirror,
                                    retried in rounds, with a list of what was NOT downloaded (missing.txt); rerun
                                    to retry; --repair checks finished versions and downloads damaged ones again)
  python pipeline/run.py units   --config pipeline/config.yaml [--packages a,b] [--force]
                                   [--units-files aletheia]  (Aletheia's file selection -> work/dataset/before-min/packages/)
                                   [--mode download|stream|original]  (download everything first and keep it /
                                    per batch download-extract-delete / Aletheia's npm_mirror.py per batch)
                                   [--mirror DIR]  (extract only, from an existing mirror)
                                   (extension: embedding units for already indexed packages)
  python pipeline/run.py bundle-units --config pipeline/config.yaml [--bundles id1,id2]
                                   (extension: the same units for bundles, with their originals)
  python pipeline/run.py minify-units --config pipeline/config.yaml [--packages a,b] [--bundles id1,id2] [--force]
                                   (extension: minified copies of the units -> work/dataset/after-min/; only what is
                                    missing there unless --force; indexing / units / bundle-units already do this
                                    when minify_units is true)
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from aletheia_pipeline.config import JS_DIR, ORIG_DIR, PIPELINE_DIR, ROOT_DIR, load_config  # noqa: E402
from aletheia_pipeline.util import setup_logging  # noqa: E402

CHECKSUMS = PIPELINE_DIR / "ORIGINALS.sha256"


def originals_checksums() -> dict:
    out = {}
    for p in sorted(ORIG_DIR.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            out[p.relative_to(ROOT_DIR).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def cmd_verify(_args) -> int:
    ok = True
    # 1) originals unchanged
    if CHECKSUMS.exists():
        recorded = dict(line.split("  ", 1)[::-1] for line in CHECKSUMS.read_text().splitlines() if line)
        current = originals_checksums()
        changed = [f for f in recorded if current.get(f) != recorded[f]]
        added = [f for f in current if f not in recorded]
        print(f"[{'ok' if not changed and not added else 'FAIL'}] original files: {len(recorded)} checked, "
              f"{len(changed)} changed, {len(added)} added")
        for f in changed + added:
            print("   ", f)
        ok &= not changed and not added
    # 2) copied JS functions still identical to the original identify.mjs
    orig = (ORIG_DIR / "scripts/identification/identify.mjs").read_text()
    copy = (JS_DIR / "extract_deps.mjs").read_text()
    for name in ("fetchPnpmVersions", "fetchNpmLibraries"):
        body = re.search(rf"// --- BEGIN COPY {name} ---\n(.*?)// --- END COPY", copy, re.S).group(1).strip()
        same = body in orig
        ok &= same
        print(f"[{'ok' if same else 'FAIL'}] {name} copy matches identify.mjs")
    # 3) toolchain
    for tool in ("node", "pnpm"):
        found = shutil.which(tool) is not None
        ok &= found
        print(f"[{'ok' if found else 'FAIL'}] {tool} on PATH")
    nm = (ROOT_DIR / "node_modules/@swc/core").exists() and (ROOT_DIR / "node_modules/workerpool").exists()
    ok &= nm
    print(f"[{'ok' if nm else 'FAIL'}] node_modules installed at project root")
    try:
        cfg = load_config(_args.config)
        from aletheia_pipeline.util import load_dolospy
        load_dolospy(cfg)
        print("[ok] dolospy importable")
    except Exception as e:
        ok = False
        print(f"[FAIL] dolospy: {e}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["batch", "stream", "evaluate", "stop", "status", "verify", "checksums", "units",
                                           "bundle-units", "download", "complete-index", "minify-units"])
    ap.add_argument("--config", default=str(PIPELINE_DIR / "config.yaml"))
    ap.add_argument("--steps", default="bundle,deps,index,detect,evaluate")
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--force-detect", action="store_true", help="batch: re-run detection for all bundles")
    ap.add_argument("--packages", default="", help="units: comma-separated packages (default: every indexed package)")
    ap.add_argument("--bundles", default="", help="bundle-units: comma-separated bundle ids (default: all)")
    ap.add_argument("--force", action="store_true", help="units: re-extract packages that already have units; minify-units: minify again")
    ap.add_argument("--parallel", type=int, default=2, help="units: package batches downloaded at the same time")
    ap.add_argument("--units-files", choices=["preprocessor", "aletheia", "readable"], default=None,
                    help="units / bundle-units: overrides units_files of the config (preprocessor / aletheia -> "
                         "work/dataset/before-min/packages/)")
    ap.add_argument("--mirror", default=None, help="units: an existing mirror (from `download`), nothing is downloaded")
    ap.add_argument("--all-versions", action="store_true",
                    help="download: every plain version in the registry, not only the indexed ones")
    ap.add_argument("--workers", type=int, default=8, help="download: tarballs downloaded at the same time")
    ap.add_argument("--retry-all", action="store_true",
                    help="download: retry also versions that failed for good (404, not in the registry)")
    ap.add_argument("--refresh-meta", action="store_true", help="download: fetch the package metadata again")
    ap.add_argument("--repair", choices=["local", "online"], default=None,
                    help="download / units: check the finished versions first: local = against their manifests "
                         "(no network), online = download again and compare; damaged ones are downloaded again")
    ap.add_argument("--passes", type=int, default=3,
                    help="download / units: rounds per run; what failed is retried later in the same run")
    ap.add_argument("--mode", choices=["download", "stream", "original"], default="download",
                    help="units: download = download everything first (kept in work/download), then extract; "
                         "stream = per batch download, extract, delete; original = Aletheia's npm_mirror.py per batch")
    ap.add_argument("--report-only", action="store_true", help="download: only (re)write the report")
    ap.add_argument("--index-out", default=None, help="complete-index: the completed copy (default <work>/index-complete)")
    ap.add_argument("--batch", type=int, default=8, help="complete-index: packages per dolospy run")
    ap.add_argument("--chunk", type=int, default=0,
                    help="complete-index: at most this many versions per dolospy run (0 = a whole package); "
                         "a big package is then fingerprinted in parts and merged (same fingerprints, less memory)")
    ap.add_argument("--dry-run", action="store_true", help="complete-index: only list what would be added")
    ap.add_argument("--download-dir", default=None, help="download / units / index step: default <work>/download "
                                                         "(config: download_dir)")
    ap.add_argument("--download-source", choices=["original", "mirror"], default=None,
                    help="batch / stream index step: config download_source")
    ap.add_argument("--redownload", choices=["none", "local", "online"], default=None,
                    help="batch / stream index step (mirror source): config redownload")
    ap.add_argument("--keep-downloads", action=argparse.BooleanOptionalAction, default=None,
                    help="batch / stream index step (mirror source): config keep_downloads")
    ap.add_argument("--keep-mirror", action=argparse.BooleanOptionalAction, default=None,
                    help="batch / stream: config keep_mirror (keep tmp/staging)")
    ap.add_argument("--units", dest="extract_units", action=argparse.BooleanOptionalAction, default=None,
                    help="batch / stream: config extract_units")
    ap.add_argument("--overwrite-units", dest="units_overwrite", action="store_true", default=None,
                    help="config units_overwrite: true (re-extract existing units)")
    ap.add_argument("--keep-units", dest="units_overwrite", action="store_false",
                    help="config units_overwrite: false (keep existing units)")
    ap.add_argument("--minify", dest="minify_units", action=argparse.BooleanOptionalAction, default=None,
                    help="config minify_units: also write minified units (work/dataset/after-min/)")
    args = ap.parse_args()

    if args.command == "verify":
        sys.exit(cmd_verify(args))
    if args.command == "checksums":  # (re)record checksums of the original files
        CHECKSUMS.write_text("".join(f"{h}  {f}\n" for f, h in originals_checksums().items()))
        print(f"Wrote {CHECKSUMS}")
        return

    cfg = load_config(args.config)
    if args.units_files:
        cfg.units_files = args.units_files
    for key in ("download_source", "redownload", "keep_downloads", "keep_mirror", "extract_units", "units_overwrite",
                "minify_units"):
        if getattr(args, key) is not None:
            setattr(cfg, key, getattr(args, key))
    if args.download_dir:
        cfg.download_dir = str(Path(args.download_dir).resolve())
    if args.workers != 8:
        cfg.download_workers = args.workers
    cfg.ensure_dirs()
    setup_logging(cfg)

    if args.command == "batch":
        from aletheia_pipeline.runner import BATCH_STEPS, run_batch
        which = tuple(s.strip() for s in args.steps.split(",") if s.strip())
        bad = set(which) - set(BATCH_STEPS)
        if bad:
            sys.exit(f"Unknown steps: {bad}")
        run_batch(cfg, which, force_detect=args.force_detect)
    elif args.command == "stream":
        from aletheia_pipeline.runner import run_stream
        run_stream(cfg, retry_failed=args.retry_failed)
    elif args.command == "evaluate":
        from aletheia_pipeline.evaluate import evaluate, format_table
        print(format_table(evaluate(cfg)))
    elif args.command == "units":  # extension: embedding units for already indexed packages
        from aletheia_pipeline.units import backfill
        pkgs = [p.strip() for p in args.packages.split(",") if p.strip()] or None
        try:
            missing = backfill(cfg, pkgs, force=args.force or cfg.units_overwrite, parallel=args.parallel,
                               mirror=Path(args.mirror).resolve() if args.mirror else None, mode=args.mode,
                               dl_opts=dict(workers=args.workers, passes=args.passes, repair=args.repair,
                                            retry_all=args.retry_all, refresh_meta=args.refresh_meta))
        except KeyboardInterrupt:
            sys.exit(130)
        sys.exit(1 if missing else 0)
    elif args.command == "download":  # extension: resumable mirror of the indexed versions + missing report
        from aletheia_pipeline.download import Downloader, wanted_from_index
        from aletheia_pipeline.util import log
        dl = Downloader(cfg.download_root, registry=cfg.npm_registry, workers=args.workers, passes=args.passes,
                        log=log.info)
        if args.report_only:
            rep = dl.report()
        else:
            pkgs = [p.strip() for p in args.packages.split(",") if p.strip()] or None
            try:
                rep = dl.run(wanted_from_index(cfg.index_dir, pkgs, args.all_versions),
                             retry_all=args.retry_all, refresh_meta=args.refresh_meta, repair=args.repair)
            except KeyboardInterrupt:
                sys.exit(130)
        sys.exit(1 if rep["totals"]["missing"] else 0)
    elif args.command == "complete-index":  # extension: add the versions the index lacks (from the download mirror)
        from aletheia_pipeline.reindex import complete_index
        from aletheia_pipeline.util import log
        mirror = Path(args.mirror).resolve() if args.mirror else cfg.download_root / "mirror"
        out = Path(args.index_out).resolve() if args.index_out else cfg.work / "index-complete"
        pkgs = [p.strip() for p in args.packages.split(",") if p.strip()] or None
        try:
            r = complete_index(cfg, mirror, out, pkgs, batch=args.batch, chunk=args.chunk, dry_run=args.dry_run,
                               pseudo_dir=cfg.work / "pseudobundles-complete")
        except KeyboardInterrupt:
            sys.exit(130)
        log.info("complete-index: %s", {k: v for k, v in r.items() if k != "todo"})
        if args.dry_run:
            for fs, vs in sorted(r["todo"].items()):
                print(f"{fs}: {len(vs)} new ({vs[0]} .. {vs[-1]})")
        sys.exit(1 if r.get("failed") else 0)
    elif args.command == "bundle-units":  # extension: embedding units of bundles + their originals
        from aletheia_pipeline.units import extract_bundles
        ids = [b.strip() for b in args.bundles.split(",") if b.strip()] or None
        sys.exit(0 if extract_bundles(cfg, ids) else 1)
    elif args.command == "minify-units":  # extension: minified copies of the units (what gets embedded)
        from aletheia_pipeline.units import minify
        from aletheia_pipeline.util import fs_name
        pkgs = [fs_name(p.strip()) for p in args.packages.split(",") if p.strip()] or None
        ids = [b.strip() for b in args.bundles.split(",") if b.strip()] or None
        ok = True
        if pkgs or not ids:
            ok &= minify(cfg, pkgs, bundles=False, force=args.force)
        if ids or not pkgs:
            ok &= minify(cfg, ids, bundles=True, force=args.force)
        sys.exit(0 if ok else 1)
    elif args.command == "stop":
        (cfg.work / "STOP").touch()
        print("Stop requested; the run halts after the current bundle.")
    elif args.command == "status":
        print(json.dumps(json.loads((cfg.work / "status.json").read_text()) if (cfg.work / "status.json").exists()
                         else {}, indent=2))


if __name__ == "__main__":
    main()
