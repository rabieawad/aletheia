"""Index: Aletheia's fingerprint index of every version of a package, built by the ORIGINAL code.

    local_version_fetcher.py (version list) -> npm_mirror.py (download; or mirror_dir: already downloaded versions)
    -> aletheia-preprocessor.mjs (file selection, pseudo-bundle, swc) -> dolospy preindexer (k, w)
    -> <work>/index/<pkg>.index.json  (+ _manifest.json: which versions are in it)

Run it with detection-methods/aletheia/run-aletheia/index-builders/index_top50.py. Everything under <work>/tmp is scratch and is deleted.
"""
from __future__ import annotations

import csv
import datetime
import gzip
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .config import JS_DIR, ORIG_SCRIPTS, PY_DIR, Config
from .detect import compartments, packages_in_bundle, truth_pairs
from .util import base_env, clear_dir, fs_name, is_plain_version, log, port_open, read_json, run, write_json

class Preprocessor:
    """The ORIGINAL aletheia-preprocessor.mjs server, started through detection-methods/aletheia/run-aletheia/helpers/run-preprocessor.mjs."""

    def __init__(self, cfg: Config):
        self.cfg = cfg
        self.proc = None
        self.logf = None

    def start(self):
        if self.proc and self.proc.poll() is None:
            return
        port = self.cfg.preprocessor_port
        if port_open(port):
            raise RuntimeError(f"Port {port} already in use; set preprocessor_port in the config")
        env = base_env(self.cfg)
        env.update({
            "NPM_DIR": str(self.cfg.staging_dir),
            "INDEX_DIR": str(self.cfg.index_dir),
            "PORT": str(port),
            "LOAD": str(self.cfg.preprocessor_load),
            "ALETHEIA_DEFINE_WRAPJSON": "1" if self.cfg.define_wrapjson else "0",
            "ALETHEIA_PSEUDOBUNDLE_DIR": str(self.cfg.pseudobundles_dir) if self.cfg.save_pseudobundles else "",
            # (extension) record each pseudo-bundle's files (js/file-selector-capture.mjs)
            "ALETHEIA_SELECTION_DIR": str(self.cfg.selection_dir) if self.cfg.record_file_selection else "",
            "NODE_OPTIONS": f"--import {JS_DIR / 'alias-hook.mjs'} --max-old-space-size=16000 "
                            + env.get("NODE_OPTIONS", ""),
        })
        self.logf = open(self.cfg.logs_dir / "preprocessor.log", "a")
        self.proc = subprocess.Popen(["node", JS_DIR / "run-preprocessor.mjs"], env=env, stdout=self.logf,
                                     stderr=subprocess.STDOUT, start_new_session=True)
        for _ in range(240):
            if port_open(port):
                log.info("Preprocessor listening on port %d", port)
                return
            if self.proc.poll() is not None:
                raise RuntimeError("Preprocessor exited; see logs/preprocessor.log")
            time.sleep(0.5)
        raise RuntimeError("Preprocessor did not start in time")

    def stop(self):
        if self.proc and self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, 15)
                self.proc.wait(10)
            except Exception:
                try:
                    os.killpg(self.proc.pid, 9)
                except Exception:
                    pass
        self.proc = None
        if self.logf:
            self.logf.close()
            self.logf = None


def manifest_path(cfg: Config) -> Path:
    return cfg.index_dir / "_manifest.json"


def load_manifest(cfg: Config) -> dict:
    return read_json(manifest_path(cfg), {"k": cfg.k, "w": cfg.w, "packages": {}})


def missing_for_index(cfg: Config, req: dict[str, set]) -> list[str]:
    man = load_manifest(cfg)
    if man.get("k") != cfg.k or man.get("w") != cfg.w:
        raise RuntimeError(f"Index in {cfg.index_dir} was built with k={man.get('k')} w={man.get('w')}; "
                           f"config has k={cfg.k} w={cfg.w}. Use another work_dir.")
    todo = []
    for pkg, vers in req.items():
        entry = man["packages"].get(pkg)
        if entry is None:
            todo.append(pkg)
            continue
        known = set(entry.get("versions", [])) | set(entry.get("unavailable", []))
        if any(is_plain_version(v) and v not in known for v in vers):
            todo.append(pkg)
    return sorted(todo)


