"""Projects: top jsDelivr npm packages run through the pipeline. (New UI glue; uses no original code directly.)

A project lives in <root>/projects/<slug>/:
    project.json   name, source (jsDelivr period), candidates (rank, name, hits, pinned version, metadata),
                   range [from, to] (rank range of candidates to process, inclusive), excluded names, run history
    packages.txt   the queued candidates as name@version (generated from project.json; the pipeline's input)
    config.yaml    a normal pipeline config with input_path=packages.txt, work_dir=work
    work/          the pipeline's work directory (bundles, index, results, stream.jsonl, status.json)

Versions are pinned when the metadata is fetched, so a project resumed later queues exactly the same bundles.
Resuming uses the pipeline's own mechanisms: stream mode skips ids already in work/stream.jsonl,
and the bundle step skips bundles that already exist.
"""
from __future__ import annotations

import dataclasses
import datetime
import io
import json
import re
import shutil
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

from .config import ROOT_DIR, Config, load_config, save_config
from .steps import package_bundle_id
from .util import is_plain_version, read_json, write_json

PROJECTS_DIR = ROOT_DIR / "projects"
JSDELIVR_TOP = "https://data.jsdelivr.com/v1/stats/packages"
PERIODS = ("day", "week", "month", "quarter", "year")
PAGE = 100  # jsDelivr maximum page size
MAX_TOP = 10_000  # jsDelivr serves at most 100 pages
META_WORKERS = 6  # parallel registry requests; more triggers HTTP 429 from registry.npmjs.com
RETRIES = 5


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def slugify(name: str) -> str:
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", name.strip()).strip("-.")
    return s[:80] or "project"


# ----------------------------------------------------------------------------- storage
def project_dir(slug: str) -> Path:
    return PROJECTS_DIR / slug


def project_file(slug: str) -> Path:
    return project_dir(slug) / "project.json"


def config_path(slug: str) -> Path:
    return project_dir(slug) / "config.yaml"


def list_projects() -> list[str]:
    if not PROJECTS_DIR.is_dir():
        return []
    return sorted(p.parent.name for p in PROJECTS_DIR.glob("*/project.json"))


def load_project(slug: str) -> dict:
    return read_json(project_file(slug), {}) or {}


def save_project(slug: str, proj: dict):
    proj["updated"] = _now()
    write_json(project_file(slug), proj)


def project_config(slug: str) -> Config:
    return load_config(str(config_path(slug)))


def create_project(name: str, base: Config, period: str = "month") -> str:
    """New empty project whose pipeline settings are copied from `base`."""
    slug = slugify(name)
    if project_file(slug).exists():
        raise FileExistsError(f"Project '{slug}' already exists")
    d = project_dir(slug)
    d.mkdir(parents=True, exist_ok=True)
    cfg = dataclasses.replace(base, input_type="packages", input_path="packages.txt", work_dir="work")
    if cfg.deps_prefix:  # keep it valid from the new location
        cfg.deps_prefix = str(base._abs(cfg.deps_prefix))
    save_config(cfg, str(config_path(slug)))
    save_project(slug, {"name": name, "slug": slug, "created": _now(), "source": {"provider": "jsdelivr",
                        "period": period, "fetched": None}, "candidates": [], "range": [1, 0], "excluded": [],
                        "history": []})
    (d / "packages.txt").write_text("")
    return slug


def delete_project(slug: str):
    shutil.rmtree(project_dir(slug), ignore_errors=True)


def add_history(slug: str, event: str, **kw):
    proj = load_project(slug)
    proj.setdefault("history", []).append({"at": _now(), "event": event, **kw})
    if event == "run":
        proj["last_run"] = {"command": kw.get("command"), "at": _now(), "range": get_range(proj)}
    save_project(slug, proj)


# ----------------------------------------------------------------------------- fetching
def fetch_top_names(n: int, period: str = "month") -> list[dict]:
    """Top n npm packages on jsDelivr by hits: [{rank, name, hits}]."""
    n = max(1, min(int(n), MAX_TOP))
    out = []
    page = 1
    while len(out) < n:
        r = _get(JSDELIVR_TOP, params={"type": "npm", "period": period, "limit": PAGE, "page": page})
        r.raise_for_status()
        rows = r.json()
        if not rows:
            break
        for row in rows:
            out.append({"rank": len(out) + 1, "name": row["name"], "hits": row.get("hits")})
        page += 1
    return out[:n]


