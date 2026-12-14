"""Streamlit UI for the Aletheia pipeline.

    streamlit run pipeline/ui/app.py -- --config pipeline/config.yaml

Runs are started as separate processes (pipeline/run.py), so they keep going if the browser tab closes.
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd
import streamlit as st

PIPELINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PIPELINE))

from aletheia_pipeline import projects as P  # noqa: E402
from aletheia_pipeline.config import MODES, Config, load_config, save_config  # noqa: E402
from aletheia_pipeline.evaluate import evaluate_random_parts  # noqa: E402
from aletheia_pipeline.util import dir_size, read_json  # noqa: E402

RUN_PY = PIPELINE / "run.py"

DOWNLOAD_SOURCES = {
    "original": "Original (Aletheia's npm_mirror.py)",
    "mirror": "Fixed (download.py: retried, resumable, kept)",
}
DOWNLOAD_EXPLAINER = """
**Step 1, the version list, is the same in both modes:** Aletheia's original `local_version_fetcher.py` lists every
plain `x.y.z` version of each package (pre-releases such as `-beta` are left out).

**Step 2, downloading the tarballs, has two implementations:**

| | Original | Fixed |
|---|---|---|
| code | Aletheia's `npm_mirror.py`, unchanged | the pipeline's `download.py` |
| a failed version (429, 5xx, network error, broken archive) | dropped **without retry**; network errors without even a warning | retried at once, then in up to 3 later rounds; what still fails is listed in `missing.txt` and retried by the next run |
| files | temporary staging folder, downloaded again on every run | kept in the download folder; versions already there are not downloaded again |
| unpacking | only `*.js` / `*.json`, `package/` stripped | the same rules |

**Why it was changed:** with the original downloader a version that fails once is silently absent from the index,
so Aletheia cannot detect it and names a neighbouring version instead. In the top-50 project the original run missed
434 versions in 54 of 358 packages; the fixed one missed 3 of 35,341 (2 no longer on npm, 1 broken archive).

**What stays the same:** the fingerprints come from Aletheia's original preprocessor and dolospy in both modes, so a
version that both modes download is fingerprinted identically. Choose *Original* to reproduce Aletheia as published,
*Fixed* for a complete index.

**Records of what had to be downloaded and what did not arrive** (both modes):

| | Original | Fixed |
|---|---|---|
| folder | `<work>/download-original/` (written by the pipeline; `npm_mirror.py` keeps no list) | `<download folder>/` |
| to download | `plan.json` | `plan.json` |
| every attempt | `state.jsonl` | `state.jsonl` |
| not downloaded | `missing.txt`, `report.md` / `report.json` | `missing.txt`, `report.md` / `report.json` |
| reasons | `http_<code>` when `npm_mirror.py` logged one, otherwise `not_downloaded` (it gives no reason for network errors, broken archives or packages without *.js / *.json) | the exact reason (429, 5xx, 404, connection error, broken archive, no .js files, ...) |

Note: the embedding-unit backfill always uses the original `npm_mirror.py` and is not recorded.
"""

ap = argparse.ArgumentParser()
ap.add_argument("--config", default=str(PIPELINE / "config.yaml"))
ARGS, _ = ap.parse_known_args()

st.set_page_config(page_title="Aletheia pipeline", layout="wide")

# width="stretch" replaced use_container_width in newer Streamlit releases
_major, _minor = (int(x) for x in st.__version__.split(".")[:2])
WIDE = {"width": "stretch"} if (_major, _minor) >= (1, 46) else {"use_container_width": True}


# ----------------------------------------------------------------------------- helpers
def get_cfg() -> Config:
    path = st.session_state.get("config_path", ARGS.config)
    if not Path(path).exists():
        example = PIPELINE / "config.example.yaml"
        Path(path).write_text(example.read_text())
    return load_config(path)


def pid_file(cfg: Config) -> Path:
    return cfg.work / "run.pid"


def running_pid(cfg: Config) -> int | None:
    pf = pid_file(cfg)
    if not pf.exists():
        return None
    try:
        pid = int(pf.read_text().split()[0])
        os.kill(pid, 0)
        # zombie check
        stat = Path(f"/proc/{pid}/stat")
        if stat.exists() and stat.read_text().split()[2] == "Z":
            return None
        return pid
    except (ValueError, ProcessLookupError, PermissionError):
        return None


def launch(cfg: Config, args: list[str]):
    cfg.ensure_dirs()
    logf = open(cfg.logs_dir / "ui-run.log", "a")
    p = subprocess.Popen([sys.executable, str(RUN_PY), *args, "--config", cfg.config_path], stdout=logf,
                         stderr=subprocess.STDOUT, start_new_session=True, cwd=str(PIPELINE.parent))
    pid_file(cfg).write_text(f"{p.pid} {' '.join(args)}")


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.0f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


def tail(path: Path, n: int = 200) -> str:
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - 200_000))
        lines = f.read().decode(errors="replace").splitlines()
    return "\n".join(lines[-n:])


def load_results(cfg: Config) -> pd.DataFrame:
    rows = []
    for meta_p in sorted(cfg.bundles_dir.glob("*/meta.json")):
        d = meta_p.parent
        meta = read_json(meta_p, {})
        truths = {}
        for name in meta.get("groundTruth", []):
            for comp in name.split("_"):
                if "@" in comp:
                    pkg, ver = comp.replace("+", "/").rsplit("@", 1)
                    truths[pkg] = ver
        for mode in MODES:
            r = read_json(d / f"result.{mode}.json")
            if not r:
                continue
            det = r.get("detected", {})
            pkgs = sorted(set(truths) | set(det))
            for pkg in pkgs:
                dv = det.get(pkg, {}).get("versions", [])
                tv = truths.get(pkg)
                if mode == "compartments" and r.get("noCompartments"):
                    status = "no compartments"
                elif not dv:
                    status = "not indexed"
                elif tv is None:
                    status = "no ground truth"
                elif tv in dv:
                    status = "correct" if len(dv) == 1 else f"correct (tie of {len(dv)})"
                else:
                    status = "wrong"
                rows.append({"bundle": d.name, "mode": mode, "package": pkg, "true": tv,
                             "detected": ", ".join(dv[:6]) + (" …" if len(dv) > 6 else ""),
                             "n_tied": len(dv), "score": det.get(pkg, {}).get("score"), "status": status})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- sidebar: project / config
DEFAULT_PROJECT = "(default config)"


def _project_of(path: str) -> str:
    """Project slug if `path` is a project's config, else DEFAULT_PROJECT."""
    for slug in P.list_projects():
        if Path(path).resolve() == P.config_path(slug).resolve():
            return slug
    return DEFAULT_PROJECT


