"""EXTENSION (not part of Aletheia): embedding units per package.

While indexing, the ORIGINAL npm_mirror.py downloads every version of a package into the staging folder. Before
that folder is deleted, pipeline/js/extract_units.mjs reads the same files and writes, per package:

    <work>/units/<pkg>.units.jsonl   unique functions and useful code outside functions (objects, arrays,
                                     regexes, class outlines, export lists), each with every place it occurs
    <work>/units/<pkg>.summary.json  counts and sizes

While detecting, pipeline/js/extract_bundle_units.mjs writes the same units for each bundle:

    <work>/bundle-units/<id>.bundle.jsonl     every unit of the bundle (all kinds, no deduplication); each carries its ground truth from
                                              the source map (package, version, original file and line) and the
                                              id of its original unit
    <work>/bundle-units/<id>.originals.jsonl  those original (unminified) units, from the map's sourcesContent

Aletheia's index, matching and results are not changed: this only reads the downloaded files and bundles.

`backfill` does the same for packages that are already indexed (their mirror was deleted after indexing): it
downloads them again with the original local_version_fetcher.py and npm_mirror.py, limited to the versions in
the index, a few packages at a time.
"""
from __future__ import annotations

import gzip
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .config import JS_DIR, ORIG_SCRIPTS, PY_DIR, Config
from .util import base_env, clear_dir, fs_name, log, read_json, run


def units_file(cfg: Config, pkg: str) -> Path:
    return cfg.units_dir / f"{fs_name(pkg)}.units.jsonl"


def extract(cfg: Config, mirror: Path, pkgs: list[str], versions: dict[str, list[str]] | None = None,
            tmp: Path | None = None) -> bool:
    """Extract units for `pkgs` from a mirror folder. Never raises: a failure here must not stop indexing."""
    if not pkgs:
        return True
    tmp = tmp or cfg.tmp_dir
    tmp.mkdir(parents=True, exist_ok=True)
    pf, vf = tmp / "units-packages.json", tmp / "units-versions.json"
    pf.write_text(json.dumps(pkgs))
    heap = os.environ.get("ALETHEIA_UNITS_HEAP_MB", "6000")  # big packages (lodash, simple-icons) need more
    cmd = ["node", f"--max-old-space-size={heap}", "--stack-size=20000", JS_DIR / "extract_units.mjs",
           "--mirror", mirror, "--out", cfg.units_dir, "--packages", pf]
    if versions:
        vf.write_text(json.dumps(versions))
        cmd += ["--versions", vf]
    try:
        cp = run(cmd, env=base_env(cfg), check=False, name="units")
        return cp.returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning("Unit extraction failed for %s: %s", ", ".join(pkgs[:5]), e)
        return False


def extract_bundles(cfg: Config, bids: list[str] | None = None) -> bool:
    """Units of bundles (all, or `bids`) with their originals from the source map. Never raises."""
    heap = os.environ.get("ALETHEIA_UNITS_HEAP_MB", "6000")
    cmd = ["node", f"--max-old-space-size={heap}", "--stack-size=20000", JS_DIR / "extract_bundle_units.mjs",
           "--bundles", cfg.bundles_dir, "--out", cfg.bundle_units_dir, "--units", cfg.units_dir]
    if bids:
        cmd += ["--ids", ",".join(bids)]
    try:
        return run(cmd, env=base_env(cfg), check=False, name="bundle-units").returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning("Bundle unit extraction failed: %s", e)
        return False


def _manifest(cfg: Config) -> dict:
    return read_json(cfg.index_dir / "_manifest.json", {"packages": {}}).get("packages", {})


def backfill(cfg: Config, packages: list[str] | None = None, force: bool = False, batch: int = 4, parallel: int = 3):
    """Extract units for indexed packages that have none yet (all of them with force=True)."""
    man = _manifest(cfg)
    todo = [p for p in (packages or sorted(man)) if p in man and man[p].get("versions")]
    if not force:
        todo = [p for p in todo if not units_file(cfg, p).exists()]
    log.info("Units backfill: %d package(s) to extract (%d indexed)", len(todo), len(man))
    cfg.units_dir.mkdir(parents=True, exist_ok=True)
    batches = [todo[i:i + batch] for i in range(0, len(todo), batch)]
    done = [0]
    t0 = time.time()

    def one(i_batch):
        i, pkgs = i_batch
        work = cfg.tmp_dir / f"units-{i}"
        mirror = work / "mirror"
        clear_dir(work)
        clear_dir(mirror)
        try:
            env = base_env(cfg)
            (work / "pkgs.json").write_text(json.dumps(pkgs))
            # original version fetcher (writes npm-versions.json.gz next to pkgs.json)
            run([sys.executable, PY_DIR / "run_with_registry.py", "local_version_fetcher.py", work / "pkgs.json"],
                cwd=ORIG_SCRIPTS, env=env, check=False, name="units-versions")
            gz = work / "npm-versions.json.gz"
            if not gz.exists():
                log.warning("Units: no version list for %s", ", ".join(pkgs))
                return
            want = {p: set(man[p]["versions"]) for p in pkgs}
            with gzip.open(gz) as f:
                libs = json.load(f)
            libs = {p: [m for m in metas if m["version"] in want.get(p, ())] for p, metas in libs.items()}
            with gzip.open(gz, "wb") as f:
                f.write(json.dumps(libs).encode())
            # original npm mirror (only *.js / *.json, as for indexing)
            run([sys.executable, "npm_mirror.py", gz], cwd=ORIG_SCRIPTS, env=dict(env, NPM_DIR=str(mirror)),
                check=False, name="units-mirror")
            extract(cfg, mirror, pkgs, {p: sorted(v) for p, v in want.items()}, tmp=work)
        finally:
            shutil.rmtree(work, ignore_errors=True)
            done[0] += len(pkgs)
            log.info("Units backfill: %d/%d packages (%.0f min)", done[0], len(todo), (time.time() - t0) / 60)

    with ThreadPoolExecutor(max_workers=max(1, parallel)) as ex:
        list(ex.map(one, enumerate(batches)))
    missing = [p for p in todo if not units_file(cfg, p).exists()]
    if missing:
        log.warning("Units backfill: no units for %d package(s): %s", len(missing), ", ".join(missing[:30]))
    return missing
