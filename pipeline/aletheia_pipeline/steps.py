"""Pipeline steps. Each step calls the ORIGINAL scripts where they exist and adds only missing glue.

Bundle folder layout (kept):  <work>/bundles/<id>/
    bundle.js, bundle.js.map   bundled code (+ source map = ground truth)
    meta.json                  id, package/version, groundTruth (pnpm), npmLibraries
    fingerprints.json          dolospy serialization of the bundle and its compartments (k, w as configured)
    result.<mode>.json         detection result in the notebooks' result format
Shared index (kept):          <work>/index/<pkg>.index.json  (+ _manifest.json)
Everything under <work>/tmp is scratch and is deleted.
"""
from __future__ import annotations

import ast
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

import requests

from .config import JS_DIR, ORIG_SCRIPTS, PY_DIR, Config
from .util import (
    base_env, bundling_env, clear_dir, fs_name, is_plain_version, log, port_open, read_json, run,
    split_pkg_version, write_json,
)

META_CSV = Path("/tmp/lab-bundles-meta.csv")  # hard-coded in the original generate_bundles.py
PNPM_STORE = Path("/tmp/.pnpm-store")  # hard-coded in the original generate_bundles.py


# =====================================================================================
# Inputs
# =====================================================================================
def read_package_inputs(cfg: Config) -> list[tuple[str, str]]:
    """Read 'name' / 'name@x.y.z' lines. Names without a version resolve to the latest release."""
    items, seen = [], set()
    for raw in cfg.input.read_text().splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name, ver = split_pkg_version(line)
        if ver is None:
            ver = resolve_latest(cfg, name)
            if ver is None:
                log.warning("Skipping %s: could not resolve latest version", name)
                continue
        if not is_plain_version(ver):
            log.warning("Skipping %s@%s: only plain x.y.z versions are supported by the original scripts", name, ver)
            continue
        if (name, ver) not in seen:
            seen.add((name, ver))
            items.append((name, ver))
    return items


def resolve_latest(cfg: Config, name: str) -> str | None:
    try:
        r = requests.get(f"{cfg.npm_registry.rstrip('/')}/{name}/latest", timeout=30)
        if r.status_code == 200:
            return r.json().get("version")
    except requests.RequestException as e:
        log.warning("Registry error for %s: %s", name, e)
    return None


def package_bundle_id(name: str, ver: str) -> str:
    return f"{fs_name(name)}@{ver}"


def read_bundle_inputs(cfg: Config) -> list[tuple[str, Path, Path | None]]:
    """Existing bundles: every *.js in the input directory, with <file>.js.map if present."""
    out = []
    for js in sorted(cfg.input.rglob("*.js")):
        rel = js.relative_to(cfg.input).as_posix()
        bid = rel[:-3].replace("/", "__")
        m = js.with_name(js.name + ".map")
        out.append((bid, js, m if m.exists() else None))
    return out


def bundle_dir(cfg: Config, bid: str) -> Path:
    return cfg.bundles_dir / bid


def is_bundled(cfg: Config, bid: str) -> bool:
    p = bundle_dir(cfg, bid) / "bundle.js"
    return p.exists() and p.stat().st_size > 0