def _get(url: str, **kw) -> requests.Response:
    """GET with backoff on rate limiting (429) and server errors, honouring Retry-After."""
    for attempt in range(RETRIES):
        try:
            r = requests.get(url, timeout=30, **kw)
        except requests.RequestException:
            if attempt == RETRIES - 1:
                raise
        else:
            if r.status_code != 429 and r.status_code < 500:
                return r
            if attempt == RETRIES - 1:
                return r
            ra = r.headers.get("Retry-After", "")
            if ra.isdigit():
                time.sleep(min(int(ra), 60))
                continue
        time.sleep(min(2 ** attempt, 30))
    raise AssertionError("unreachable")


def fetch_metadata(name: str, registry: str) -> dict:
    """Latest version + a few fields that help decide whether to process the package."""
    try:
        r = _get(f"{registry.rstrip('/')}/{name}/latest")
        if r.status_code != 200:
            return {"version": None, "meta_error": f"HTTP {r.status_code}"}
        j = r.json()
        ver = j.get("version")
        return {
            "version": ver,
            "supported": bool(ver) and is_plain_version(ver),
            "description": (j.get("description") or "")[:200],
            "license": j.get("license") if isinstance(j.get("license"), str) else None,
            "dependencies": len(j.get("dependencies") or {}),
            "unpacked_kb": round((j.get("dist") or {}).get("unpackedSize", 0) / 1024) or None,
            "deprecated": bool(j.get("deprecated")),
        }
    except (requests.RequestException, ValueError) as e:
        return {"version": None, "meta_error": str(e)[:200]}


SAVE_EVERY = 50  # candidates; an interrupted fetch keeps what it has and the next fetch continues


def fetch_candidates(slug: str, n: int, progress=None) -> dict:
    """Make the project's candidate list cover the top n. Existing candidates keep their pinned version and rank;
    names newly in the top n are appended after them, in ranking order. Saved every SAVE_EVERY candidates, so an
    interrupted fetch resumes where it stopped when called again. Returns the updated project."""
    proj = load_project(slug)
    cfg = project_config(slug)
    top = fetch_top_names(n, proj["source"]["period"])
    have = {c["name"] for c in proj["candidates"]}
    new = [t for t in top if t["name"] not in have]
    proj["source"].update(requested=max(n, proj["source"].get("requested") or 0))

    def one(t):
        return {"name": t["name"], "hits": t["hits"], "jsdelivr_rank": t["rank"],
                **fetch_metadata(t["name"], cfg.npm_registry), "fetched": _now()}

    added = 0
    with ThreadPoolExecutor(max_workers=META_WORKERS) as ex:
        for i in range(0, len(new), SAVE_EVERY):
            for c in ex.map(one, new[i:i + SAVE_EVERY]):
                c["rank"] = len(proj["candidates"]) + 1  # position in this project's list (existing keep theirs)
                proj["candidates"].append(c)
                added += 1
                if progress:
                    progress(added, len(new))
            proj["source"]["fetched"] = _now()
            save_project(slug, proj)
    save_project(slug, proj)
    add_history(slug, "fetch", top=n, added=added)
    return load_project(slug)


def refetch_missing_versions(slug: str) -> int:
    """Retry metadata for candidates whose version could not be resolved."""
    proj = load_project(slug)
    cfg = project_config(slug)
    todo = [c for c in proj["candidates"] if not c.get("version")]
    with ThreadPoolExecutor(max_workers=META_WORKERS) as ex:
        metas = list(ex.map(lambda c: fetch_metadata(c["name"], cfg.npm_registry), todo))
    for c, m in zip(todo, metas):
        c.pop("meta_error", None)
        c.update(m, fetched=_now())
    save_project(slug, proj)
    return sum(1 for m in metas if m.get("version"))


# ----------------------------------------------------------------------------- selection
def get_range(proj: dict) -> tuple[int, int]:
    """Rank range [from, to] (inclusive) of candidates to process. Older projects stored 'selected' = top N."""
    if "range" in proj:
        a, b = proj["range"]
        return int(a), int(b)
    return 1, int(proj.get("selected") or 0)


def queued(proj: dict) -> list[dict]:
    """The candidates that go into packages.txt: usable, non-excluded candidates whose rank is in the range."""
    a, b = get_range(proj)
    excluded = set(proj.get("excluded", []))
    return [c for c in proj["candidates"]
            if a <= c["rank"] <= b and c.get("version") and c.get("supported") and c["name"] not in excluded]


