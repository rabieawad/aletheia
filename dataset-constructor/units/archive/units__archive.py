#!/usr/bin/env python3
# ARCHIVE (replaced by the shorter ../units.py; same behaviour, see archive/README.md).
"""Units (not part of Aletheia): the functions and other code units of every indexed version of a package, and of
every bundle, for the embedding and JSNorm approaches. Aletheia's index, matching and results are not changed.

  # packages: every version in the config's index (or --packages), from Aletheia's file selection
  python dataset-constructor/units/units.py packages --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--packages a,b] [--force]
         [--mirror DIR] [--mode download|stream|original]
  # bundles: every unit of each bundle, with its original unit from the source map
  python dataset-constructor/units/units.py bundles  --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--bundles id1,id2]
  # minified copies (Aletheia's swc settings; what gets embedded), only what is missing unless --force
  python dataset-constructor/units/units.py minify   --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--packages a,b] [--bundles id1,id2] [--force]

Where the files come from (config units_files): "preprocessor" = exactly the files of each version's pseudo-bundle
(recorded while indexing in <work>/selected-files/); "aletheia" = Aletheia's fileSelector() called again;
"readable" = src/ > lib/ > esm/. Versions: from --mirror (dataset-constructor/top-packages/download_versions.py), otherwise downloaded
(--mode download: keep them in <work>/download; stream: download, extract, delete per batch; original: Aletheia's
npm_mirror.py per batch).

    <work>/dataset/before-min/packages/<pkg>.units.jsonl   unique units, each with every place it occurs
    <work>/dataset/before-min/bundles/<id>.bundle.jsonl    every unit of the bundle, with its ground truth
    <work>/dataset/after-min/...                           the minified copies
"""
from __future__ import annotations

import gzip
import json
import os
import shutil
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "detection-methods/aletheia/run-aletheia"))
sys.path.insert(0, str(HERE.parents[1] / "top-packages/archive"))
from aletheia_runner.config import ORIG_SCRIPTS, PY_DIR, Config, load_config  # noqa: E402
JS_DIR = HERE  # the archived .mjs scripts next to this file
from aletheia_runner.util import base_env, clear_dir, fs_name, log, read_json, run, setup_logging  # noqa: E402


def units_file(cfg: Config, pkg: str) -> Path:
    return cfg.units_dir / f"{fs_name(pkg)}.units.jsonl"


def units_script(cfg: Config) -> str:
    """extract_units.mjs (readable sources) or extract_units_aletheia.mjs (Aletheia's file selection)."""
    if cfg.units_files not in ("readable", "aletheia", "preprocessor"):
        raise ValueError(f"units_files must be 'preprocessor', 'aletheia' or 'readable', not {cfg.units_files!r}")
    return "extract_units__archive.mjs" if cfg.units_files == "readable" else "extract_units_aletheia__archive.mjs"


def extract(cfg: Config, mirror: Path, pkgs: list[str], versions: dict[str, list[str]] | None = None,
            tmp: Path | None = None) -> bool:
    """Extract units for `pkgs` from a mirror folder. Never raises."""
    if not pkgs:
        return True
    tmp = tmp or cfg.tmp_dir
    tmp.mkdir(parents=True, exist_ok=True)
    pf, vf = tmp / "units-packages.json", tmp / "units-versions.json"
    pf.write_text(json.dumps(pkgs))
    heap = os.environ.get("ALETHEIA_UNITS_HEAP_MB", "6000")  # big packages (lodash, simple-icons) need more
    cmd = ["node", f"--max-old-space-size={heap}", "--stack-size=20000", JS_DIR / units_script(cfg),
           "--mirror", mirror, "--out", cfg.units_dir, "--packages", pf]
    if versions:
        vf.write_text(json.dumps(versions))
        cmd += ["--versions", vf]
    if cfg.units_files == "preprocessor":
        # the files the preprocessor selected while indexing (js/file-selector-capture.mjs); no new selection
        cmd += ["--selection", cfg.selection_dir]
    if cfg.unit_kinds:
        cmd += ["--kinds", ",".join(cfg.unit_kinds)]
    try:
        cp = run(cmd, env=base_env(cfg), check=False, name="units")
        ok = cp.returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning("Unit extraction failed for %s: %s", ", ".join(pkgs[:5]), e)
        return False
    if cfg.minify_units:  # the units were just (re)written: minify exactly these again
        minify(cfg, [fs_name(p) for p in pkgs], bundles=False, force=True, tmp=tmp)
    return ok