def _on_project_change():
    sel = st.session_state["project_sel"]
    st.session_state["config_path"] = ARGS.config if sel == DEFAULT_PROJECT else str(P.config_path(sel))


def switch_to(slug: str | None):
    """Select a project (or the default config) on the next rerun."""
    st.session_state["_switch_to"] = slug or DEFAULT_PROJECT
    st.rerun()


st.sidebar.title("Aletheia pipeline")
st.session_state.setdefault("config_path", ARGS.config)
if "_switch_to" in st.session_state:  # applied before the widgets that own these keys are created
    _sel = st.session_state.pop("_switch_to")
    st.session_state["config_path"] = ARGS.config if _sel == DEFAULT_PROJECT else str(P.config_path(_sel))
_projects = P.list_projects()
st.session_state["project_sel"] = _project_of(st.session_state["config_path"])
st.sidebar.selectbox("Project", [DEFAULT_PROJECT, *_projects], key="project_sel", on_change=_on_project_change,
                     help="A project (Top packages tab) has its own package list, config and work directory. "
                          "All tabs show the selected one.")
CUR_PROJECT = None if st.session_state["project_sel"] == DEFAULT_PROJECT else st.session_state["project_sel"]
st.sidebar.text_input("Config file", key="config_path", disabled=CUR_PROJECT is not None)
try:
    cfg = get_cfg()
except Exception as e:  # noqa: BLE001
    st.sidebar.error(f"Config error: {e}")
    st.stop()