# =====================================================================================
# Step: bundle (original generate_bundles.py)
# =====================================================================================
def bundle_packages(cfg: Config, items: list[tuple[str, str]]) -> dict[str, str]:
    """Bundle each package@version with the ORIGINAL generate_bundles.py (one package per bundle, '-1' mode).

    generate_bundles.py bundles the newest version of every package found in NPM_DIR, using only the
    directory names. We therefore give it a seed NPM_DIR of empty 'pkg@version' folders. Several versions
    of the same package are bundled in separate rounds. Returns {bundle_id: "ok" | "failed"}.
    """
    status = {}
    rounds: list[list[tuple[str, str]]] = []
    for name, ver in items:
        for r in rounds:
            if all(n != name for n, _ in r):
                r.append((name, ver))
                break
        else:
            rounds.append([(name, ver)])

    seed, out = cfg.tmp_dir / "seed", cfg.tmp_dir / "genout"
    for r in rounds:
        clear_dir(seed)
        clear_dir(out)
        for name, ver in r:
            (seed / f"{fs_name(name)}@{ver}").mkdir()
        env = bundling_env(cfg)
        env["NPM_DIR"] = str(seed)
        # "-n -1" cannot be parsed by the original argparse setup ("-1" is also a flag), so pass the count.
        run([sys.executable, "generate_bundles.py", "-o", out, "-1", "-n", len(r), "-p", 1],
            cwd=ORIG_SCRIPTS, env=env, check=False, name="generate_bundles")

        # Map bundle numbers back to packages using the original's metadata file
        numbered = {}
        if META_CSV.exists():
            with open(META_CSV) as f:
                for row in csv.reader(f):
                    if len(row) >= 2:
                        try:
                            pkg, ver = ast.literal_eval(row[1])
                            numbered[int(row[0])] = (pkg, ver)
                        except (ValueError, SyntaxError):
                            pass
        for n, (pkg, ver) in numbered.items():
            bid = package_bundle_id(pkg, ver)
            src = out / f"bundle-{n:04}.js"
            smap = out / f"bundle-{n:04}.js.map"
            dst = bundle_dir(cfg, bid)
            if src.exists() and src.stat().st_size > 0 and smap.exists():
                dst.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src), dst / "bundle.js")
                shutil.move(str(smap), dst / "bundle.js.map")
                write_json(dst / "meta.json", {"id": bid, "package": pkg, "version": ver, "source": "package"})
                status[bid] = "ok"
            else:
                status[bid] = "failed"
                log.warning("Bundling failed for %s@%s", pkg, ver)
        for name, ver in r:
            status.setdefault(package_bundle_id(name, ver), "failed")
    clear_dir(seed)
    clear_dir(out)
    return status


def import_bundle(cfg: Config, bid: str, js: Path, smap: Path | None):
    dst = bundle_dir(cfg, bid)
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(js, dst / "bundle.js")
    if smap:
        shutil.copy2(smap, dst / "bundle.js.map")
    write_json(dst / "meta.json", {"id": bid, "source": "bundle", "origin": str(js)})


# =====================================================================================
# Step: dependencies / ground truth from the source map
# =====================================================================================
def extract_deps(cfg: Config, bid: str) -> dict:
    d = bundle_dir(cfg, bid)
    meta = read_json(d / "meta.json", {"id": bid})
    smap = d / "bundle.js.map"
    if smap.exists():
        cp = subprocess.run(["node", JS_DIR / "extract_deps.mjs", smap], capture_output=True, text=True, check=True)
        deps = json.loads(cp.stdout)
    else:
        deps = {"groundTruth": [], "npmLibraries": []}
    meta.update(deps)
    write_json(d / "meta.json", meta)
    return meta


def truth_pairs(meta: dict) -> list[tuple[str, str]]:
    """(package, version) from pnpm ground truth, split like common.parse_pnpm_names."""
    out = set()
    for name in meta.get("groundTruth", []):
        for comp in name.split("_"):
            if "@" in comp:
                p = comp.replace("+", "/")
                pkg, ver = p.rsplit("@", 1)
                if pkg:
                    out.add((pkg, ver))
    return sorted(out)


def packages_in_bundle(meta: dict) -> list[str]:
    """Package names for no-compartment matching: pnpm ground truth (as the original no_compartments
    endpoint), otherwise npm names from the source map paths."""
    pkgs = {p for p, _ in truth_pairs(meta)}
    if not pkgs:
        pkgs = {p for p in meta.get("npmLibraries", []) if p and not p.startswith(".")}
    return sorted(pkgs)


def index_requirements(meta: dict, comp_packages: list[str] | None = None) -> dict[str, set]:
    """{package: {versions needed}}. An empty set means any indexed version is fine."""
    req: dict[str, set] = {}
    for pkg, ver in truth_pairs(meta):
        req.setdefault(pkg, set()).add(ver)
    for pkg in packages_in_bundle(meta) + list(comp_packages or []):
        req.setdefault(pkg, set())
    return req