def minify(cfg: Config, names: list[str] | None = None, bundles: bool = False, force: bool = False,
           tmp: Path | None = None) -> bool:
    """Minified copies of unit files (js/minify_units.mjs: Aletheia's swc minify, what gets embedded):
    <units_dir> -> <units_min_dir>, or the bundle dirs with bundles=True. names: package fs names / bundle ids
    (None = all). Without force, outputs that exist are skipped (resumable). Never raises."""
    src, dst = (cfg.bundle_units_dir, cfg.bundle_units_min_dir) if bundles else (cfg.units_dir, cfg.units_min_dir)
    if not src.exists() or names == []:
        return True
    cmd = ["node", f"--max-old-space-size={os.environ.get('ALETHEIA_UNITS_HEAP_MB', '6000')}",
           JS_DIR / "minify_units__archive.mjs", "--dir", src, dst]
    if names is not None:
        tmp = tmp or cfg.tmp_dir
        tmp.mkdir(parents=True, exist_ok=True)
        nf = tmp / f"minify-{'bundles' if bundles else 'packages'}-{os.getpid()}-{threading.get_ident()}.json"
        nf.write_text(json.dumps(names))
        cmd += ["--only", nf]
    if force:
        cmd.append("--force")
    try:
        return run(cmd, env=base_env(cfg), check=False, name="minify-units").returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning("Minifying units failed (%s): %s", ", ".join((names or ["all"])[:5]), e)
        return False


def extract_bundles(cfg: Config, bids: list[str] | None = None) -> bool:
    """Units of bundles (all, or `bids`) with their originals from the source map. Never raises."""
    heap = os.environ.get("ALETHEIA_UNITS_HEAP_MB", "6000")
    cmd = ["node", f"--max-old-space-size={heap}", "--stack-size=20000", JS_DIR / "extract_bundle_units__archive.mjs",
           "--bundles", cfg.bundles_dir, "--out", cfg.bundle_units_dir, "--units", cfg.units_dir]
    if bids:
        cmd += ["--ids", ",".join(bids)]
    try:
        ok = run(cmd, env=base_env(cfg), check=False, name="bundle-units").returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning("Bundle unit extraction failed: %s", e)
        return False
    if cfg.minify_units:
        minify(cfg, bids, bundles=True, force=True)
    return ok


def _manifest(cfg: Config) -> dict:
    return read_json(cfg.index_dir / "_manifest.json", {"packages": {}}).get("packages", {})


UNITS_MODES = ("download", "stream", "original")


def _missing_pkg(line: str) -> str:
    """The package of a missing.txt line ("pkg@version reason" or "pkg reason"; pkg may be "@scope/name")."""
    tok = line.split(" ")[0]
    return tok.rsplit("@", 1)[0] if "@" in tok[1:] else tok