def index_requirements(meta: dict, comp_packages: list[str] | None = None) -> dict[str, set]:
    """{package: {versions needed}}. An empty set means any indexed version is fine."""
    req: dict[str, set] = {}
    for pkg, ver in truth_pairs(meta):
        req.setdefault(pkg, set()).add(ver)
    for pkg in packages_in_bundle(meta) + list(comp_packages or []):
        req.setdefault(pkg, set())
    return req


def bundle_requirements(cfg: Config) -> dict[str, set]:
    """{package: {versions needed}}: every package the bundles in bundles_path need: their ground truth, plus (if
    "compartments" is a mode) the packages Aletheia's compartment split finds in them. Used by both
    dataset-constructor/top-packages/download_versions.py and index-builders/index_top50.py --from-bundles,
    so the download and the index always cover the same packages."""
    from .config import bundle_dir
    req: dict[str, set] = {}
    for d in sorted(cfg.bundles_dir.iterdir()) if cfg.bundles_dir.exists() else []:
        if not (d / "bundle.js").exists():
            continue
        meta = read_json(bundle_dir(cfg, d.name) / "meta.json", {})
        comp_pkgs = list(compartments(cfg, d.name).get("packages", {})) if "compartments" in cfg.modes else []
        for pkg, vers in index_requirements(meta, comp_pkgs).items():
            req.setdefault(pkg, set()).update(vers)
    return req


def ensure_index(cfg: Config, req: dict[str, set], pre: Preprocessor) -> list[str]:
    """Index every package in `req` that is missing or lacks a needed version. Returns indexed packages."""
    todo = missing_for_index(cfg, req)
    if not todo:
        return []
    log.info("Indexing %d package(s): %s", len(todo), ", ".join(todo[:20]) + (" ..." if len(todo) > 20 else ""))
    reqdir = cfg.tmp_dir / "req"
    clear_dir(reqdir)
    clear_dir(cfg.staging_dir)
    env = base_env(cfg)
    try:
        # 1) original local_version_fetcher.py (all plain x.y.z versions per package)
        (reqdir / "pkgs.json").write_text(json.dumps(todo))
        run([sys.executable, PY_DIR / "run_with_registry.py", "local_version_fetcher.py", reqdir / "pkgs.json"],
            cwd=ORIG_SCRIPTS, env=env, name="local_version_fetcher")
        versions_gz = reqdir / "npm-versions.json.gz"
        if cfg.max_versions_per_package > 0:
            _limit_versions(versions_gz, req, cfg.max_versions_per_package)

        # 2) package files into NPM_DIR (staging)
        if cfg.mirror:
            # (extension) versions already downloaded (dataset-constructor/top-packages/download_versions.py): hard links into staging
            _stage_from_mirror(cfg, versions_gz)
        else:
            # original npm_mirror.py (extracts *.js / *.json of each version into NPM_DIR)
            env_m = dict(env, NPM_DIR=str(cfg.staging_dir))
            cp = run([sys.executable, "npm_mirror.py", versions_gz], cwd=ORIG_SCRIPTS, env=env_m, check=False,
                     name="npm_mirror", collect="Response code")
            # (extension) keep what had to be downloaded and what did not arrive; npm_mirror.py itself keeps no list
            record_original_download(cfg, versions_gz, cfg.staging_dir, cp.collected)

        # 3) original preprocessor server + 4) dolospy preindexer
        pre.start()
        env_i = dict(env, NPM_DIR=str(cfg.staging_dir), INDEX_DIR=str(cfg.index_dir))
        cp = run([sys.executable, "-m", "dolospy", "preindexer",
                  "--preprocessor-url", f"http://localhost:{cfg.preprocessor_port}/preprocess",
                  "--worker", cfg.n_workers, "-k", cfg.k, "-w", cfg.w, "--log-level", "INFO"],
                 cwd=cfg.tmp_dir, env=env_i, check=False, name="dolospy")
        if cp.returncode != 0 and "StatisticsError" not in cp.stdout:
            # The original preindexer crashes in its final stdev() when only one package was indexed,
            # after all index files were written. Anything else is a real error.
            raise RuntimeError("dolospy preindexer failed; see logs/aletheia.log")

        # 5) record what actually got indexed
        man = load_manifest(cfg)
        man["k"], man["w"] = cfg.k, cfg.w
        now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        for pkg in todo:
            idx = cfg.index_dir / f"{fs_name(pkg)}.index.json"
            versions = _index_versions(idx)
            missing = sorted(v for v in req.get(pkg, ()) if v not in versions)
            man["packages"][pkg] = {"versions": versions, "unavailable": missing, "built_at": now,
                                    "file": idx.name if idx.exists() else None}
            if missing:
                log.warning("%s: version(s) %s could not be indexed", pkg, ", ".join(missing))
        write_json(manifest_path(cfg), man)
        if cfg.record_file_selection:
            selection_report(cfg)

    finally:
        if not cfg.keep_mirror:
            clear_dir(cfg.staging_dir)  # with the "mirror" source these are only hard links
        clear_dir(reqdir)
    return todo