# =====================================================================================
# Step: index (original version fetcher, npm mirror, preprocessor, dolospy preindexer)
# =====================================================================================
class Preprocessor:
    """The ORIGINAL aletheia-preprocessor.mjs server, started through pipeline/js/run-preprocessor.mjs."""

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
        if cfg.download_source == "mirror":
            # (extension) download.py into the persistent mirror, then hard links into staging
            _stage_from_mirror(cfg, versions_gz)
        else:
            # original npm_mirror.py (extracts *.js / *.json of each version into NPM_DIR)
            env_m = dict(env, NPM_DIR=str(cfg.staging_dir))
            cp = run([sys.executable, "npm_mirror.py", versions_gz], cwd=ORIG_SCRIPTS, env=env_m, check=False,
                     name="npm_mirror", collect="Response code")
            # (extension) keep what had to be downloaded and what did not arrive; npm_mirror.py itself keeps no list
            record_original_download(cfg, versions_gz, cfg.staging_dir, cp.collected)

        # (extension) embedding units from the same downloaded files; never affects the index.
        # units_files "preprocessor": after indexing instead (below), from the files the preprocessor selected.
        if cfg.extract_units and cfg.units_files != "preprocessor":
            from .units import extract as extract_units, units_file
            unit_pkgs = todo if cfg.units_overwrite else [p for p in todo if not units_file(cfg, p).exists()]
            if len(unit_pkgs) < len(todo):
                log.info("Units: keeping the existing units of %d package(s) (units_overwrite: false)",
                         len(todo) - len(unit_pkgs))
            extract_units(cfg, cfg.staging_dir, unit_pkgs)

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
            raise RuntimeError("dolospy preindexer failed; see logs/pipeline.log")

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

        # (extension) units_files "preprocessor": units from exactly the files each indexed version's pseudo-bundle
        # was made of (recorded by js/file-selector-capture.mjs), only for the versions now in the index
        if cfg.extract_units and cfg.units_files == "preprocessor":
            from .units import extract as extract_units, units_file
            unit_pkgs = todo if cfg.units_overwrite else [p for p in todo if not units_file(cfg, p).exists()]
            if len(unit_pkgs) < len(todo):
                log.info("Units: keeping the existing units of %d package(s) (units_overwrite: false)",
                         len(todo) - len(unit_pkgs))
            indexed = {p: man["packages"][p]["versions"] for p in unit_pkgs if man["packages"][p]["versions"]}
            extract_units(cfg, cfg.staging_dir, sorted(indexed), indexed)

        if cfg.download_source == "mirror" and not cfg.keep_downloads:
            _drop_from_mirror(cfg, todo)
    finally:
        if not cfg.keep_mirror:
            clear_dir(cfg.staging_dir)  # with the "mirror" source these are only hard links
        clear_dir(reqdir)
    return todo


def _stage_from_mirror(cfg: Config, versions_gz: Path):
    """(extension) download_source "mirror": download the versions listed by local_version_fetcher.py into the
    persistent mirror (download.py; what is already there is reused, see `redownload`), then hard-link each
    version folder into staging, so the preprocessor and dolospy see exactly these versions, as with npm_mirror.py.
    The unpacking rules are npm_mirror.py's (only *.js / *.json, "package/" stripped)."""
    from .download import Downloader
    with gzip.open(versions_gz) as f:
        libs = json.load(f)
    wanted = {pkg: sorted({m["version"] for m in metas}) for pkg, metas in libs.items()}
    dl = Downloader(cfg.download_root, registry=cfg.npm_registry, workers=cfg.download_workers, log=log.info)
    rep = dl.run(wanted, repair=None if cfg.redownload == "none" else cfg.redownload)
    if rep["totals"]["missing"]:
        log.warning("%d version(s) NOT downloaded (%s); they are left out of the index, as npm_mirror.py would",
                    rep["totals"]["missing"], dl.root / "missing.txt")
    linked = 0
    for pkg, vers in wanted.items():
        for v in vers:
            src = dl.folder(pkg, v)
            if src.is_dir():
                shutil.copytree(src, cfg.staging_dir / src.name, copy_function=_link_or_copy)
                linked += 1
    log.info("Staging: %d version folder(s) from the mirror %s", linked, dl.mirror)