with st.sidebar.form("cfg"):
    st.caption("Settings (saved to the config file)")
    input_type = st.selectbox("Input type", ["packages", "bundles"], index=["packages", "bundles"].index(cfg.input_type),
                              help="packages: npm packages to bundle. bundles: folder with existing .js (+ .js.map)")
    input_path = st.text_input("Input path", cfg.input_path)
    work_dir = st.text_input("Work directory", cfg.work_dir)
    modes = st.multiselect("Detection modes", list(MODES), default=cfg.modes)
    query_transpile = st.checkbox("Transpile query with swc (paper §3.2; not in published code)", cfg.query_transpile)
    c1, c2 = st.columns(2)
    k = c1.number_input("k", 1, 200, cfg.k)
    w = c2.number_input("w", 1, 200, cfg.w)
    workers = c1.number_input("Workers (0 = all)", 0, 512, cfg.workers)
    port = c2.number_input("Preprocessor port", 1024, 65535, cfg.preprocessor_port)
    registry = st.text_input("npm registry", cfg.npm_registry)
    webpack = st.text_input("webpack version", cfg.webpack_version)
    maxv = st.number_input("Max versions per package (0 = all)", 0, 100000, cfg.max_versions_per_package)
    evaluate_every = st.number_input("Stream: evaluate every N bundles", 0, 100000, cfg.evaluate_every)
    keep_mirror = st.checkbox("Keep downloaded package sources (batch)", cfg.keep_mirror)
    save_pb = st.checkbox("Save pseudo-bundles while indexing", cfg.save_pseudobundles,
                          help="work/pseudobundles/<package>/<version>.js.gz (gzipped), one per indexed version")

    st.caption("Package downloads (for the index)")
    dl_source = st.radio(
        "Download", list(DOWNLOAD_SOURCES), index=list(DOWNLOAD_SOURCES).index(cfg.download_source),
        format_func=DOWNLOAD_SOURCES.get,
        help="Both use Aletheia's original local_version_fetcher.py for the version list, and the files are unpacked "
             "the same way (only *.js / *.json, 'package/' stripped), so a version that both download gets the same "
             "fingerprints. They differ only in which versions actually arrive. See 'Why two download modes?' below.")
    with st.expander("Why two download modes?"):
        st.markdown(DOWNLOAD_EXPLAINER)
        for label, root in (("Original", cfg.original_download_root), ("Fixed", cfg.download_root)):
            rep = root / "report.json"
            if rep.exists():
                t = (read_json(rep) or {}).get("totals", {})
                st.caption(f"{label} mode, this project so far: {t.get('ok', '?')} of {t.get('wanted', '?')} "
                           f"versions downloaded, {t.get('missing', '?')} not (list: {root / 'missing.txt'})")
    mirror_on = dl_source == "mirror"
    dl_dir = st.text_input("Download folder (fixed mode)", cfg.download_dir, disabled=not mirror_on,
                           help="Empty = <work directory>/download. Several projects may share one folder.")
    c1, c2 = st.columns(2)
    redl = c1.selectbox("Re-download (fixed mode)", ["none", "local", "online"],
                        index=["none", "local", "online"].index(cfg.redownload), disabled=not mirror_on,
                        help="none: reuse what is there. local: check finished versions against their manifests and "
                             "re-download damaged ones. online: download every version again and replace those that differ.")
    dl_workers = c2.number_input("Parallel downloads", 1, 64, cfg.download_workers, disabled=not mirror_on)
    keep_dl = st.checkbox("Keep downloads after indexing (fixed mode)", cfg.keep_downloads, disabled=not mirror_on,
                          help="Off: delete a package's versions from the download folder once it is indexed.")

    if st.form_submit_button("Save settings"):
        for key, val in dict(input_type=input_type, input_path=input_path, work_dir=work_dir, modes=modes or list(MODES),
                             query_transpile=query_transpile, k=int(k), w=int(w), workers=int(workers),
                             preprocessor_port=int(port), npm_registry=registry, webpack_version=webpack,
                             max_versions_per_package=int(maxv), evaluate_every=int(evaluate_every),
                             keep_mirror=keep_mirror, save_pseudobundles=save_pb,
                             download_source=dl_source, download_dir=dl_dir.strip(), redownload=redl,
                             download_workers=int(dl_workers), keep_downloads=keep_dl).items():
            setattr(cfg, key, val)
        save_config(cfg, cfg.config_path)
        st.sidebar.success("Saved")
        st.rerun()

def other_run() -> tuple[str, int] | None:
    """A run of another config/project. The original scripts share /tmp paths and the preprocessor port,
    so only one run at a time."""
    for label, path in [(DEFAULT_PROJECT, ARGS.config)] + [(s, str(P.config_path(s))) for s in _projects]:
        if not Path(path).exists() or Path(path).resolve() == Path(cfg.config_path).resolve():
            continue
        try:
            p = running_pid(load_config(path))
        except Exception:  # noqa: BLE001
            continue
        if p:
            return label, p
    return None


pid = running_pid(cfg)
OTHER = other_run()
status = read_json(cfg.work / "status.json", {}) or {}
if pid:
    st.sidebar.success(f"Running: {status.get('mode', '?')} (pid {pid})")
else:
    st.sidebar.info(f"Idle. Last run: {status.get('state', '—')}")
if OTHER:
    st.sidebar.warning(f"Another run is active: {OTHER[0]} (pid {OTHER[1]}). Only one run at a time.")
BUSY = bool(pid) or bool(OTHER)

tab_top, tab_input, tab_run, tab_results, tab_metrics, tab_storage = st.tabs(
    ["Top packages", "Input", "Run", "Results", "Metrics", "Storage"])

# ----------------------------------------------------------------------------- top packages (projects)
PIPE_STEPS = ["bundle", "deps", "index", "detect"]


def _fmt_dur(sec: float | None) -> str:
    if sec is None:
        return "—"
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s_ = divmod(rem, 60)
    return f"{h}h {m:02d}m" if h else (f"{m}m {s_:02d}s" if m else f"{s_}s")


def _ts(x: str | None):
    import datetime as _dt
    try:
        return _dt.datetime.fromisoformat(x) if x else None
    except ValueError:
        return None


