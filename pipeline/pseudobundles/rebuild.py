"""Rebuild and save the pseudo-bundles behind a project's index, one package at a time (stream mode).

The pipeline indexes a package by (1) extracting the *.js / *.json files of every version from npm
(original npm_mirror.py), (2) turning each version into a pseudo-bundle with the ORIGINAL
aletheia-preprocessor.mjs, and (3) fingerprinting that with dolospy. Only the fingerprints are kept.

This tool is separate from that run. For every package version listed in work/index/_manifest.json it
downloads the tarball again, extracts the same files with the same filter as npm_mirror.py, asks its OWN
instance of the original preprocessor (on another port) for the pseudo-bundle, and saves it gzipped:

    <work>/pseudobundles/<package, '/' -> '+'>/<version>.js.gz

Sources are deleted right after each version. Already-saved versions are skipped, so it can be stopped
and restarted at any time (touch <work>/pseudobundles/STOP to stop after the current package).
With --follow-pid it keeps checking the manifest for newly indexed packages until that process has exited.

Usage:
    python pipeline/pseudobundles/rebuild.py --project top-50 [--follow-pid PID]
"""
from __future__ import annotations

import argparse
import datetime
import gzip
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from aletheia_pipeline import projects as P  # noqa: E402
from aletheia_pipeline.config import JS_DIR, load_config  # noqa: E402
from aletheia_pipeline.util import base_env, fs_name, port_open  # noqa: E402

_print_lock = threading.Lock()


def log(msg: str):
    with _print_lock:
        print(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}", flush=True)


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


# ----------------------------------------------------------------------------- preprocessor
class OwnPreprocessor:
    """Our own instance of the ORIGINAL preprocessor, via the same launcher and settings the pipeline uses."""

    def __init__(self, cfg, staging: Path, port: int, load: float, logfile: Path):
        self.cfg, self.staging, self.port, self.load, self.logfile = cfg, staging, port, load, logfile
        self.proc = None

    def start(self):
        if port_open(self.port):
            raise RuntimeError(f"Port {self.port} is already in use; pass --port")
        env = base_env(self.cfg)
        env.update({
            "NPM_DIR": str(self.staging),
            "INDEX_DIR": str(self.staging),  # required by the original; nothing is written there
            "PORT": str(self.port),
            "LOAD": str(self.load),
            "ALETHEIA_DEFINE_WRAPJSON": "1" if self.cfg.define_wrapjson else "0",
            "NODE_OPTIONS": f"--import {JS_DIR / 'alias-hook.mjs'} --max-old-space-size=8000 "
                            + env.get("NODE_OPTIONS", ""),
        })
        self._logf = open(self.logfile, "a")
        self.proc = subprocess.Popen(["node", str(JS_DIR / "run-preprocessor.mjs")], env=env, stdout=self._logf,
                                     stderr=subprocess.STDOUT, start_new_session=True)
        for _ in range(240):
            if port_open(self.port):
                log(f"preprocessor listening on port {self.port} (LOAD={self.load})")
                return
            if self.proc.poll() is not None:
                raise RuntimeError(f"preprocessor exited; see {self.logfile}")
            time.sleep(0.5)
        raise RuntimeError("preprocessor did not start in time")

    def stop(self):
        if self.proc and self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, 15)
                self.proc.wait(10)
            except Exception:  # noqa: BLE001
                try:
                    os.killpg(self.proc.pid, 9)
                except Exception:  # noqa: BLE001
                    pass
        self.proc = None

    def pseudo_bundle(self, fs_pkg: str, version: str) -> str:
        r = requests.get(f"http://localhost:{self.port}/preprocess", params={"pkg": fs_pkg, "version": version},
                         timeout=1800)
        if r.status_code != 200:
            raise RuntimeError(f"preprocessor HTTP {r.status_code}: {r.text[:200]}")
        return json.loads(r.content)  # the original returns JSON.stringify(content)