def _stage_from_mirror(cfg: Config, versions_gz: Path):
    """(extension) mirror_dir: hard-link each version folder that local_version_fetcher.py lists from the folder of
    already downloaded versions (dataset-constructor/top-packages/download_versions.py) into staging, so the preprocessor and dolospy see
    exactly these versions, as with npm_mirror.py. A listed version that is not in the folder is left out (as
    npm_mirror.py leaves out what it cannot download) and named in the log."""
    with gzip.open(versions_gz) as f:
        libs = json.load(f)
    linked, missing = 0, []
    for pkg, metas in libs.items():
        for v in sorted({m["version"] for m in metas}):
            src = cfg.mirror / f"{fs_name(pkg)}@{v}"
            if src.is_dir():
                shutil.copytree(src, cfg.staging_dir / src.name, copy_function=_link_or_copy)
                linked += 1
            else:
                missing.append(f"{pkg}@{v}")
    if missing:
        log.warning("%d version(s) are not in %s and are left out: %s", len(missing), cfg.mirror,
                    ", ".join(missing[:20]) + (" ..." if len(missing) > 20 else ""))
    log.info("Staging: %d version folder(s) from %s", linked, cfg.mirror)


ORIGINAL_RECORD_HELP = """\
Record of the ORIGINAL download mode (Aletheia's npm_mirror.py), written by the index tool; npm_mirror.py itself
keeps no list. Every indexing run adds to it:

  plan.json      {package: [versions]} every version local_version_fetcher.py listed for download (all runs)
  state.jsonl    one line per version per run: {"t", "package", "version", "status", "reason"}
  missing.txt    "package@version reason" for each version whose LATEST attempt did not arrive
  report.md/json totals per package and per reason (latest attempt of each version)

status "ok": the version folder exists in staging after npm_mirror.py. "missing" reasons:
  http_<code>          npm_mirror.py logged "Response code <code>, skipping <url>"
  not_downloaded       no folder and no logged reason: a network error or broken archive (npm_mirror.py
                       drops these without a message), or a tarball without any *.js / *.json file
npm_mirror.py does not retry; a later run retries a version only if that package is indexed again.
"""