def render_progress(slug, proj, tbl, cfg, status, pid, r_from, r_to, n_queue):
    """Progress panel: how far the selected range is, what is running, what is left, rough time to go."""
    import datetime as _dt
    in_rng = tbl[tbl["in range"]] if not tbl.empty else tbl
    g = in_rng["state"].map(_state_group).value_counts().to_dict() if not in_rng.empty else {}
    done, failed = g.get("done", 0), g.get("failed", 0)
    to_download, downloaded = g.get("queued", 0), g.get("downloaded", 0)
    remaining = to_download + downloaded
    cur_name = (status.get("current") or "").replace("+", "/").rsplit("@", 1)[0] if pid else ""
    cur_rows = in_rng[in_rng["package"] == cur_name] if cur_name and not in_rng.empty else in_rng.iloc[0:0]
    in_progress = len(cur_rows)  # the package being processed right now
    if in_progress and cur_rows.iloc[0]["state"] == "downloaded":
        downloaded -= 1
    elif in_progress and cur_rows.iloc[0]["state"] == "queued":
        to_download -= 1
    processed = done + failed

    # timing of the current/last run, from the pipeline's own progress log
    started = _ts(status.get("started"))
    secs = []
    sp = cfg.work / "stream.jsonl"
    if sp.exists() and started:
        for line in sp.read_text().splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            f = _ts(r.get("finished"))
            if f and f >= started and r.get("seconds") is not None:
                secs.append(r["seconds"])
    now = _dt.datetime.now(_dt.timezone.utc)
    running = bool(pid)
    elapsed = (now - started).total_seconds() if started and running else None
    avg = sum(secs) / len(secs) if secs else None
    eta = avg * remaining if avg and remaining else None

    with st.container(border=True):
        top_l, top_r = st.columns([3, 1])
        if running:
            top_l.markdown(f"#### ▶ Running · {status.get('mode', '?')} mode")
        elif remaining and status.get("state") == "running":
            top_l.markdown("#### ⏸ Interrupted — press *Continue last run*")
        elif remaining:
            top_l.markdown("#### ⏸ Idle — packages still to do")
        elif n_queue:
            top_l.markdown("#### ✓ Range finished")
        else:
            top_l.markdown("#### No packages selected yet")
        top_r.checkbox("Auto-refresh", value=running, key="auto_refresh_top",
                       help="Reload this page every 3 s while a run is active")

        if n_queue:
            st.progress(min(1.0, processed / n_queue),
                        text=f"Ranks {r_from}–{r_to}: **{processed} / {n_queue}** processed "
                             f"({processed / n_queue:.0%}) · {remaining} to go")

        m = st.columns(6)
        m[0].metric("Done", done, help="Bundled, indexed and detected")
        m[1].metric("Failed", failed, help="Mostly packages that cannot be bundled as JavaScript (fonts, CSS, CDN builds)")
        m[2].metric("In progress", in_progress)
        m[3].metric("Still to download", to_download, help="Not fetched/bundled yet")
        m[4].metric("Downloaded, not run", downloaded, help="Bundled, waiting for index + detection")
        m[5].metric("Est. time left", _fmt_dur(eta) if eta else "—",
                    help="Average time per package in this run × packages left. Rough: packages with many "
                         "versions to index take much longer.")

        if running:
            cur = (status.get("current") or "—").replace("+", "/")
            step = status.get("step")
            chips = " → ".join(f"**:blue[{s_}]**" if s_ == step else f":gray[{s_}]" for s_ in PIPE_STEPS)
            upd = _ts(status.get("updated"))
            st.markdown(f"Now: **`{cur}`** · {chips}"
                        + (f" · step for {_fmt_dur((now - upd).total_seconds())}" if upd else ""))
        disk = status.get("disk") or {}
        st.caption(" · ".join(x for x in [
            f"Elapsed {_fmt_dur(elapsed)}" if elapsed else None,
            f"{len(secs)} packages this run, avg {_fmt_dur(avg)} each" if secs else None,
            f"Candidates fetched: {len(proj['candidates'])}",
            f"Index {human(disk['index'])}" if disk.get("index") else None,
            f"Bundles {human(disk['bundles'])}" if disk.get("bundles") else None,
        ] if x))


STATE_ORDER = ["done", "downloaded", "queued", "failed", "not selected", "excluded", "unsupported version", "no version"]


def _state_group(s: str) -> str:
    return "failed" if s.startswith("failed") else s


