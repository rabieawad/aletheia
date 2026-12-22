"""Extension: complete Aletheia's fingerprint index with the versions it lacks.

The index (<work>/index/<pkg>.index.json) was built from what the original npm_mirror.py downloaded, which skips
versions silently on any error, so some packages miss versions. The resumable downloader (download.py) has every
version in <work>/download/mirror. This module fingerprints ONLY the versions an index file lacks, with the ORIGINAL
preprocessor (aletheia-preprocessor.mjs, pseudo-bundle + swc minify) and the ORIGINAL dolospy Index (k, w as the
index), and merges them into a COPY of the index:

    <out>/<pkg>.index.json   = old fingerprints unchanged + the new versions; ids renumbered in version order,
                               as the original preindexer numbers them (it adds the versions sorted)
    <out>/_manifest.json     = versions, unavailable (in the mirror but the preprocessor failed), built_at, completed_at

Old versions are not fingerprinted again, so their fingerprints stay byte-identical (the file selection is not
deterministic for packages with nested package.json, see the README). The original index is never changed.

Resumable: what to do is always "mirror versions - versions in <out>", so a rerun continues where it stopped.
Packages are done in batches; each batch's files are merged and written (atomically) before the next one.
"""
from __future__ import annotations

import ctypes
import datetime
import gc
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .config import JS_DIR, Config
from .util import base_env, clear_dir, fs_name, log, port_open, read_json, write_json

PLAIN_VERSION_RE = re.compile(r"^[0-9]+(\.[0-9]+)*$")  # plain x.y.z, as local_version_fetcher.py


def vkey(v: str):
    return tuple(int(x) for x in v.split("."))


def mirror_versions(mirror: Path) -> dict[str, list[str]]:
    """package (fs name, '/' as '+') -> plain versions with a folder in the mirror."""
    out: dict[str, list[str]] = {}
    for d in os.scandir(mirror):
        if not d.is_dir() or d.name.startswith("."):
            continue
        name, _, ver = d.name.rpartition("@")
        if name and PLAIN_VERSION_RE.match(ver):
            out.setdefault(name, []).append(ver)
    return out


def index_versions(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [n for n, _ in read_json(path, {}).get("identifiers", [])]


def merge_index(old: dict | None, new: dict) -> dict:
    """Merge two dolospy index serializations (same k, w). Versions in both keep the OLD fingerprints.
    Ids are renumbered 0..n-1 in version order."""
    if old and (old["k"], old["w"]) != (new["k"], new["w"]):
        raise ValueError(f"k/w differ: {old['k']},{old['w']} vs {new['k']},{new['w']}")
    old = old or {"k": new["k"], "w": new["w"], "index": [], "identifiers": []}
    old_names = {i: n for n, i in old["identifiers"]}
    have = set(old_names.values())
    new_names = {i: n for n, i in new["identifiers"] if n not in have}
    names = sorted(set(old_names.values()) | set(new_names.values()), key=vkey)
    nid = {n: i for i, n in enumerate(names)}
    groups: dict[int, set[int]] = {}
    order: list[int] = []
    for src, nm in ((old, old_names), (new, new_names)):
        for h, ids in src["index"]:
            ids = [nid[nm[i]] for i in ids if i in nm]
            if not ids:
                continue
            if h not in groups:
                groups[h] = set()
                order.append(h)
            groups[h].update(ids)
    return {"k": old["k"], "w": old["w"], "index": [[h, sorted(groups[h])] for h in order],
            "identifiers": [[n, nid[n]] for n in names]}


def _release_memory():
    """Free unreferenced objects and give the freed heap back to the OS (glibc keeps it otherwise)."""
    gc.collect()
    try:
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except OSError:
        pass


def _write_atomic(path: Path, data: dict):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, separators=(",", ":")))
    os.replace(tmp, path)


class _Preprocessor:
    """The ORIGINAL aletheia-preprocessor.mjs (through detection-methods/aletheia/run-aletheia/helpers/run-preprocessor.mjs), reading the mirror."""

    def __init__(self, cfg: Config, mirror: Path, pseudo_dir: Path | None, port: int):
        self.cfg, self.mirror, self.pseudo_dir, self.port = cfg, mirror, pseudo_dir, port
        self.proc = self.logf = None

    def __enter__(self):
        if port_open(self.port):
            raise RuntimeError(f"port {self.port} is in use (another preprocessor?); pass --port")
        env = base_env(self.cfg)
        env.update({"NPM_DIR": str(self.mirror), "INDEX_DIR": str(self.cfg.tmp_dir), "PORT": str(self.port),
                    "LOAD": str(self.cfg.preprocessor_load),
                    "ALETHEIA_DEFINE_WRAPJSON": "1" if self.cfg.define_wrapjson else "0",
                    "ALETHEIA_PSEUDOBUNDLE_DIR": str(self.pseudo_dir) if self.pseudo_dir else "",
                    "NODE_OPTIONS": f"--import {JS_DIR / 'alias-hook.mjs'} --max-old-space-size=16000 "
                                    + env.get("NODE_OPTIONS", "")})
        self.logf = open(self.cfg.logs_dir / "reindex-preprocessor.log", "a")
        self.proc = subprocess.Popen(["node", JS_DIR / "run-preprocessor.mjs"], env=env, stdout=self.logf,
                                     stderr=subprocess.STDOUT, start_new_session=True)
        for _ in range(240):
            if port_open(self.port):
                return self
            if self.proc.poll() is not None:
                raise RuntimeError("preprocessor exited; see logs/reindex-preprocessor.log")
            time.sleep(0.5)
        raise RuntimeError("preprocessor did not start")

    def __exit__(self, *exc):
        if self.proc and self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, 15)
                self.proc.wait(10)
            except Exception:
                try:
                    os.killpg(self.proc.pid, 9)
                except Exception:
                    pass
        if self.logf:
            self.logf.close()