def record_original_download(cfg: Config, versions_gz: Path, staging: Path, warnings: list[str]) -> dict:
    """(extension) After npm_mirror.py: compare the version list with the version folders that arrived and add the
    result to <work>/download-original (see ORIGINAL_RECORD_HELP)."""
    import re
    root = cfg.original_download_root
    root.mkdir(parents=True, exist_ok=True)
    with gzip.open(versions_gz) as f:
        libs = json.load(f)
    http = {}
    for line in warnings:
        m = re.search(r"Response code (\d+), skipping (\S+)", line)
        if m:
            http[m.group(2)] = f"http_{m.group(1)}"
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    plan = read_json(root / "plan.json", {}) or {}
    with open(root / "state.jsonl", "a") as st:
        for pkg, metas in libs.items():
            plan[pkg] = sorted(set(plan.get(pkg, [])) | {m["version"] for m in metas})
            for m in metas:
                folder = staging / f"{(m.get('name') or pkg).replace('/', '+')}@{m['version']}"
                ok = folder.is_dir()
                st.write(json.dumps({"t": now, "package": pkg, "version": m["version"],
                                     "status": "ok" if ok else "missing",
                                     "reason": None if ok else http.get(m.get("tarball"), "not_downloaded")}) + "\n")
    write_json(root / "plan.json", plan)
    (root / "README.txt").write_text(ORIGINAL_RECORD_HELP)
    rep = original_download_report(root)
    t = rep["totals"]
    if t["missing"]:
        log.warning("Original download: %d of %d version(s) did not arrive (%s)", t["missing"], t["wanted"],
                    root / "missing.txt")
    return rep