with tab_top:
    st.subheader("Top jsDelivr packages")
    st.caption("Fetch the most-used npm packages on jsDelivr with their metadata, pick how many to process, then "
               "download & bundle them or run them through the whole pipeline. Each project keeps its own package "
               "list, config and work directory under `projects/`, so it can be stopped, continued, extended "
               "and exported.")

    with st.expander("New project", expanded=CUR_PROJECT is None):
        with st.form("new_project"):
            c1, c2, c3 = st.columns([2, 1, 1])
            np_name = c1.text_input("Name", value="top-jsdelivr")
            np_period = c2.selectbox("Ranking period", P.PERIODS, index=P.PERIODS.index("month"))
            np_top = c3.number_input("Fetch metadata for top", 1, P.MAX_TOP, 200, step=50,
                                     help="Only metadata is fetched now (cheap). You choose later how many to process.")
            st.caption("Pipeline settings (k, w, modes, registry, webpack, …) are copied from the currently "
                       "selected config and can be changed afterwards in the sidebar.")
            if st.form_submit_button("Create project & fetch metadata", type="primary"):
                try:
                    slug = P.create_project(np_name, cfg, np_period)
                    bar = st.progress(0.0, text="Fetching ranking from jsDelivr…")
                    P.fetch_candidates(slug, int(np_top),
                                       lambda d, n: bar.progress(d / max(n, 1), text=f"Metadata {d}/{n}"))
                    switch_to(slug)
                except Exception as e:  # noqa: BLE001
                    st.error(f"Could not create project: {e}")

    with st.expander("Import project (.zip export)"):
        up_zip = st.file_uploader("Project export", type=["zip"], key="import_zip")
        if up_zip and st.button("Import"):
            try:
                switch_to(P.import_zip(up_zip.getvalue(), cfg.deps_prefix and str(cfg._abs(cfg.deps_prefix))))
            except Exception as e:  # noqa: BLE001
                st.error(f"Import failed: {e}")

    if CUR_PROJECT is None:
        st.info("Create or import a project, or pick one in the sidebar (Project).")
    elif cfg.input_type == "bundles":  # e.g. a dataset of existing bundles: no jsDelivr ranking to manage here
        st.markdown(f"### {CUR_PROJECT}")
        st.info(f"This project works on existing bundles (`{cfg.input}`), not on a jsDelivr package ranking. "
                "See the Input tab for its bundles and the Run tab to run it.")
    else:
        slug = CUR_PROJECT
        proj = P.load_project(slug)
        rows = P.progress_table(slug)
        tbl = pd.DataFrame(rows)
        groups = tbl["state"].map(_state_group).value_counts().to_dict() if not tbl.empty else {}
        n_queue = len(P.queued(proj))
        r_from, r_to = P.get_range(proj)
        in_rng = tbl[tbl["in range"]] if not tbl.empty else tbl
        rgroups = in_rng["state"].map(_state_group).value_counts().to_dict() if not in_rng.empty else {}

        st.markdown(f"### {proj['name']}")
        st.caption(f"jsDelivr ranking by hits, period: **{proj['source']['period']}** · metadata fetched "
                   f"{proj['source'].get('fetched') or '—'} · folder `{P.project_dir(slug)}`")
        render_progress(slug, proj, tbl, cfg, status, pid, r_from, r_to, n_queue)

        left, right = st.columns(2)
        with left:
            st.markdown("**1 · Candidates (metadata only)**")
            more = st.number_input("Grow the candidate list to the top", 1, P.MAX_TOP,
                                   max(len(proj["candidates"]), proj["source"].get("requested") or 0), step=50,
                                   key=f"more_{slug}")
            c1, c2 = st.columns(2)
            if len(proj["candidates"]) < (proj["source"].get("requested") or 0):
                st.warning(f"Metadata fetch stopped at {len(proj['candidates'])} / {proj['source']['requested']}. "
                           "Press *Fetch metadata* to continue.")
            st.caption("The npm registry rate-limits: expect roughly 1–10 min per 1,000 packages. "
                       "Progress is saved every 50.")
            if c1.button("Fetch metadata", disabled=more <= len(proj["candidates"]),
                         help="Adds packages newly in the top N. Existing candidates keep their pinned version."):
                bar = st.progress(0.0, text="Fetching ranking from jsDelivr…")
                try:
                    P.fetch_candidates(slug, int(more), lambda d, n: bar.progress(d / max(n, 1), text=f"Metadata {d}/{n}"))
                    st.rerun()
                except Exception as e:  # noqa: BLE001
                    st.error(f"Fetch failed: {e}")
            missing = sum(1 for c in proj["candidates"] if not c.get("version"))
            if c2.button(f"Retry missing versions ({missing})", disabled=not missing):
                st.toast(f"Resolved {P.refetch_missing_versions(slug)} of {missing}")
                st.rerun()

            st.markdown("**2 · Which ranks to process**")
            n_cand = max(len(proj["candidates"]), 1)
            with st.form(f"select_{slug}"):
                c1, c2 = st.columns(2)
                sel_a = c1.number_input("From rank", 1, n_cand, min(r_from, n_cand), step=10,
                                        help="Rank = the # column below (position in this project's candidate list).")
                sel_b = c2.number_input("To rank (inclusive)", 0, n_cand, min(r_to, n_cand), step=10,
                                        help="1 → 100 = the top 100. Change the range later (e.g. 101 → 200) to "
                                             "continue; finished packages are never redone.")
                st.caption("Excluded packages and versions the original scripts cannot handle are skipped.")
                excl = st.multiselect("Exclude packages", [c["name"] for c in proj["candidates"]],
                                      default=[x for x in proj.get("excluded", [])
                                               if x in {c["name"] for c in proj["candidates"]}],
                                      help="e.g. CSS/font-only packages that cannot be bundled as JavaScript")
                if st.form_submit_button("Save selection", disabled=bool(pid)):
                    if sel_b and sel_b < sel_a:
                        st.error("'To rank' must be ≥ 'From rank'.")
                        st.stop()
                    q = P.set_selection(slug, int(sel_a), int(sel_b), excl)
                    st.toast(f"Ranks {sel_a}–{sel_b}: {len(q)} packages queued")
                    st.rerun()

        with right:
            st.markdown("**3 · Run**")
            if pid:
                st.success(f"Running: {status.get('mode', '?')} — step {status.get('step') or '…'}, "
                           f"current {status.get('current') or '—'}")
            elif OTHER:
                st.warning(f"Another run is active ({OTHER[0]}). Wait for it or stop it first.")
            elif status.get("state") in ("running",) and not pid:
                st.warning("The last run was interrupted. Use *Continue* to pick up where it stopped.")
            c1, c2 = st.columns(2)
            no_queue = n_queue == 0
            if c1.button("Download & bundle", disabled=BUSY or no_queue,
                         help="Bundle step only: fetches each selected package and bundles it with the original "
                              "generate_bundles.py. Already downloaded packages are skipped."):
                P.add_history(slug, "run", command="download")
                launch(cfg, ["batch", "--steps", "bundle"])
                st.rerun()
            if c2.button("Run pipeline", type="primary", disabled=BUSY or no_queue,
                         help="Stream mode: one package at a time through bundle → deps → index → detect, "
                              "then evaluate. Resumable; finished packages are skipped."):
                P.add_history(slug, "run", command="stream")
                launch(cfg, ["stream"])
                st.rerun()
            last = proj.get("last_run")
            c1, c2 = st.columns(2)
            if c1.button(f"Continue last run ({last['command']})" if last else "Continue last run",
                         disabled=BUSY or not last or no_queue,
                         help="Re-starts the last run; it skips everything already finished."):
                P.add_history(slug, "run", command=last["command"], resumed=True)
                launch(cfg, ["batch", "--steps", "bundle"] if last["command"] == "download" else ["stream"])
                st.rerun()
            if c2.button(f"Retry failed ({groups.get('failed', 0)})", disabled=BUSY or not groups.get("failed")):
                P.add_history(slug, "run", command="stream", retry_failed=True)
                launch(cfg, ["stream", "--retry-failed"])
                st.rerun()
            if st.button("Stop after current package", disabled=not pid):
                (cfg.work / "STOP").touch()
                P.add_history(slug, "stop")
                st.toast("Stop requested")
            st.caption("Live log, metrics and per-package results: Run / Results / Metrics tabs "
                       "(they show this project while it is selected).")

            st.markdown("**4 · Export**")
            c1, c2 = st.columns(2)
            inc_b = c1.checkbox("Include bundles (bundle.js + maps)", key=f"xb_{slug}")
            inc_i = c2.checkbox("Include index (large)", key=f"xi_{slug}")
            if st.button("Prepare export"):
                st.session_state[f"zip_{slug}"] = P.export_zip(slug, inc_b, inc_i)
            if st.session_state.get(f"zip_{slug}"):
                data = st.session_state[f"zip_{slug}"]
                st.download_button(f"Download {slug}.zip ({human(len(data))})", data, f"{slug}.zip", "application/zip")
            c1, c2 = st.columns(2)
            c1.download_button("Package list (CSV)", tbl.to_csv(index=False), f"{slug}-packages.csv",
                               disabled=tbl.empty)
            c2.download_button("project.json", json.dumps(proj, indent=2), f"{slug}-project.json")

        st.markdown("**Packages**")
        if tbl.empty:
            st.info("No candidates yet — fetch metadata above.")
        else:
            present = [s for s in STATE_ORDER if s in groups]
            c1, c2, c3 = st.columns([3, 1, 1])
            show = c1.multiselect("State", present, default=present, key=f"states_{slug}")
            q = c2.text_input("Search", key=f"search_{slug}")
            only_rng = c3.checkbox("Only selected range", key=f"onlyrng_{slug}")
            view = tbl[tbl["state"].map(_state_group).isin(show)]
            if only_rng:
                view = view[view["in range"]]
            if q:
                view = view[view["package"].str.contains(q, case=False, regex=False)]
            st.dataframe(view, **WIDE, height=420, hide_index=True)

        with st.expander("History"):
            st.dataframe(pd.DataFrame(proj.get("history", [])[::-1]), **WIDE, hide_index=True)
        with st.expander("Delete project"):
            st.caption(f"Removes `{P.project_dir(slug)}` with its bundles, index and results.")
            if st.checkbox(f"Yes, delete '{slug}'", key=f"del_{slug}") and st.button("Delete", disabled=bool(pid)):
                P.delete_project(slug)
                switch_to(None)