def backfill(cfg: Config, packages: list[str] | None = None, force: bool = False, batch: int = 4, parallel: int = 3,
             mirror: Path | None = None, mode: str = "download", dl_opts: dict | None = None):
    """Extract units for indexed packages that have none yet (all of them with force=True), for the versions in
    the index. Where the files come from:
      mode "download": first download EVERYTHING into the persistent mirror <work>/download (download.py:
                       resumable, retries, report of what is missing), keep it, then extract from it
      mode "stream":   per batch of packages: download.py into a temporary folder, extract, delete; what could not
                       be downloaded is collected in <work>/download-stream/missing.txt
      mode "original": per batch: the ORIGINAL local_version_fetcher.py + npm_mirror.py (as Aletheia), extract,
                       delete (npm_mirror.py skips failed versions silently)
      mirror=<dir>:    extract only, from that existing mirror
    dl_opts: options of Downloader / Downloader.run (workers, passes, repair, retry_all, refresh_meta)."""
    if mode not in UNITS_MODES:
        raise ValueError(f"units mode must be one of {UNITS_MODES}, not {mode!r}")
    from download__archive import Downloader
    dl_opts = dict(dl_opts or {})
    run_opts = {k: dl_opts.pop(k) for k in ("repair", "retry_all", "refresh_meta") if k in dl_opts}
    man = _manifest(cfg)
    todo = [p for p in (packages or sorted(man)) if p in man and man[p].get("versions")]
    if not force:
        todo = [p for p in todo if not units_file(cfg, p).exists()]
    log.info("Units backfill (%s): %d package(s) to extract (%d indexed)", "mirror" if mirror else mode, len(todo), len(man))
    cfg.units_dir.mkdir(parents=True, exist_ok=True)
    if mirror is None and mode == "download" and todo:
        dl = Downloader(cfg.download_root, registry=cfg.npm_registry, log=log.info, **dl_opts)
        rep = dl.run({p: sorted(man[p]["versions"]) for p in todo}, **run_opts)
        log.info("Units: download done, %d version(s) NOT downloaded (%s); extracting from %s",
                 rep["totals"]["missing"], dl.root / "missing.txt", dl.mirror)
        mirror = dl.mirror
    batches = [todo[i:i + batch] for i in range(0, len(todo), batch)]
    done = [0]
    t0 = time.time()
    stream_dir = cfg.work / "download-stream"
    stream_lock = threading.Lock()

    def one(i_batch):
        i, pkgs = i_batch
        work = cfg.tmp_dir / f"units-{i}"
        want = {p: sorted(man[p]["versions"]) for p in pkgs}
        if mirror is not None:  # already downloaded: extract only
            clear_dir(work)
            try:
                extract(cfg, mirror, pkgs, want, tmp=work)
            finally:
                shutil.rmtree(work, ignore_errors=True)
                done[0] += len(pkgs)
                log.info("Units: %d/%d packages (%.0f min)", done[0], len(todo), (time.time() - t0) / 60)
            return
        if mode == "stream":  # download.py into a temporary folder, extract, delete
            clear_dir(work)
            try:
                dl = Downloader(work / "dl", registry=cfg.npm_registry, log=log.info, **dl_opts)
                rep = dl.run(want, **{k: v for k, v in run_opts.items() if k != "repair"})
                extract(cfg, dl.mirror, pkgs, want, tmp=work)
                with stream_lock:
                    stream_dir.mkdir(parents=True, exist_ok=True)
                    lines = (dl.root / "missing.txt").read_text()
                    old = (stream_dir / "missing.txt").read_text() if (stream_dir / "missing.txt").exists() else ""
                    keep = [x for x in old.splitlines() if _missing_pkg(x) not in pkgs]  # this batch: replaced
                    (stream_dir / "missing.txt").write_text("".join(x + "\n" for x in keep) + lines)
                    for p in pkgs:
                        (stream_dir / f"{fs_name(p)}.report.json").write_text(json.dumps(rep["packages"].get(p), indent=1))
            finally:
                shutil.rmtree(work, ignore_errors=True)
                done[0] += len(pkgs)
                log.info("Units (stream): %d/%d packages (%.0f min)", done[0], len(todo), (time.time() - t0) / 60)
            return
        mdir = work / "mirror"
        clear_dir(work)
        clear_dir(mdir)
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
            wset = {p: set(v) for p, v in want.items()}
            with gzip.open(gz) as f:
                libs = json.load(f)
            libs = {p: [m for m in metas if m["version"] in wset.get(p, ())] for p, metas in libs.items()}
            with gzip.open(gz, "wb") as f:
                f.write(json.dumps(libs).encode())
            # original npm mirror (only *.js / *.json, as for indexing)
            run([sys.executable, "npm_mirror.py", gz], cwd=ORIG_SCRIPTS, env=dict(env, NPM_DIR=str(mdir)),
                check=False, name="units-mirror")
            extract(cfg, mdir, pkgs, want, tmp=work)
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


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["packages", "bundles", "minify"])
    ap.add_argument("--config", required=True)
    ap.add_argument("--packages", default="", help="comma-separated packages (default: every indexed package)")
    ap.add_argument("--bundles", default="", help="comma-separated bundle ids (default: all)")
    ap.add_argument("--force", action="store_true", help="extract / minify again what already exists")
    ap.add_argument("--units-files", choices=["preprocessor", "aletheia", "readable"], default=None,
                    help="overrides units_files of the config")
    ap.add_argument("--mirror", default=None, help="packages: a folder of downloaded versions; nothing is downloaded")
    ap.add_argument("--mode", choices=list(UNITS_MODES), default="download", help="packages: how versions are downloaded")
    ap.add_argument("--parallel", type=int, default=2, help="packages: batches downloaded at the same time")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--passes", type=int, default=3)
    ap.add_argument("--repair", choices=["local", "online"], default=None)
    ap.add_argument("--retry-all", action="store_true")
    ap.add_argument("--refresh-meta", action="store_true")
    ap.add_argument("--no-minify", action="store_true", help="do not write minified copies right after extracting")
    a = ap.parse_args()
    cfg = load_config(a.config)
    if a.units_files:
        cfg.units_files = a.units_files
    if a.no_minify:
        cfg.minify_units = False
    cfg.ensure_dirs()
    setup_logging(cfg)
    pkgs = [p.strip() for p in a.packages.split(",") if p.strip()] or None
    ids = [b.strip() for b in a.bundles.split(",") if b.strip()] or None
    if a.what == "packages":
        try:
            missing = backfill(cfg, pkgs, force=a.force or cfg.units_overwrite, parallel=a.parallel,
                               mirror=Path(a.mirror).resolve() if a.mirror else None, mode=a.mode,
                               dl_opts=dict(workers=a.workers, passes=a.passes, repair=a.repair,
                                            retry_all=a.retry_all, refresh_meta=a.refresh_meta))
        except KeyboardInterrupt:
            sys.exit(130)
        sys.exit(1 if missing else 0)
    if a.what == "bundles":
        sys.exit(0 if extract_bundles(cfg, ids) else 1)
    ok = True
    names = [fs_name(p) for p in pkgs] if pkgs else None
    if names or not ids:
        ok &= minify(cfg, names, bundles=False, force=a.force)
    if ids or not names:
        ok &= minify(cfg, ids, bundles=True, force=a.force)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