ORIGINAL_RECORD_HELP = """\
Record of the ORIGINAL download mode (Aletheia's npm_mirror.py), written by the pipeline; npm_mirror.py itself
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
          "Written by the pipeline from the records of js/file-selector-capture.mjs (one JSON per version) and",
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


def _drop_from_mirror(cfg: Config, pkgs: list[str]):
    """(extension) keep_downloads: false: delete the indexed packages' version folders from the mirror.
    download.py then sees them as not downloaded and fetches them again if a later run needs them."""
    mirror = cfg.download_root / "mirror"
    n = 0
    for pkg in pkgs:
        for d in mirror.glob(f"{fs_name(pkg)}@*"):
            if d.is_dir() and d.name.rpartition("@")[0] == fs_name(pkg):
                shutil.rmtree(d, ignore_errors=True)
                n += 1
    log.info("Mirror: deleted %d version folder(s) of %d indexed package(s) (keep_downloads: false)", n, len(pkgs))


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


# =====================================================================================
# Step: compartments + fingerprints
# =====================================================================================
def compartments(cfg: Config, bid: str) -> dict:
    d = bundle_dir(cfg, bid)
    out = d / "comp.json"
    if not out.exists():
        smap = d / "bundle.js.map"
        subprocess.run(["node", "--max-old-space-size=16000", JS_DIR / "compartments.mjs", d / "bundle.js",
                        smap if smap.exists() else "-", out], check=True, capture_output=True, text=True)
    return read_json(out, {"bundlers": [], "bundler": None, "packages": {}, "error": "missing"})


def queries(cfg: Config, bid: str, comp: dict) -> dict:
    """What gets matched: the whole bundle and each compartment, optionally run through the original swc
    transpilation first (config query_transpile, see js/transpile.mjs)."""
    d = bundle_dir(cfg, bid)
    q = {"bundle": (d / "bundle.js").read_text(errors="replace"), "packages": dict(comp.get("packages") or {})}
    if not cfg.query_transpile:
        return q
    cached = d / "comp.swc.json"
    if not cached.exists():
        tin = d / "transpile.in.json"
        write_json(tin, q)
        try:
            subprocess.run(["node", "--max-old-space-size=16000", JS_DIR / "transpile.mjs", tin, cached],
                           check=True, capture_output=True, text=True)
        finally:
            tin.unlink(missing_ok=True)
    t = read_json(cached, {})
    if t.get("errors"):
        log.warning("%s: swc failed for %s (raw code used, as the original preprocessor does)", bid,
                    ", ".join(t["errors"]))
    return {"bundle": t.get("bundle") or q["bundle"], "packages": t.get("packages") or q["packages"]}


def write_fingerprints(cfg: Config, bid: str, q: dict, dolospy):
    """Save the winnowed fingerprints of exactly what is matched: the whole bundle and each compartment."""
    d = bundle_dir(cfg, bid)
    ix = dolospy.Index(cfg.k, cfg.w)
    ix.addToGroup("bundle", q["bundle"])
    for pkg, code in sorted(q["packages"].items()):
        ix.addToGroup(f"compartment:{pkg}", code)
    data = json.loads(ix.serialize())
    data["queryTranspiled"] = cfg.query_transpile
    (d / "fingerprints.json").write_text(json.dumps(data))


def drop_compartments(cfg: Config, bid: str):
    for name in ("comp.json", "comp.swc.json", "transpile.in.json"):
        (bundle_dir(cfg, bid) / name).unlink(missing_ok=True)


def cleanup_scratch(cfg: Config):
    """Delete all scratch data: staging package sources, seeds, the pnpm store used by generate_bundles."""
    clear_dir(cfg.tmp_dir)
    shutil.rmtree(PNPM_STORE, ignore_errors=True)