# ----------------------------------------------------------------------------- input
with tab_input:
    if cfg.input_type == "packages":
        st.subheader("Packages to bundle")
        st.caption("One per line: `name` (latest version) or `name@x.y.z`. Lines starting with # are ignored.")
        current = cfg.input.read_text() if cfg.input.exists() else ""
        text = st.text_area("Package list", current, height=300)
        up = st.file_uploader("…or upload a text file", type=["txt"])
        if st.button("Save package list"):
            cfg.input.parent.mkdir(parents=True, exist_ok=True)
            cfg.input.write_text(up.getvalue().decode() if up else text)
            st.success(f"Saved to {cfg.input}")
    else:
        st.subheader("Existing bundles")
        st.caption("Every *.js in the folder is a bundle; a source map next to it (<file>.js.map) gives ground truth.")
        if cfg.input.is_dir():
            files = sorted(cfg.input.rglob("*.js"))
            st.write(f"{len(files)} bundle(s) in `{cfg.input}`, "
                     f"{sum(1 for f in files if f.with_name(f.name + '.map').exists())} with source map")
            st.dataframe(pd.DataFrame({"file": [str(f.relative_to(cfg.input)) for f in files[:500]]}),
                         **WIDE, height=300)
        else:
            st.warning(f"Folder not found: {cfg.input}")

