"""ARCHIVE (replaced by download_versions.py for --from-bundles; kept because units.py --mode download/stream and debun/dependency-downloader/download_npm.py use its Downloader). Download package versions (not part of Aletheia): a resumable, repairable download of package versions into ONE persistent mirror.

The original npm_mirror.py drops a version silently when the registry answers with an error (e.g. 429, too many
requests) or the connection breaks, and the units backfill deletes its mirror afterwards, so nothing tells you which
versions are missing and a rerun downloads everything again. This does the same download, but:

  1. metadata: the registry document of every package (as local_version_fetcher.py fetches it), saved to
     <dl>/meta/<pkg>.json.gz, so a restart does not fetch it again (--refresh-meta: fetch again)
  2. plan:     the versions to download: by default the versions in Aletheia's index (index/_manifest.json), with
     --all-versions every plain version (x.y.z) the registry lists, as local_version_fetcher.py does
  3. download: each version's tarball, checked against the registry's integrity hash, then unpacked EXACTLY as
     npm_mirror.py does (only names ending in "js" or "json", first 8 characters "package/" stripped) into
     <dl>/mirror/<pkg>@<version>/ (atomically: a half-written version is never left behind). The files and their
     sha256 are written to <dl>/manifests/<pkg>@<version>.json (for repairing from local files)
  4. retries:  each request is retried a few times at once (429 / 5xx / broken connection, honouring Retry-After);
     what still failed is retried LATER in the same run, in up to --passes rounds with growing pauses
  5. progress: every attempt is appended to <dl>/state.jsonl at once, so a stop (Ctrl-C, crash, reboot) loses
     nothing: the next run skips what is done and retries what is missing
  6. report:   <dl>/report.md, report.json and missing.txt (one "package@version reason" per line): what was wanted,
     downloaded, and NOT downloaded with the reason. A rerun retries everything in missing.txt (except what npm
     does not have: 404 / not in the registry; --retry-all retries those too)
  7. repair:   --repair local:  every finished version folder is checked against its manifest (no network); a
                                changed, missing or extra file, or a deleted folder -> downloaded again. Versions
                                without a manifest (downloaded before manifests existed) are reported, not judged
               --repair online: every finished version is downloaded again and compared with its folder; a folder
                                that differs is replaced, a missing manifest is written
     then the normal download of everything still missing (with the retry passes)

The mirror has the layout of the original mirror, so the index tool (--mirror) and the unit extraction read it as is.

  python dataset-constructor/top-packages/archive/download__archive.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--packages a,b] [--all-versions]
         [--workers 8] [--passes 3] [--repair local|online] [--retry-all] [--refresh-meta] [--report-only]
  --from-bundles: every version of every package the config's bundles need (start here, before indexing)
  Default: the versions in the config's index (<index>/_manifest.json), to repair an existing download
  -> <download_dir or work/download>/mirror/
"""
from __future__ import annotations

import base64
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import tarfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

PLAIN_VERSION_RE = re.compile(r"^[0-9]+(\.[0-9]+)*$")  # as local_version_fetcher.py
RETRY_STATUS = {408, 425, 429, 500, 502, 503, 504}
DONE = {"ok", "no_js_files"}
# final states: retrying cannot change them (unless --retry-all)
PERMANENT = {"not_in_registry", "no_tarball", "http_404", "http_403", "http_410"}


def fs(pkg: str) -> str:
    return pkg.replace("/", "+")


# ---------------------------------------------------------------- unpacking (npm_mirror.py, with a target folder)
def write_tarball(data: bytes, target: Path) -> int:
    """npm_mirror.write_tarball_to_disk, writing below `target` instead of the cwd. Returns the files written.
    Same rules: regular files whose NAME ends in "js" or "json"; reldir = dirname(name[8:]) (drops "package/");
    file name = last path part."""
    n = 0
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for ti in tf.getmembers():
            if ti.isfile() and (ti.name[-2:] == "js" or ti.name[-4:] == "json"):
                reldir = os.path.dirname(ti.name[8:])
                filename = ti.name.rsplit("/", 2)[-1]
                fulldir = target / reldir
                # npm_mirror.py writes os.path.join(cwd, reldir): same, but never outside the target
                if not os.path.realpath(fulldir).startswith(os.path.realpath(target)):
                    continue
                fulldir.mkdir(parents=True, exist_ok=True)
                (fulldir / filename).write_bytes(tf.extractfile(ti).read())
                n += 1
    return n