def set_selection(slug: str, start: int, end: int, excluded: list[str] | None = None) -> list[dict]:
    """Queue candidates ranked start..end (inclusive). start=1, end=N is the top N; end < start queues nothing."""
    proj = load_project(slug)
    proj.pop("selected", None)
    proj["range"] = [max(1, int(start)), max(0, int(end))]
    if excluded is not None:
        proj["excluded"] = sorted(set(excluded))
    q = queued(proj)
    a, b = proj["range"]
    (project_dir(slug) / "packages.txt").write_text(
        f"# project {proj['name']}: jsDelivr npm packages ranked {a}-{b} ({proj['source']['period']}), "
        f"{len(q)} queued\n" + "".join(f"{c['name']}@{c['version']}\n" for c in q))
    save_project(slug, proj)
    add_history(slug, "select", range=f"{a}-{b}", queued=len(q))
    return q


# ----------------------------------------------------------------------------- progress
def progress_table(slug: str) -> list[dict]:
    """One row per candidate with its pipeline state."""
    proj = load_project(slug)
    cfg = project_config(slug)
    stream = {}
    sp = cfg.work / "stream.jsonl"
    if sp.exists():
        for line in sp.read_text().splitlines():
            try:
                rec = json.loads(line)
                stream[rec["id"]] = rec
            except (json.JSONDecodeError, KeyError):
                pass
    in_queue = {c["name"] for c in queued(proj)}
    excluded = set(proj.get("excluded", []))
    rows = []
    for c in proj["candidates"]:
        bid = package_bundle_id(c["name"], c["version"]) if c.get("version") else None
        bdir = cfg.bundles_dir / bid if bid else None
        rec = stream.get(bid) if bid else None
        if not c.get("version"):
            state = "no version"
        elif not c.get("supported"):
            state = "unsupported version"
        elif c["name"] in excluded:
            state = "excluded"
        elif rec:
            state = "done" if rec.get("status") == "done" else f"failed ({rec.get('step', '?')})"
        elif bdir and any((bdir / f"result.{m}.json").exists() for m in cfg.modes):
            state = "done"
        elif bdir and (bdir / "bundle.js").exists():
            state = "downloaded"
        elif c["name"] in in_queue:
            state = "queued"
        else:
            state = "not selected"
        rows.append({"in range": c["name"] in in_queue, "rank": c["rank"], "jsdelivr rank": c.get("jsdelivr_rank"), "package": c["name"],
                     "version": c.get("version"), "hits": c.get("hits"), "state": state,
                     "deps": c.get("dependencies"), "size KB": c.get("unpacked_kb"),
                     "license": c.get("license"), "deprecated": c.get("deprecated"),
                     "description": c.get("description") or c.get("meta_error") or ""})
    return rows


# ----------------------------------------------------------------------------- export / import
EXPORT_ALWAYS = ("project.json", "packages.txt", "config.yaml", "work/stream.jsonl", "work/status.json",
                 "work/results/metrics.json", "work/results/detections.csv")


def export_zip(slug: str, include_bundles: bool = False, include_index: bool = False) -> bytes:
    """Zip of the project. Always: definition, queue, config, progress log and metrics.
    include_bundles: also work/bundles (bundle.js, source maps, results). include_index: also work/index (large)."""
    d = project_dir(slug)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in EXPORT_ALWAYS:
            if (d / rel).exists():
                z.write(d / rel, f"{slug}/{rel}")
        for sub, on in (("work/bundles", include_bundles), ("work/index", include_index)):
            if on and (d / sub).is_dir():
                for f in sorted((d / sub).rglob("*")):
                    if f.is_file():
                        z.write(f, f"{slug}/{f.relative_to(d).as_posix()}")
        if not include_bundles and (d / "work/bundles").is_dir():  # small per-bundle results are always useful
            for f in sorted((d / "work/bundles").glob("*/*.json")):
                z.write(f, f"{slug}/{f.relative_to(d).as_posix()}")
    return buf.getvalue()


def import_zip(data: bytes, deps_prefix: str = "") -> str:
    """Restore an exported project. Refuses paths outside the project folder and existing projects."""
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        tops = {n.split("/", 1)[0] for n in names}
        if len(tops) != 1:
            raise ValueError("Not a project export (expected one top-level folder)")
        slug = slugify(tops.pop())
        if project_file(slug).exists():
            raise FileExistsError(f"Project '{slug}' already exists; delete or rename it first")
        if f"{slug}/project.json" not in names:
            raise ValueError("Not a project export (no project.json)")
        root = project_dir(slug).resolve()
        for n in names:
            target = (root / n.split("/", 1)[1]).resolve()
            if root not in target.parents:
                raise ValueError(f"Unsafe path in archive: {n}")
        root.mkdir(parents=True)
        for n in names:
            target = root / n.split("/", 1)[1]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(n))
    if deps_prefix:  # the exporting machine's toolchain path is meaningless here
        cfg = project_config(slug)
        cfg.deps_prefix = deps_prefix
        save_config(cfg, str(config_path(slug)))
    add_history(slug, "import")
    return slug
