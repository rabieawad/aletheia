#!/usr/bin/env python3
"""Units (not part of Aletheia): the functions and other code units of every indexed package version and of every
bundle, for the embedding and JSNorm methods. This script runs the .mjs extractors next to it.

  python dataset-constructor/units/units.py packages --config <aletheia.yaml> [--packages a,b] [--force] [--mirror DIR] [--mode download|stream|original]
  python dataset-constructor/units/units.py bundles  --config <aletheia.yaml> [--bundles id1,id2]
  python dataset-constructor/units/units.py minify   --config <aletheia.yaml> [--packages a,b] [--bundles id1,id2] [--force]

Which files of a version (config units_files): "preprocessor" = exactly the files of its pseudo-bundle (recorded while
indexing), "aletheia" = Aletheia's fileSelector() run again, "readable" = src/ > lib/ > esm/.
Where the versions come from: --mirror DIR (already downloaded), else --mode download (download everything to
<work>/download first), stream (per batch: download, extract, delete) or original (per batch: Aletheia's own
local_version_fetcher.py + npm_mirror.py).

Output: <units>/before-min/packages/<pkg>.units.jsonl, before-min/bundles/<id>.bundle.jsonl, and the minified copies
in after-min/ (written right after each extraction unless --no-minify).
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
sys.path.insert(0, str(HERE.parents[1] / "detection-methods/aletheia/run-aletheia"))
sys.path.insert(0, str(HERE.parent / "top-packages/archive"))
from aletheia_runner.config import ORIG_SCRIPTS, PY_DIR, Config, load_config  # noqa: E402
from aletheia_runner.config import UNITS_JS_DIR as JS_DIR  # noqa: E402
from aletheia_runner.util import base_env, clear_dir, fs_name, log, read_json, run, setup_logging  # noqa: E402

UNITS_MODES = ("download", "stream", "original")


def node(script: str, *args, stack: bool = True) -> list:
    heap = os.environ.get("ALETHEIA_UNITS_HEAP_MB", "6000")  # big packages (lodash, simple-icons) need more
    return ["node", f"--max-old-space-size={heap}", *(["--stack-size=20000"] if stack else []), JS_DIR / script, *args]


def run_ok(cfg: Config, cmd: list, name: str, fail: str, *fail_args) -> bool | None:
    """Run a node command: True / False by its exit code; None (and a warning) if it could not run at all."""
    try:
        return run(cmd, env=base_env(cfg), check=False, name=name).returncode == 0
    except Exception as e:  # noqa: BLE001
        log.warning(fail, *fail_args, e)
        return None


def units_file(cfg: Config, pkg: str) -> Path:
    return cfg.units_dir / f"{fs_name(pkg)}.units.jsonl"


def units_script(cfg: Config) -> str:
    if cfg.units_files not in ("readable", "aletheia", "preprocessor"):
        raise ValueError(f"units_files must be 'preprocessor', 'aletheia' or 'readable', not {cfg.units_files!r}")
    return "extract_units.mjs" if cfg.units_files == "readable" else "extract_units_aletheia.mjs"


def extract(cfg: Config, mirror: Path, pkgs: list[str], versions: dict[str, list[str]] | None = None,
            tmp: Path | None = None) -> bool:
    """Units of `pkgs` from a folder of downloaded versions (only `versions` if given), then their minified copies."""
    if not pkgs:
        return True
    tmp = tmp or cfg.tmp_dir
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / "units-packages.json").write_text(json.dumps(pkgs))
    cmd = node(units_script(cfg), "--mirror", mirror, "--out", cfg.units_dir, "--packages", tmp / "units-packages.json")
    if versions:
        (tmp / "units-versions.json").write_text(json.dumps(versions))
        cmd += ["--versions", tmp / "units-versions.json"]
    if cfg.units_files == "preprocessor":  # the files the preprocessor recorded while indexing
        cmd += ["--selection", cfg.selection_dir]
    if cfg.unit_kinds:
        cmd += ["--kinds", ",".join(cfg.unit_kinds)]
    ok = run_ok(cfg, cmd, "units", "Unit extraction failed for %s: %s", ", ".join(pkgs[:5]))
    if ok is None:
        return False
    if cfg.minify_units:  # exactly these were just written: minify them again
        minify(cfg, [fs_name(p) for p in pkgs], bundles=False, force=True, tmp=tmp)
    return ok


def minify(cfg: Config, names: list[str] | None = None, bundles: bool = False, force: bool = False,
           tmp: Path | None = None) -> bool:
    """Minified copies (minify_units.mjs, Aletheia's swc settings) of the package units, or of the bundle units.
    names: package fs names / bundle ids (None = all); existing outputs are skipped unless force."""
    src, dst = (cfg.bundle_units_dir, cfg.bundle_units_min_dir) if bundles else (cfg.units_dir, cfg.units_min_dir)
    if not src.exists() or names == []:
        return True
    cmd = node("minify_units.mjs", "--dir", src, dst, stack=False)
    if names is not None:
        tmp = tmp or cfg.tmp_dir
        tmp.mkdir(parents=True, exist_ok=True)
        nf = tmp / f"minify-{'bundles' if bundles else 'packages'}-{os.getpid()}-{threading.get_ident()}.json"
        nf.write_text(json.dumps(names))
        cmd += ["--only", nf]
    if force:
        cmd.append("--force")
    return bool(run_ok(cfg, cmd, "minify-units", "Minifying units failed (%s): %s", ", ".join((names or ["all"])[:5])))


def extract_bundles(cfg: Config, bids: list[str] | None = None) -> bool:
    """Units of the bundles (all, or `bids`) with their originals from the source map, then their minified copies."""
    cmd = node("extract_bundle_units.mjs", "--bundles", cfg.bundles_dir, "--out", cfg.bundle_units_dir, "--units", cfg.units_dir)
    if bids:
        cmd += ["--ids", ",".join(bids)]
    ok = run_ok(cfg, cmd, "bundle-units", "Bundle unit extraction failed: %s")
    if ok is None:
        return False
    if cfg.minify_units:
        minify(cfg, bids, bundles=True, force=True)
    return ok


def _missing_pkg(line: str) -> str:
    """The package of a missing.txt line ("pkg@version reason" or "pkg reason"; pkg may be "@scope/name")."""
    tok = line.split(" ")[0]
    return tok.rsplit("@", 1)[0] if "@" in tok[1:] else tok


def backfill(cfg: Config, packages: list[str] | None = None, force: bool = False, batch: int = 4, parallel: int = 3,
             mirror: Path | None = None, mode: str = "download", dl_opts: dict | None = None):
    """Units of the indexed packages that have none yet (all with force), for the versions in the index, in batches.
    dl_opts: options of Downloader / Downloader.run (workers, passes, repair, retry_all, refresh_meta).
    Returns the packages that still have no units."""
    if mode not in UNITS_MODES:
        raise ValueError(f"units mode must be one of {UNITS_MODES}, not {mode!r}")
    from download__archive import Downloader
    dl_opts = dict(dl_opts or {})
    run_opts = {k: dl_opts.pop(k) for k in ("repair", "retry_all", "refresh_meta") if k in dl_opts}
    man = read_json(cfg.index_dir / "_manifest.json", {"packages": {}}).get("packages", {})
    todo = [p for p in (packages or sorted(man)) if p in man and man[p].get("versions")]
    if not force:
        todo = [p for p in todo if not units_file(cfg, p).exists()]
    log.info("Units backfill (%s): %d package(s) to extract (%d indexed)", "mirror" if mirror else mode, len(todo), len(man))
    cfg.units_dir.mkdir(parents=True, exist_ok=True)
    if mirror is None and mode == "download" and todo:  # download everything first, keep it, extract from it
        dl = Downloader(cfg.download_root, registry=cfg.npm_registry, log=log.info, **dl_opts)
        rep = dl.run({p: sorted(man[p]["versions"]) for p in todo}, **run_opts)
        log.info("Units: download done, %d version(s) NOT downloaded (%s); extracting from %s",
                 rep["totals"]["missing"], dl.root / "missing.txt", dl.mirror)
        mirror = dl.mirror
    done, t0 = [0], time.time()
    stream_dir, stream_lock = cfg.work / "download-stream", threading.Lock()

    def stream(work: Path, pkgs: list[str], want: dict):
        """download.py into a temporary folder, extract; record what could not be downloaded"""
        dl = Downloader(work / "dl", registry=cfg.npm_registry, log=log.info, **dl_opts)
        rep = dl.run(want, **{k: v for k, v in run_opts.items() if k != "repair"})
        extract(cfg, dl.mirror, pkgs, want, tmp=work)
        with stream_lock:
            stream_dir.mkdir(parents=True, exist_ok=True)
            missing = stream_dir / "missing.txt"
            old = missing.read_text() if missing.exists() else ""
            keep = [x for x in old.splitlines() if _missing_pkg(x) not in pkgs]  # this batch's lines are replaced
            missing.write_text("".join(x + "\n" for x in keep) + (dl.root / "missing.txt").read_text())
            for p in pkgs:
                (stream_dir / f"{fs_name(p)}.report.json").write_text(json.dumps(rep["packages"].get(p), indent=1))

    def original(work: Path, pkgs: list[str], want: dict):
        """Aletheia's own version fetcher and npm mirror (only *.js / *.json), then extract"""
        mdir = work / "mirror"
        clear_dir(mdir)
        env = base_env(cfg)
        (work / "pkgs.json").write_text(json.dumps(pkgs))
        run([sys.executable, PY_DIR / "run_with_registry.py", "local_version_fetcher.py", work / "pkgs.json"],
            cwd=ORIG_SCRIPTS, env=env, check=False, name="units-versions")
        gz = work / "npm-versions.json.gz"  # written by the fetcher next to pkgs.json
        if not gz.exists():
            log.warning("Units: no version list for %s", ", ".join(pkgs))
            return
        keep = {p: set(v) for p, v in want.items()}
        with gzip.open(gz) as f:  # keep only the indexed versions
            libs = {p: [m for m in metas if m["version"] in keep.get(p, ())] for p, metas in json.load(f).items()}
        with gzip.open(gz, "wb") as f:
            f.write(json.dumps(libs).encode())
        run([sys.executable, "npm_mirror.py", gz], cwd=ORIG_SCRIPTS, env=dict(env, NPM_DIR=str(mdir)),
            check=False, name="units-mirror")
        extract(cfg, mdir, pkgs, want, tmp=work)

    def one(i_batch):
        i, pkgs = i_batch
        work = cfg.tmp_dir / f"units-{i}"
        want = {p: sorted(man[p]["versions"]) for p in pkgs}
        clear_dir(work)
        try:
            if mirror is not None:
                extract(cfg, mirror, pkgs, want, tmp=work)
            elif mode == "stream":
                stream(work, pkgs, want)
            else:
                original(work, pkgs, want)
        finally:
            shutil.rmtree(work, ignore_errors=True)
            done[0] += len(pkgs)
            label = "Units" if mirror is not None else "Units (stream)" if mode == "stream" else "Units backfill"
            log.info("%s: %d/%d packages (%.0f min)", label, done[0], len(todo), (time.time() - t0) / 60)

    with ThreadPoolExecutor(max_workers=max(1, parallel)) as ex:
        list(ex.map(one, enumerate([todo[i:i + batch] for i in range(0, len(todo), batch)])))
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