def tree_manifest(folder: Path) -> dict[str, str]:
    """relative path -> sha256 of every file below folder ({} if there is no folder)."""
    if not folder.is_dir():
        return {}
    out = {}
    for root, _dirs, files in os.walk(folder):
        for f in files:
            p = Path(root) / f
            out[str(p.relative_to(folder))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return dict(sorted(out.items()))


def compare_manifest(want: dict[str, str], have: dict[str, str]) -> list[str]:
    """What differs between the expected and the actual files (empty: identical)."""
    probs = [f"missing {f}" for f in want if f not in have]
    probs += [f"changed {f}" for f in want if f in have and have[f] != want[f]]
    probs += [f"extra {f}" for f in have if f not in want]
    return probs


def check_integrity(data: bytes, dist: dict) -> str | None:
    """None if the tarball matches the registry's hash (sha512 integrity, else sha1 shasum), else the problem."""
    integ = dist.get("integrity") or ""
    for part in integ.split():
        algo, _, b64 = part.partition("-")
        if algo in ("sha512", "sha384", "sha256") and b64:
            got = base64.b64encode(hashlib.new(algo, data).digest()).decode()
            return None if got == b64 else f"{algo} mismatch"
    if dist.get("shasum"):
        return None if hashlib.sha1(data).hexdigest() == dist["shasum"] else "sha1 mismatch"
    return None


# ---------------------------------------------------------------- the download
class Downloader:
    def __init__(self, root: Path, registry: str = "https://registry.npmjs.com", workers: int = 8,
                 retries: int = 3, passes: int = 3, pass_wait: float = 60, timeout: float = 120, log=print):
        self.root = Path(root)
        self.meta_dir, self.mirror, self.man_dir = self.root / "meta", self.root / "mirror", self.root / "manifests"
        self.state_file = self.root / "state.jsonl"
        self.registry = registry.rstrip("/")
        self.workers, self.retries, self.timeout, self.log = workers, retries, timeout, log
        self.passes, self.pass_wait = max(1, passes), pass_wait
        self.unverified: dict[str, str] = {}  # online repair: versions that could not be downloaded to compare
        self.lock = threading.Lock()
        self.local = threading.local()
        for d in (self.meta_dir, self.mirror, self.man_dir):
            d.mkdir(parents=True, exist_ok=True)

    def folder(self, pkg: str, v: str) -> Path:
        return self.mirror / f"{fs(pkg)}@{v}"

    def manifest_file(self, pkg: str, v: str) -> Path:
        return self.man_dir / f"{fs(pkg)}@{v}.json"

    def session(self) -> requests.Session:
        if not hasattr(self.local, "s"):
            self.local.s = requests.Session()
            self.local.s.headers["User-Agent"] = "aletheia-replication-mirror"
        return self.local.s

    def get(self, url: str) -> tuple[int | None, bytes | str]:
        """(status, body), retried at once a few times; (None, error text) when the connection keeps failing."""
        err = ""
        for attempt in range(self.retries + 1):
            try:
                r = self.session().get(url, timeout=self.timeout)
                if r.status_code not in RETRY_STATUS:
                    return r.status_code, r.content
                err = f"HTTP {r.status_code}"
                wait = float(r.headers.get("Retry-After") or 0) or min(120, 5 * 2 ** attempt)
            except (requests.RequestException, OSError) as e:
                err = f"{type(e).__name__}: {e}"[:300]
                wait = min(120, 5 * 2 ** attempt)
            if attempt < self.retries:
                time.sleep(min(wait, 300))
        return (int(err[5:]) if err.startswith("HTTP ") else None), err

    # ---- state
    def load_state(self) -> dict[tuple[str, str], dict]:
        """The LAST record of every version."""
        st = {}
        if self.state_file.exists():
            with open(self.state_file, encoding="utf-8") as f:
                for line in f:
                    try:
                        r = json.loads(line)
                    except json.JSONDecodeError:
                        continue  # a line cut by a crash
                    st[(r["package"], r["version"])] = r
        return st

    def record(self, rec: dict):
        rec["time"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        line = json.dumps(rec) + "\n"
        with self.lock, open(self.state_file, "a", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())

    def is_done(self, pkg: str, v: str, rec: dict | None) -> bool:
        s = (rec or {}).get("status")
        return s == "no_js_files" or (s == "ok" and self.folder(pkg, v).is_dir())

    # ---- 1. metadata
    def metadata(self, pkg: str, refresh: bool = False) -> dict | None:
        """The registry document of `pkg` (cached), {"error": ...} if the registry has no such package,
        None if it could not be fetched (retried on the next run)."""
        path = self.meta_dir / f"{fs(pkg)}.json.gz"
        if path.exists() and not refresh:
            with gzip.open(path) as f:
                return json.load(f)
        status, body = self.get(f"{self.registry}/{pkg}")
        if status == 200:
            try:
                doc = json.loads(body)
            except json.JSONDecodeError:
                return None
            # keep what the plan needs (some documents are tens of MB of readmes)
            doc = {"name": doc.get("name", pkg),
                   "versions": {v: {"name": d.get("name"), "type": d.get("type"), "dist": d.get("dist", {})}
                                for v, d in (doc.get("versions") or {}).items()}}
        elif status in (404, 410):
            doc = {"name": pkg, "error": f"HTTP {status}", "versions": {}}
        else:
            self.log(f"metadata {pkg}: {body if status is None else 'HTTP ' + str(status)} (retried next run)")
            return None
        tmp = path.with_suffix(".tmp")
        with gzip.open(tmp, "wt", encoding="utf-8") as f:
            json.dump(doc, f)
        tmp.replace(path)
        return doc

    # ---- 2. plan
    def plan(self, wanted: dict[str, list[str] | None], refresh_meta: bool = False) -> dict:
        """wanted: package -> versions (None = every plain version in the registry).
        Returns package -> {"meta_ok", "error", "versions": {v: dist or None (not in registry)}}.
        <dl>/plan.json keeps every package ever planned (the report covers all of them)."""
        out = {}
        # metadata: few at once (the registry dislikes many), and a second try later for those that failed
        for attempt in range(self.passes):
            need = [p for p in wanted if p not in out]
            if not need:
                break
            if attempt:
                self.log(f"metadata: {len(need)} package(s) failed, trying again in {self.pass_wait * attempt:.0f} s")
                time.sleep(self.pass_wait * attempt)
            with ThreadPoolExecutor(max_workers=min(4, self.workers)) as ex:
                for pkg, doc in zip(need, ex.map(lambda p: self.metadata(p, refresh_meta), need)):
                    if doc is not None:
                        out[pkg] = doc
        plan = {}
        for pkg, vers in wanted.items():
            doc = out.get(pkg)
            if doc is None:
                plan[pkg] = {"meta_ok": False, "error": "metadata not fetched", "versions": {}}
                continue
            reg = {v: d for v, d in (doc.get("versions") or {}).items() if PLAIN_VERSION_RE.match(v)}
            want = sorted(reg) if vers is None else list(vers)
            plan[pkg] = {"meta_ok": True, "error": doc.get("error"),
                         "versions": {v: (reg[v].get("dist") or {}) if v in reg else None for v in want}}
        pf = self.root / "plan.json"
        saved = json.loads(pf.read_text()) if pf.exists() else {}
        for p, x in plan.items():
            if x["meta_ok"] or p not in saved:  # a failed metadata fetch does not forget the versions planned before
                saved[p] = {"error": x["error"], "meta_ok": x["meta_ok"], "versions": sorted(x["versions"])}
        pf.write_text(json.dumps(saved, indent=1))
        return plan

    # ---- 3. one version
    def fetch_version(self, pkg: str, version: str, dist: dict | None, compare: bool = False) -> dict:
        """Download, check and unpack one version (replacing its folder). compare=True: also say whether the old
        folder differed from the fresh download ("repaired": [problems] or "verified": true)."""
        rec = {"package": pkg, "version": version}
        if dist is None:
            return {**rec, "status": "not_in_registry"}
        url = dist.get("tarball")
        if not url:
            return {**rec, "status": "no_tarball"}
        status, body = self.get(url)
        if status != 200:
            return {**rec, "status": f"http_{status}" if status else "connection_error",
                    "error": body if isinstance(body, str) else f"HTTP {status}", "url": url}
        bad = check_integrity(body, dist)
        if bad:
            return {**rec, "status": "integrity_error", "error": bad, "url": url}
        final = self.folder(pkg, version)
        tmp = self.mirror / f".tmp-{fs(pkg)}@{version}"
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir()
        try:
            n = write_tarball(body, tmp)
        except (tarfile.TarError, OSError, EOFError) as e:
            shutil.rmtree(tmp, ignore_errors=True)
            return {**rec, "status": "bad_archive", "error": f"{type(e).__name__}: {e}"[:300], "url": url}
        man = tree_manifest(tmp)
        if compare:
            probs = compare_manifest(man, tree_manifest(final))
            if probs:
                rec["repaired"] = probs[:20]
            else:
                rec["verified"] = True
        mtmp = self.manifest_file(pkg, version).with_suffix(".tmp")
        mtmp.write_text(json.dumps(man))
        shutil.rmtree(final, ignore_errors=True)
        if n:
            tmp.rename(final)
        else:  # npm_mirror.py makes no folder either: Aletheia has nothing to index for this version
            shutil.rmtree(tmp, ignore_errors=True)
        mtmp.replace(self.manifest_file(pkg, version))
        return {**rec, "status": "ok" if n else "no_js_files", "files": n, "bytes": len(body)}

    # ---- 4. many versions, in passes
    def _pass(self, todo: list[tuple], label: str, compare: bool = False) -> list[tuple]:
        """Fetch every (pkg, v, dist) once (each request retried at once a few times). Returns those that failed
        for a passing reason (to try again later)."""
        t0, total = time.time(), len(todo)
        done, ok, nbytes, last, again = 0, 0, 0, time.time(), []
        ex = ThreadPoolExecutor(max_workers=self.workers)
        try:
            futs = {ex.submit(self.fetch_version, *t, compare): t for t in todo}
            for fut in as_completed(futs):
                t = futs[fut]
                try:
                    rec = fut.result()
                except Exception as e:  # never lose the record of a version
                    rec = {"package": t[0], "version": t[1], "status": "error", "error": f"{type(e).__name__}: {e}"[:300]}
                if compare and rec["status"] not in DONE:
                    # online repair could not fetch it: the folder stays as it is, and so does its record
                    self.unverified[f"{t[0]}@{t[1]}"] = rec["status"]
                else:
                    self.unverified.pop(f"{t[0]}@{t[1]}", None)  # a later round got it
                    self.record(rec)
                done += 1
                ok += rec["status"] in DONE
                nbytes += rec.get("bytes", 0)
                if rec["status"] not in DONE:
                    self.log(f"  {t[0]}@{t[1]}: {rec['status']} {rec.get('error', '')}")
                    if rec["status"] not in PERMANENT:
                        again.append(t)
                elif rec.get("repaired"):
                    self.log(f"  {t[0]}@{t[1]}: repaired ({', '.join(rec['repaired'][:3])})")
                if time.time() - last > 15 or done == total:
                    last = time.time()
                    el = time.time() - t0
                    eta = el / done * (total - done) if done else 0
                    self.log(f"{label}: {done}/{total} versions ({ok} ok, {len(again)} to retry, "
                             f"{nbytes / 1e9:.2f} GB) {el / 60:.1f} min, about {eta / 60:.0f} min left")
        except KeyboardInterrupt:
            # queued versions are dropped; the few in flight finish unrecorded and are simply redone next run
            ex.shutdown(wait=False, cancel_futures=True)
            self.log("stopped: progress is saved, run the same command again to continue")
            raise
        ex.shutdown()
        return again

    def _passes(self, todo: list[tuple], compare: bool = False):
        """The first pass, then up to passes-1 later rounds for what failed for a passing reason."""
        for p in range(self.passes):
            if not todo:
                return
            if p:
                wait = self.pass_wait * p
                self.log(f"{len(todo)} version(s) failed, retrying them in {wait:.0f} s (round {p + 1} of {self.passes})")
                time.sleep(wait)
            todo = self._pass(todo, f"round {p + 1}", compare=compare)
        if todo:
            self.log(f"{len(todo)} version(s) still failed after {self.passes} rounds: see missing.txt, run again later")

    # ---- 5. download what is missing (and repair first, if asked)
    def run(self, wanted: dict[str, list[str] | None], retry_all: bool = False, refresh_meta: bool = False,
            repair: str | None = None) -> dict:
        for tmp in self.mirror.glob(".tmp-*"):  # left by a stop in the middle of unpacking
            shutil.rmtree(tmp, ignore_errors=True)
        for tmp in self.man_dir.glob("*.tmp"):
            tmp.unlink(missing_ok=True)
        self.log(f"metadata of {len(wanted)} packages ...")
        plan = self.plan(wanted, refresh_meta)
        if repair:
            self.repair(plan, repair)
        state = self.load_state()
        todo, skipped, permanent = [], 0, 0
        for pkg, p in plan.items():
            for v, dist in p["versions"].items():
                prev = state.get((pkg, v))
                if self.is_done(pkg, v, prev):
                    skipped += 1
                elif prev and prev["status"] in PERMANENT and not retry_all:
                    permanent += 1
                else:
                    todo.append((pkg, v, dist))
        self.log(f"{sum(len(p['versions']) for p in plan.values())} versions planned: {skipped} done, "
                 f"{permanent} not on npm (--retry-all to try them), {len(todo)} to download with {self.workers} workers")
        self._passes(todo)
        return self.report()

    # ---- 6. repair
    def repair(self, plan: dict, mode: str) -> dict:
        """local: check every finished folder against its manifest, mark the damaged ones (downloaded again by
        run()). online: download every finished version again and replace the folders that differ."""
        if mode not in ("local", "online"):
            raise ValueError("repair: 'local' or 'online'")
        state = self.load_state()
        done = [(pkg, v, dist) for pkg, p in plan.items() for v, dist in p["versions"].items()
                if (state.get((pkg, v)) or {}).get("status") in DONE]
        # a folder of a planned version that is not recorded as done (e.g. a stop right after unpacking): redone
        orphans = [(pkg, v) for pkg, p in plan.items() for v in p["versions"]
                   if self.folder(pkg, v).is_dir() and (state.get((pkg, v)) or {}).get("status") not in DONE]
        res = {"mode": mode, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "checked": len(done), "intact": 0,
               "damaged": {}, "no_manifest": [], "orphan_folders": [f"{p}@{v}" for p, v in orphans]}
        if mode == "local":
            self.log(f"repair (local): checking {len(done)} finished versions against their manifests ...")
            for i, (pkg, v, _) in enumerate(done, 1):
                mf = self.manifest_file(pkg, v)
                if not mf.exists():
                    res["no_manifest"].append(f"{pkg}@{v}")
                    continue
                want = json.loads(mf.read_text())
                status = state[(pkg, v)]["status"]
                have = tree_manifest(self.folder(pkg, v))
                probs = compare_manifest(want, have) if (status == "ok" or have) else []
                if status == "ok" and not self.folder(pkg, v).is_dir():
                    probs = ["folder deleted"]
                if probs:
                    res["damaged"][f"{pkg}@{v}"] = probs[:20]
                    self.record({"package": pkg, "version": v, "status": "damaged", "error": "; ".join(probs[:5])})
                else:
                    res["intact"] += 1
                if i % 2000 == 0:
                    self.log(f"repair (local): {i}/{len(done)} checked, {len(res['damaged'])} damaged")
            if res["no_manifest"]:
                self.log(f"repair (local): {len(res['no_manifest'])} versions have no manifest (downloaded before "
                         "manifests existed): --repair online checks them")
        else:
            self.log(f"repair (online): downloading {len(done)} finished versions again to compare ...")
            self.unverified = {}
            self._passes(done, compare=True)
            res["not_verified"] = [f"{k} {v}" for k, v in sorted(self.unverified.items())]
            after = self.load_state()
            for pkg, v, _ in done:
                r = after.get((pkg, v)) or {}
                if r.get("repaired"):
                    res["damaged"][f"{pkg}@{v}"] = r["repaired"]
                elif r.get("verified"):
                    res["intact"] += 1
        self.log(f"repair ({mode}): {res['intact']} intact, {len(res['damaged'])} damaged"
                 f"{' (downloaded again below)' if mode == 'local' and res['damaged'] else ''}, "
                 f"{len(res['no_manifest'])} without manifest, {len(orphans)} unrecorded folders")
        (self.root / "repair.json").write_text(json.dumps(res, indent=1))
        return res

    # ---- 7. report
    def report(self) -> dict:
        pf = self.root / "plan.json"
        if not pf.exists():
            raise SystemExit(f"no {pf}: run the download first")
        plan = json.loads(pf.read_text())
        state = self.load_state()
        pkgs, totals = {}, {"packages": len(plan), "wanted": 0, "ok": 0, "no_js_files": 0, "missing": 0}
        reasons: dict[str, int] = {}
        missing_lines = []
        for pkg, p in sorted(plan.items()):
            row = {"wanted": len(p["versions"]), "ok": 0, "no_js_files": 0, "missing": {}}
            if not p["meta_ok"]:
                row["error"] = "metadata not fetched (rerun)"
                missing_lines.append(f"{pkg} metadata_not_fetched")
            elif p.get("error"):
                row["error"] = f"package not in the registry ({p['error']})"
                missing_lines.append(f"{pkg} package_not_in_registry")
            for v in p["versions"]:
                s = (state.get((pkg, v)) or {}).get("status", "not_attempted")
                if s == "ok" and not self.folder(pkg, v).is_dir():
                    s = "folder_missing"
                if s in DONE:
                    row[s] += 1
                else:
                    row["missing"].setdefault(s, []).append(v)
                    reasons[s] = reasons.get(s, 0) + 1
                    missing_lines.append(f"{pkg}@{v} {s}")
            for k in ("wanted", "ok", "no_js_files"):
                totals[k] += row[k]
            totals["missing"] += sum(len(v) for v in row["missing"].values())
            pkgs[pkg] = row
        rep = {"created": time.strftime("%Y-%m-%dT%H:%M:%S"), "mirror": str(self.mirror), "totals": totals,
               "missing_by_reason": reasons,
               "packages_incomplete": [p for p, r in pkgs.items() if r["missing"] or r.get("error")],
               "packages": pkgs}
        rp = self.root / "repair.json"
        if rp.exists():
            rep["last_repair"] = json.loads(rp.read_text())
        (self.root / "report.json").write_text(json.dumps(rep, indent=1))
        (self.root / "missing.txt").write_text("".join(x + "\n" for x in missing_lines))
        md = [f"# Download report ({rep['created']})", "",
              f"Mirror: `{self.mirror}`", "",
              f"- packages: {totals['packages']}",
              f"- versions wanted: {totals['wanted']}",
              f"- downloaded: {totals['ok']}",
              f"- downloaded, but no .js/.json files (Aletheia has nothing to index either): {totals['no_js_files']}",
              f"- **NOT downloaded: {totals['missing']}** (list: `missing.txt`)", ""]
        if reasons:
            md += ["| reason | versions |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(reasons.items())] + [""]
        bad = [(p, r) for p, r in pkgs.items() if r["missing"] or r.get("error")]
        if bad:
            md += ["## Not downloaded, per package", "", "| package | wanted | downloaded | missing (reason: versions) |",
                   "|---|---|---|---|"]
            for p, r in bad:
                miss = "; ".join(f"{k}: {', '.join(v[:12])}{' …' if len(v) > 12 else ''} ({len(v)})"
                                 for k, v in r["missing"].items()) or r.get("error", "")
                md.append(f"| {p} | {r['wanted']} | {r['ok']} | {miss} |")
            md.append("")
        if "last_repair" in rep:
            lr = rep["last_repair"]
            md += [f"## Last repair ({lr['mode']}, {lr['time']})", "",
                   f"- checked {lr['checked']}, intact {lr['intact']}, damaged {len(lr['damaged'])}, "
                   f"without manifest {len(lr['no_manifest'])}, unrecorded folders {len(lr['orphan_folders'])}"
                   + (f", could not be downloaded to compare {len(lr['not_verified'])}" if lr.get("not_verified") else ""), ""]
            md += [f"- {k}: {', '.join(v[:3])}" for k, v in list(lr["damaged"].items())[:50]] + [""]
        md += ["Rerun the same command to retry what is missing (`not_attempted`, `connection_error`, `http_429`, "
               "`http_5xx`, `integrity_error`, `damaged`, `metadata not fetched`, ...). `not_in_registry` / `http_404`: "
               "npm does not have that version (any more); `--retry-all` tries them anyway.", ""]
        (self.root / "report.md").write_text("\n".join(md))
        self.log(f"report: {totals['ok']} downloaded, {totals['no_js_files']} without js, {totals['missing']} NOT "
                 f"downloaded of {totals['wanted']} -> {self.root / 'report.md'}, {self.root / 'missing.txt'}")
        return rep


def wanted_from_index(index_dir: Path, packages: list[str] | None = None, all_versions: bool = False
                      ) -> dict[str, list[str] | None]:
    """package -> the versions in Aletheia's index (None = every registry version, with all_versions)."""
    man = json.loads((Path(index_dir) / "_manifest.json").read_text()).get("packages", {})
    names = packages or sorted(p for p, m in man.items() if m.get("versions"))
    return {p: None if all_versions else sorted((man.get(p) or {}).get("versions") or []) for p in names}


def main():
    import argparse
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "detection-methods/aletheia/run-aletheia"))
    import os
    os.environ["PATH"] = str(Path(__file__).resolve().parents[3] / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")  # Node for the compartment split
    from aletheia_runner.config import load_config
    from aletheia_runner.util import log, setup_logging
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    ap.add_argument("--from-bundles", action="store_true",
                    help="every version of every package the bundles need (their ground truth and dependencies); "
                         "the same list index_top50.py --from-bundles indexes. Writes <dl>/wanted-from-bundles.json")
    ap.add_argument("--packages", default="", help="comma-separated packages (default: every indexed package)")
    ap.add_argument("--all-versions", action="store_true", help="every plain version in the registry, not only the indexed ones")
    ap.add_argument("--download-dir", default=None, help="default: config download_dir, else <work>/download")
    ap.add_argument("--workers", type=int, default=8, help="tarballs downloaded at the same time")
    ap.add_argument("--passes", type=int, default=3, help="rounds per run; what failed is retried later in the same run")
    ap.add_argument("--repair", choices=["local", "online"], default=None,
                    help="check the finished versions first (local: against their manifests; online: download again)")
    ap.add_argument("--retry-all", action="store_true", help="retry also versions that failed for good (404, ...)")
    ap.add_argument("--refresh-meta", action="store_true", help="fetch the package metadata again")
    ap.add_argument("--report-only", action="store_true", help="only (re)write the report")
    a = ap.parse_args()
    cfg = load_config(a.config)
    if a.download_dir:
        cfg.download_dir = str(Path(a.download_dir).resolve())
    cfg.ensure_dirs()
    setup_logging(cfg)
    dl = Downloader(cfg.download_root, registry=cfg.npm_registry, workers=a.workers, passes=a.passes, log=log.info)
    if a.report_only:
        rep = dl.report()
    else:
        pkgs = [p.strip() for p in a.packages.split(",") if p.strip()] or None
        if a.from_bundles:
            from aletheia_runner.index import bundle_requirements
            req = bundle_requirements(cfg)
            if not req:
                sys.exit(f"no bundles found in {cfg.bundles_dir}")
            cfg.download_root.mkdir(parents=True, exist_ok=True)
            (cfg.download_root / "wanted-from-bundles.json").write_text(
                json.dumps({p: sorted(v) for p, v in sorted(req.items())}, indent=1))
            log.info("from bundles: %d package(s), every plain version of each", len(req))
            wanted = {p: None for p in sorted(req)}   # every plain version, as Aletheia's index takes them
        elif pkgs and a.all_versions:
            wanted = {p: None for p in pkgs}
        else:
            wanted = wanted_from_index(cfg.index_dir, pkgs, a.all_versions)
        try:
            rep = dl.run(wanted, retry_all=a.retry_all,
                         refresh_meta=a.refresh_meta, repair=a.repair)
        except KeyboardInterrupt:
            sys.exit(130)
    sys.exit(1 if rep["totals"]["missing"] else 0)


if __name__ == "__main__":
    main()