def original_download_report(root: Path) -> dict:
    """Rebuild missing.txt and report.md/json from state.jsonl (latest attempt per version)."""
    latest = {}
    if (root / "state.jsonl").exists():
        with open(root / "state.jsonl") as f:
            for line in f:
                if line.strip():
                    r = json.loads(line)
                    latest[(r["package"], r["version"])] = r
    plan = read_json(root / "plan.json", {}) or {}
    per_pkg, by_reason, missing = {}, {}, []
    for pkg, vers in sorted(plan.items()):
        d = per_pkg.setdefault(pkg, {"wanted": len(vers), "ok": 0, "missing": {}})
        for v in vers:
            r = latest.get((pkg, v))
            if r and r["status"] == "ok":
                d["ok"] += 1
            else:
                why = r["reason"] if r else "not_attempted"
                d["missing"].setdefault(why, []).append(v)
                by_reason[why] = by_reason.get(why, 0) + 1
                missing.append(f"{pkg}@{v} {why}")
    totals = {"packages": len(plan), "wanted": sum(d["wanted"] for d in per_pkg.values()),
              "ok": sum(d["ok"] for d in per_pkg.values()), "missing": len(missing)}
    rep = {"created": datetime.datetime.now().isoformat(timespec="seconds"), "mode": "original (npm_mirror.py)",
           "totals": totals, "missing_by_reason": by_reason,
           "packages_incomplete": sorted(p for p, d in per_pkg.items() if d["missing"]), "packages": per_pkg}
    (root / "missing.txt").write_text("".join(x + "\n" for x in missing))
    (root / "report.json").write_text(json.dumps(rep, indent=1))
    md = [f"# Download report, original mode (npm_mirror.py) ({rep['created']})", "",
          f"- packages: {totals['packages']}", f"- versions wanted: {totals['wanted']}",
          f"- downloaded: {totals['ok']}", f"- **NOT downloaded: {totals['missing']}** (list: `missing.txt`)", ""]
    if by_reason:
        md += ["| reason | versions |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(by_reason.items())] + [""]
        md += ["## Not downloaded, per package", "", "| package | wanted | downloaded | missing (reason: versions) |",
               "|---|---|---|---|"]
        for p in rep["packages_incomplete"]:
            d = per_pkg[p]
            miss = "; ".join(f"{k}: {', '.join(v[:10])}{' ...' if len(v) > 10 else ''} ({len(v)})"
                             for k, v in d["missing"].items())
            md.append(f"| {p} | {d['wanted']} | {d['ok']} | {miss} |")
        md.append("")
    md.append("`not_downloaded`: npm_mirror.py gives no reason (network error, broken archive, or no *.js / *.json "
              "files). npm_mirror.py does not retry. See README.txt.")
    (root / "report.md").write_text("\n".join(md) + "\n")
    return rep


def selection_report(cfg: Config) -> dict:
    """(extension) Summarise work/selected-files (js/file-selector-capture.mjs, js/bun-serve-capture.mjs) against the
    index manifest: which versions were selected and indexed, which crashed in fileSelector(), which failed later in
    the preprocessor. Writes selected-files/failures.csv (one line per failed version) and selected-files/report.md,
    for a later variation of the file selector to retry exactly those versions."""
    root = cfg.selection_dir
    if not root.is_dir():
        return {}
    man = load_manifest(cfg).get("packages", {})
    indexed = {(p, v) for p, e in man.items() for v in e.get("versions", [])}
    fails, fallback, selected = [], 0, 0
    for f in sorted(root.glob("*/*.json")):
        if ".replaced-" in f.name:
            continue
        try:
            r = json.loads(f.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        if f.name.endswith(".error.json"):
            first = (r.get("error") or "").strip().splitlines()[:1]
            fails.append([r.get("package"), r.get("version"), r.get("stage"), r.get("status", ""),
                          first[0][:300] if first else "", r.get("at")])
        else:
            selected += 1
            fallback += bool(r.get("fallback"))
    by_stage, by_error = {}, {}
    for row in fails:
        by_stage[row[2]] = by_stage.get(row[2], 0) + 1
        by_error[row[4]] = by_error.get(row[4], 0) + 1
    with open(root / "failures.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["package", "version", "stage", "http_status", "error", "at"])
        w.writerows(sorted(fails, key=lambda r: (str(r[0]), str(r[1]))))
    rep = {"selected": selected, "fallback": fallback, "indexed": len(indexed), "failed": len(fails),
           "failed_by_stage": by_stage}
    md = [f"# File selection report ({datetime.datetime.now().isoformat(timespec='seconds')})", "",
          "Written by the index tool from the records of js/file-selector-capture.mjs (one JSON per version) and",
          "js/bun-serve-capture.mjs (failed /preprocess requests). Aletheia's code is unchanged.", "",
          f"- versions with a recorded selection: {selected} (of which Aletheia's fallback rule: {fallback})",
          f"- versions in the index: {len(indexed)}",
          f"- **versions that could not be indexed: {len(fails)}** (list: `failures.csv`)", ""]
    if fails:
        md += ["| stage | versions |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(by_stage.items())] + [""]
        md += ["| error (first line) | versions |", "|---|---|"]
        md += [f"| {k.replace('|', '/')} | {v} |" for k, v in sorted(by_error.items(), key=lambda x: -x[1])[:30]] + [""]
    md += ["stage `fileSelector`: Aletheia's fileSelector() threw (stack in `<pkg>/<version>.error.json`).",
           "stage `preprocess`: the files were selected, but building the pseudo-bundle failed (e.g. a selected file",
           "that does not exist, a parse error in rewriteImports); the selection is in `<pkg>/<version>.json`.",
           "A record replaced by a later run is kept as `*.replaced-<time>.json`."]
    (root / "report.md").write_text("\n".join(md) + "\n")
    if fails:
        log.warning("File selection: %d version(s) could not be indexed (%s)", len(fails), root / "failures.csv")
    return rep


def _link_or_copy(src, dst):
    try:
        os.link(src, dst)
    except OSError:  # another file system
        shutil.copy2(src, dst)


def _index_versions(idx: Path) -> list[str]:
    if not idx.exists():
        return []
    with open(idx) as f:
        data = json.load(f)
    return sorted((name for name, _id in data.get("identifiers", [])), key=_vkey)


def _vkey(v: str):
    try:
        return tuple(int(x) for x in v.split("."))
    except ValueError:
        return (0,)


def _limit_versions(gz: Path, req: dict[str, set], n: int):
    with gzip.open(gz) as f:
        libs = json.load(f)
    for pkg, metas in libs.items():
        metas.sort(key=lambda m: _vkey(m["version"]), reverse=True)
        need = req.get(pkg, set())
        libs[pkg] = [m for i, m in enumerate(metas) if i < n or m["version"] in need]
    with gzip.open(gz, "wb") as f:
        f.write(json.dumps(libs).encode())


def cleanup_scratch(cfg: Config):
    """Delete the scratch folder (staging package sources, version lists)."""
    clear_dir(cfg.tmp_dir)