# ----------------------------------------------------------------------------- run
with tab_run:
    left, right = st.columns([1, 2])
    with left:
        st.subheader("Batch")
        st.caption("Each step over all inputs, then the next step.")
        steps_sel = st.multiselect("Steps", ["bundle", "deps", "index", "detect", "evaluate"],
                                   default=["bundle", "deps", "index", "detect", "evaluate"])
        force = st.checkbox("Re-run detection for all bundles")
        if st.button("Run batch", disabled=BUSY or not steps_sel, type="primary"):
            launch(cfg, ["batch", "--steps", ",".join(steps_sel)] + (["--force-detect"] if force else []))
            st.rerun()

        st.subheader("Stream")
        st.caption("One bundle at a time through all steps; scratch data is deleted after each bundle. "
                   "Keeps bundle, source map, fingerprints, results and the shared index. Resumable.")
        retry = st.checkbox("Retry failed bundles")
        if st.button("Start stream", disabled=BUSY, type="primary"):
            launch(cfg, ["stream"] + (["--retry-failed"] if retry else []))
            st.rerun()

        st.subheader("Control")
        c1, c2 = st.columns(2)
        if c1.button("Stop after current bundle", disabled=not pid):
            (cfg.work / "STOP").touch()
            st.toast("Stop requested")
        if c2.button("Kill now", disabled=not pid):
            try:
                os.killpg(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            st.rerun()
        if st.button("Evaluate now", disabled=BUSY):
            launch(cfg, ["evaluate"])
            st.rerun()

    with right:
        st.subheader("Progress")
        if status:
            if status.get("mode") == "stream" and status.get("total"):
                st.progress(min(1.0, status.get("done", 0) / max(1, status["total"])),
                            text=f"{status.get('done', 0)} / {status['total']} bundles")
            st.write({k: status.get(k) for k in ("mode", "state", "step", "current", "updated")})
            if status.get("error"):
                st.error(status["error"])
        stream_file = cfg.work / "stream.jsonl"
        if stream_file.exists():
            recs = [json.loads(line) for line in stream_file.read_text().splitlines() if line.strip()]
            if recs:
                df = pd.DataFrame([{"bundle": r["id"], "status": r["status"], "seconds": r.get("seconds"),
                                    "newly indexed": len(r.get("indexed_now") or []),
                                    "failed at": r.get("step", ""), "error": (r.get("error") or "")[:120]}
                                   for r in recs[::-1][:200]])
                st.caption("Stream feed (newest first)")
                st.dataframe(df, **WIDE, height=250)
        st.caption("Log")
        st.code(tail(cfg.logs_dir / "pipeline.log", 150) or "(no log yet)", language="text")
        auto = st.checkbox("Auto-refresh every 3 s", value=bool(pid), key="auto_refresh")

# ----------------------------------------------------------------------------- results
with tab_results:
    df = load_results(cfg)
    if df.empty:
        st.info("No results yet.")
    else:
        c1, c2, c3 = st.columns(3)
        mode_f = c1.multiselect("Mode", sorted(df["mode"].unique()), default=sorted(df["mode"].unique()))
        status_f = c2.multiselect("Status", sorted(df["status"].unique()), default=sorted(df["status"].unique()))
        search = c3.text_input("Filter bundle / package")
        view = df[df["mode"].isin(mode_f) & df["status"].isin(status_f)]
        if search:
            view = view[view["bundle"].str.contains(search, case=False) | view["package"].str.contains(search, case=False)]
        st.dataframe(view, **WIDE, height=380)
        st.download_button("Download table (CSV)", view.to_csv(index=False), "aletheia-results.csv")

        st.subheader("Similarity per version")
        b = st.selectbox("Bundle", sorted(df["bundle"].unique()))
        m = st.radio("Mode", [x for x in MODES if x in df["mode"].unique()], horizontal=True)
        r = read_json(cfg.bundles_dir / b / f"result.{m}.json", {})
        sims = r.get("similarities", {})
        if r.get("noCompartments") and m == "compartments":
            st.warning(f"No compartments: {r.get('reason', '')}")
        if sims:
            pkg = st.selectbox("Package", sorted(sims))

            def vkey(v):
                try:
                    return tuple(int(x) for x in v.split("."))
                except ValueError:
                    return (0,)

            data = sorted(sims[pkg].items(), key=lambda kv: vkey(kv[0]))
            chart = pd.DataFrame({"version": [v for v, _ in data],
                                  "score": [s["covered"] / s["leftTotal"] if s["leftTotal"] else 0 for _, s in data]})
            st.bar_chart(chart, x="version", y="score")
            st.caption("score = shared fingerprints / fingerprints of the query (the notebooks' metric)")

# ----------------------------------------------------------------------------- metrics
with tab_metrics:
    metrics = read_json(cfg.results_dir / "metrics.json")
    if not metrics:
        st.info("No metrics yet. Run the evaluate step (or 'Evaluate now').")
    else:
        rows = []
        for mode in MODES:
            s = metrics.get(mode)
            if not s:
                continue
            f = lambda xs, suf="%": " / ".join("–" if x is None else f"{x}{suf}" for x in xs)  # noqa: E731
            rows.append({"mode": mode, "bundles": s["bundles"], "instances": s["instances"], "packages": s["packages"],
                         "correct maj/min/patch": f(s["correct_major_minor_patch"]),
                         "correct by pkg": f(s["correct_by_pkg_major_minor_patch"]),
                         "mean error": f(s["mean_error_major_minor_patch"], ""),
                         "correct & unique": f"{s.get('correct_and_unique_pct')}%",
                         "mean tied versions": s.get("mean_tied_versions"),
                         "median tied versions": s.get("median_tied_versions"),
                         "Q1 tied (median of lower half)": (s.get("tied_versions") or {}).get("q1_lower_half_median"),
                         "Q3 tied (median of upper half)": (s.get("tied_versions") or {}).get("q3_upper_half_median"),
                         "skipped (true version not indexed)": s["skipped_not_indexed"],
                         "bundles without compartments": s["bundles_without_compartments"]})
        st.dataframe(pd.DataFrame(rows), **WIDE)
        st.subheader("Tied versions")
        st.caption("Per detected package instance: how many versions share the top score (1 = a single answer). "
                   "Lower / upper half = the instances below / above the median; their medians are Q1 / Q3.")
        for mode in MODES:
            t = (metrics.get(mode) or {}).get("tied_versions")
            if not t:
                continue
            st.markdown(f"**{mode}** · {t['n']} instances · range {t['min']}–{t['max']}")
            m = st.columns(5)
            m[0].metric("Mean", t["mean"])
            m[1].metric("Median", t["median"])
            m[2].metric("Median of lower half (Q1)", t["q1_lower_half_median"])
            m[3].metric("Median of upper half (Q3)", t["q3_upper_half_median"])
            m[4].metric("IQR (Q3 − Q1)", t["iqr"])

        st.subheader("Random split into equal parts")
        st.caption("The evaluated bundles are shuffled with the seed and dealt into equal parts; each part is "
                   "evaluated on its own with the same metric. The same bundles are used for both modes. "
                   "A different seed gives a different random split.")
        c1, c2, _ = st.columns([1, 1, 3])
        n_parts = c1.number_input("Parts", min_value=2, max_value=10, value=3, step=1, key="split_parts")
        seed = c2.number_input("Seed", min_value=0, value=0, step=1, key="split_seed")
        split = evaluate_random_parts(cfg, int(n_parts), int(seed))
        st.markdown(f"{split['bundles']} bundles → parts of "
                    f"{', '.join(str(len(g['bundle_ids'])) for g in split['groups'])}")
        pct = lambda xs: " / ".join("–" if x is None else f"{x}%" for x in xs)  # noqa: E731
        split_rows = []
        for mode in MODES:
            for g in split["groups"]:
                s_ = g["modes"].get(mode)
                if not s_:
                    continue
                t = s_.get("tied_versions") or {}
                split_rows.append({"mode": mode, "part": g["part"], "bundles": s_["bundles"],
                                   "instances": s_["instances"],
                                   "correct maj/min/patch": pct(s_["correct_major_minor_patch"]),
                                   "correct by pkg": pct(s_["correct_by_pkg_major_minor_patch"]),
                                   "correct & unique": f"{s_['correct_and_unique_pct']}%",
                                   "mean tied": t.get("mean"), "median tied": t.get("median"),
                                   "Q1 (lower-half median)": t.get("q1_lower_half_median"),
                                   "Q3 (upper-half median)": t.get("q3_upper_half_median"),
                                   "max tied": t.get("max")})
        st.dataframe(pd.DataFrame(split_rows), hide_index=True, **WIDE)
        spread = []
        for mode in MODES:
            pp = [g["modes"][mode]["correct_major_minor_patch"][2] for g in split["groups"] if mode in g["modes"]]
            pp = [x for x in pp if x is not None]
            if pp:
                spread.append({"mode": mode, "patch-correct min": f"{min(pp)}%", "patch-correct max": f"{max(pp)}%",
                               "spread (pp)": round(max(pp) - min(pp), 2)})
        st.dataframe(pd.DataFrame(spread), hide_index=True, **WIDE)
        with st.expander("Bundles in each part"):
            for g in split["groups"]:
                st.markdown(f"**Part {g['part']}** ({len(g['bundle_ids'])}): " + ", ".join(g["bundle_ids"]))
        st.caption(metrics.get("_note", ""))
        st.json(metrics.get("_settings", {}))
        c1, c2 = st.columns(2)
        c1.download_button("metrics.json", json.dumps(metrics, indent=2), "metrics.json")
        det = cfg.results_dir / "detections.csv"
        if det.exists():
            c2.download_button("detections.csv (per package instance)", det.read_text(), "detections.csv")

# ----------------------------------------------------------------------------- storage
with tab_storage:
    man = read_json(cfg.index_dir / "_manifest.json", {}) or {}
    pk = man.get("packages", {})
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Index", human(dir_size(cfg.index_dir)))
    c2.metric("Bundles (kept)", human(dir_size(cfg.bundles_dir)))
    c3.metric("Scratch", human(dir_size(cfg.tmp_dir)))
    c4.metric("Indexed packages", len(pk))
    if pk:
        st.dataframe(pd.DataFrame([{"package": p, "versions": len(e.get("versions", [])),
                                    "not indexable": ", ".join(e.get("unavailable", [])), "built": e.get("built_at")}
                                   for p, e in sorted(pk.items())]), **WIDE, height=400)

# ----------------------------------------------------------------------------- auto refresh (after all tabs render)
if (st.session_state.get("auto_refresh") or st.session_state.get("auto_refresh_top")) and pid:
    time.sleep(3)
    st.rerun()