# ----------------------------------------------------------------------------- npm
def http_get(url: str, *, timeout=120, tries=8) -> requests.Response:
    delay = 5
    for attempt in range(tries):
        try:
            r = requests.get(url, timeout=timeout)
            if r.status_code == 429 or r.status_code >= 500:
                raise requests.HTTPError(f"HTTP {r.status_code}")
            return r
        except requests.RequestException as e:
            if attempt == tries - 1:
                raise
            wait = delay * (2 ** attempt)
            log(f"  retry {url.rsplit('/', 1)[-1]} in {min(wait, 300)}s ({e})")
            time.sleep(min(wait, 300))
    raise RuntimeError("unreachable")


def extract_like_npm_mirror(tgz: bytes, dest: Path):
    """Same selection and layout as the original npm_mirror.write_tarball_to_disk."""
    with tarfile.open(fileobj=io.BytesIO(tgz), mode="r:gz") as tf:
        for ti in tf.getmembers():
            if ti.isfile() and (ti.name[-2:] == "js" or ti.name[-4:] == "json"):
                reldir = os.path.dirname(ti.name[8:])  # strip "package/"
                filename = ti.name.rsplit("/", 2)[-1]
                fulldir = dest / reldir
                # never write outside dest (defensive; the original does not check)
                if not str(fulldir.resolve()).startswith(str(dest.resolve())):
                    continue
                fulldir.mkdir(parents=True, exist_ok=True)
                (fulldir / filename).write_bytes(tf.extractfile(ti).read())