def complete_index(cfg: Config, mirror: Path, out: Path, packages: list[str] | None = None, batch: int = 8,
                   port: int | None = None, pseudo_dir: Path | None = None, dry_run: bool = False,
                   chunk: int = 0) -> dict:
    """Add every mirror version missing from the index to a copy of it in `out`. Returns a summary.
    chunk > 0: at most `chunk` versions of a package per dolospy run. dolospy fingerprints every version on its own
    (Index.addToGroup) and filters nothing across versions, so the merged parts equal one run over all of them;
    this only bounds the memory of the preindexer (it holds a package's whole index and its serialization)."""
    src = cfg.index_dir
    if not out.exists():
        log.info("copying the index %s -> %s", src, out)
        shutil.copytree(src, out)
    man = read_json(out / "_manifest.json", {"k": cfg.k, "w": cfg.w, "packages": {}})
    if (man.get("k"), man.get("w")) != (cfg.k, cfg.w):
        raise RuntimeError(f"index has k={man.get('k')} w={man.get('w')}, config k={cfg.k} w={cfg.w}")
    mv = mirror_versions(mirror)
    fs_to_pkg = {fs_name(p): p for p in man["packages"]}
    wanted = [fs_name(p) for p in packages] if packages else sorted(mv)
    todo: dict[str, list[str]] = {}
    for fs in wanted:
        have = set(index_versions(out / f"{fs}.index.json"))
        pkg = fs_to_pkg.get(fs, fs.replace("+", "/", 1) if fs.startswith("@") else fs)
        entry = man["packages"].get(pkg) or {}
        if entry.get("excluded"):   # taken out of the database on purpose: never fingerprinted again
            continue
        skip = set(entry.get("unavailable_mirror", []))  # failed before: not again
        new = sorted((v for v in mv.get(fs, []) if v not in have and v not in skip), key=vkey)
        if new:
            todo[fs] = new
    n = sum(len(v) for v in todo.values())
    log.info("index completion: %d versions of %d packages to fingerprint", n, len(todo))
    if dry_run or not todo:
        return {"packages": len(todo), "versions": n, "todo": todo}

    work = cfg.tmp_dir / "reindex"
    port = port or cfg.preprocessor_port + 7
    done_v = failed_v = 0
    t0 = time.time()
    items = sorted(todo.items(), key=lambda x: len(x[1]))
    if chunk > 0:
        items = [(fs, vers[i:i + chunk]) for fs, vers in items for i in range(0, len(vers), chunk)]
    with _Preprocessor(cfg, mirror, pseudo_dir, port):
        for b0 in range(0, len(items), batch):
            group = items[b0:b0 + batch]
            npm, idx = work / "npm", work / "index"
            clear_dir(npm)
            clear_dir(idx)
            for fs, vers in group:   # dolospy only reads the names of these folders; the files come from the mirror
                for v in vers:
                    (npm / f"{fs}@{v}").mkdir()
            env = dict(base_env(cfg), NPM_DIR=str(npm), INDEX_DIR=str(idx))
            cp = subprocess.run([sys.executable, "-m", "dolospy", "preindexer", "--preprocessor-url",
                                 f"http://localhost:{port}/preprocess", "--worker", str(cfg.n_workers),
                                 "-k", str(cfg.k), "-w", str(cfg.w), "--log-level", "INFO"],
                                cwd=work, env=env, capture_output=True, text=True)
            if cp.returncode != 0 and "StatisticsError" not in (cp.stdout + cp.stderr):
                # the original preindexer crashes in its final stdev() with one package, after writing the files
                (cfg.logs_dir / "reindex-dolospy.log").write_text(cp.stdout + cp.stderr)
                raise RuntimeError("dolospy preindexer failed; see logs/reindex-dolospy.log")
            now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
            for fs, vers in group:
                part = idx / f"{fs}.index.json"
                if not part.exists():
                    raise RuntimeError(f"dolospy wrote no index for {fs}")
                new = json.loads(part.read_text())
                got = {n for n, _ in new["identifiers"]}
                target = out / f"{fs}.index.json"
                old = json.loads(target.read_text()) if target.exists() else None
                merged = merge_index(old, new)
                _write_atomic(target, merged)
                pkg = fs_to_pkg.get(fs, fs.replace("+", "/", 1) if fs.startswith("@") else fs)
                e = man["packages"].setdefault(pkg, {})
                failed = sorted(set(vers) - got, key=vkey)
                e.update({"versions": [n for n, _ in merged["identifiers"]], "file": target.name,
                          "built_at": e.get("built_at", now), "completed_at": now,
                          "added_from_mirror": sorted(set(e.get("added_from_mirror", [])) | got, key=vkey),
                          "unavailable_mirror": sorted(set(e.get("unavailable_mirror", [])) | set(failed), key=vkey),
                          "unavailable": sorted(set(e.get("unavailable", [])) - got, key=vkey)})
                del old, new, merged   # a big package's index is GBs in Python: free it before the next dolospy run
                _release_memory()
                done_v += len(got)
                failed_v += len(failed)
                if failed:
                    log.warning("%s: preprocessor failed for %s", pkg, " ".join(failed))
            write_json(out / "_manifest.json", man)
            log.info("index completion: %d/%d runs, %d versions added, %d failed (%.0f min)",
                     min(b0 + batch, len(items)), len(items), done_v, failed_v, (time.time() - t0) / 60)
    shutil.rmtree(work, ignore_errors=True)
    return {"packages": len(todo), "versions": n, "added": done_v, "failed": failed_v}
