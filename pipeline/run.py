#!/usr/bin/env python3
"""Aletheia pipeline CLI.

  python pipeline/run.py batch   --config pipeline/config.yaml [--steps bundle,deps,index,detect,evaluate]
  python pipeline/run.py stream  --config pipeline/config.yaml [--retry-failed]
  python pipeline/run.py evaluate --config pipeline/config.yaml
  python pipeline/run.py stop    --config pipeline/config.yaml     (graceful: finishes the current bundle)
  python pipeline/run.py status  --config pipeline/config.yaml
  python pipeline/run.py verify                                    (originals untouched, toolchain present)
  python pipeline/run.py units   --config pipeline/config.yaml [--packages a,b] [--force]
                                   (extension: embedding units for already indexed packages)
  python pipeline/run.py bundle-units --config pipeline/config.yaml [--bundles id1,id2]
                                   (extension: the same units for bundles, with their originals)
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
                                           "bundle-units"])
    ap.add_argument("--config", default=str(PIPELINE_DIR / "config.yaml"))
    ap.add_argument("--steps", default="bundle,deps,index,detect,evaluate")
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--force-detect", action="store_true", help="batch: re-run detection for all bundles")
    ap.add_argument("--packages", default="", help="units: comma-separated packages (default: every indexed package)")
    ap.add_argument("--bundles", default="", help="bundle-units: comma-separated bundle ids (default: all)")
    ap.add_argument("--force", action="store_true", help="units: re-extract packages that already have units")
    ap.add_argument("--parallel", type=int, default=2, help="units: package batches downloaded at the same time")
    args = ap.parse_args()

    if args.command == "verify":
        sys.exit(cmd_verify(args))
    if args.command == "checksums":  # (re)record checksums of the original files
        CHECKSUMS.write_text("".join(f"{h}  {f}\n" for f, h in originals_checksums().items()))
        print(f"Wrote {CHECKSUMS}")
        return

    cfg = load_config(args.config)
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
        missing = backfill(cfg, pkgs, force=args.force, parallel=args.parallel)
        sys.exit(1 if missing else 0)
    elif args.command == "bundle-units":  # extension: embedding units of bundles + their originals
        from aletheia_pipeline.units import extract_bundles
        ids = [b.strip() for b in args.bundles.split(",") if b.strip()] or None
        sys.exit(0 if extract_bundles(cfg, ids) else 1)
    elif args.command == "stop":
        (cfg.work / "STOP").touch()
        print("Stop requested; the run halts after the current bundle.")
    elif args.command == "status":
        print(json.dumps(json.loads((cfg.work / "status.json").read_text()) if (cfg.work / "status.json").exists()
                         else {}, indent=2))


if __name__ == "__main__":
    main()