# ----------------------------------------------------------------------------- main loop
class Rebuilder:
    def __init__(self, args):
        self.cfg = P.project_config(args.project) if args.project else load_config(args.config)
        self.work = Path(self.cfg.work)
        self.out = self.work / "pseudobundles"
        self.staging = self.out / "_staging"
        self.out.mkdir(exist_ok=True)
        shutil.rmtree(self.staging, ignore_errors=True)
        self.staging.mkdir()
        self.progress = self.out / "_progress.jsonl"
        self.status_file = self.out / "_status.json"
        self.args = args
        self.registry = self.cfg.npm_registry.rstrip("/")
        self.pre = OwnPreprocessor(self.cfg, self.staging, args.port, args.load, self.out / "_preprocessor.log")
        self.totals = {"packages_done": 0, "versions_saved": 0, "versions_failed": 0, "bytes": 0}

    def manifest(self) -> dict:
        with open(self.work / "index" / "_manifest.json") as f:
            return json.load(f)["packages"]

    def todo(self, man: dict) -> list[tuple[str, list[str]]]:
        out = []
        for pkg in sorted(man):
            d = self.out / fs_name(pkg)
            missing = [v for v in man[pkg].get("versions", []) if not (d / f"{v}.js.gz").exists()]
            if missing and pkg not in self.failed_pkgs:
                out.append((pkg, missing))
        return out

    def status(self, **kw):
        s = {"updated": now(), **self.totals, **kw}
        self.status_file.write_text(json.dumps(s, indent=1))

    def one_version(self, pkg: str, fs_pkg: str, version: str, tarball: str) -> tuple[str, int, str | None]:
        vdir = self.staging / f"{fs_pkg}@{version}"
        try:
            r = http_get(tarball)
            if r.status_code >= 300:
                return version, 0, f"download HTTP {r.status_code}"
            extract_like_npm_mirror(r.content, vdir)
            code = self.pre.pseudo_bundle(fs_pkg, version)
            data = gzip.compress(code.encode(), mtime=0)
            dest = self.out / fs_pkg / f"{version}.js.gz"
            tmp = dest.with_suffix(".gz.part")
            tmp.write_bytes(data)
            tmp.replace(dest)
            return version, len(data), None
        except Exception as e:  # noqa: BLE001
            return version, 0, f"{type(e).__name__}: {e}"[:300]
        finally:
            shutil.rmtree(vdir, ignore_errors=True)

    def one_package(self, pkg: str, versions: list[str]):
        t0 = time.time()
        fs_pkg = fs_name(pkg)
        (self.out / fs_pkg).mkdir(exist_ok=True)
        rec = {"package": pkg, "requested": len(versions), "started": now()}
        try:
            meta = http_get(f"{self.registry}/{pkg.replace('/', '%2f')}").json()
            vmeta = meta.get("versions", {})
        except Exception as e:  # noqa: BLE001
            rec.update(saved=0, failed={"*": f"packument: {e}"[:300]}, seconds=round(time.time() - t0, 1))
            self.failed_pkgs.add(pkg)
            return rec
        failed, saved, nbytes = {}, 0, 0
        jobs = []
        for v in versions:
            tb = (vmeta.get(v) or {}).get("dist", {}).get("tarball")
            if not tb:
                failed[v] = "version not on npm"
            else:
                jobs.append((v, tb))
        with ThreadPoolExecutor(self.args.parallel) as ex:
            for i, (v, size, err) in enumerate(ex.map(lambda j: self.one_version(pkg, fs_pkg, *j), jobs), 1):
                if err:
                    failed[v] = err
                else:
                    saved += 1
                    nbytes += size
                if i % 25 == 0:
                    self.status(current=pkg, current_progress=f"{i}/{len(jobs)}")
        rec.update(saved=saved, failed=failed, bytes=nbytes, seconds=round(time.time() - t0, 1), finished=now())
        if failed:
            self.failed_pkgs.add(pkg)  # do not retry in this session; a later run retries them
        return rec

    def follow_alive(self) -> bool:
        if not self.args.follow_pid:
            return False
        try:
            os.kill(self.args.follow_pid, 0)
            return True
        except OSError:
            return False

    def run(self):
        self.failed_pkgs: set[str] = set()
        (self.out / "STOP").unlink(missing_ok=True)
        self.pre.start()
        try:
            while True:
                todo = self.todo(self.manifest())
                if todo:
                    n_versions = sum(len(v) for _, v in todo)
                    log(f"{len(todo)} package(s) / {n_versions} version(s) to save")
                for pkg, versions in todo:
                    if (self.out / "STOP").exists():
                        log("STOP file found; stopping")
                        self.status(state="stopped", current=None)
                        return
                    self.status(state="running", current=pkg, current_progress=f"0/{len(versions)}")
                    rec = self.one_package(pkg, versions)
                    with open(self.progress, "a") as f:
                        f.write(json.dumps(rec) + "\n")
                    self.totals["packages_done"] += 1
                    self.totals["versions_saved"] += rec["saved"]
                    self.totals["versions_failed"] += len(rec["failed"])
                    self.totals["bytes"] += rec.get("bytes", 0)
                    log(f"{pkg}: saved {rec['saved']}/{rec['requested']}"
                        + (f", {len(rec['failed'])} failed" if rec["failed"] else "")
                        + f", {rec.get('bytes', 0) / 1e6:.1f} MB, {rec['seconds']}s")
                if self.follow_alive():
                    self.status(state="waiting for newly indexed packages", current=None)
                    time.sleep(60)
                    continue
                if self.todo(self.manifest()):
                    continue  # the followed run indexed more just before exiting
                break
            self.status(state="finished", current=None)
            log(f"finished: {self.totals}")
        finally:
            self.pre.stop()
            shutil.rmtree(self.staging, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", help="project slug (projects/<slug>)")
    ap.add_argument("--config", help="or: a pipeline config file")
    ap.add_argument("--port", type=int, default=55556, help="port for our own preprocessor (default 55556)")
    ap.add_argument("--load", type=float, default=0.17,
                    help="preprocessor workers per CPU core (default 0.17 = 2 of 12; the main run uses the rest)")
    ap.add_argument("--parallel", type=int, default=4, help="versions downloaded/processed at once (default 4)")
    ap.add_argument("--follow-pid", type=int, help="keep picking up newly indexed packages while this pid runs")
    args = ap.parse_args()
    if not (args.project or args.config):
        ap.error("give --project or --config")
    Rebuilder(args).run()


if __name__ == "__main__":
    main()
