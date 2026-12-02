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

from aletheia_pipeline.config import MODES, Config, load_config, save_config  # noqa: E402
from aletheia_pipeline.util import dir_size, read_json  # noqa: E402

RUN_PY = PIPELINE / "run.py"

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


# ----------------------------------------------------------------------------- sidebar: config
st.sidebar.title("Aletheia pipeline")
st.session_state.setdefault("config_path", ARGS.config)
st.sidebar.text_input("Config file", key="config_path")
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
    if st.form_submit_button("Save settings"):
        for key, val in dict(input_type=input_type, input_path=input_path, work_dir=work_dir, modes=modes or list(MODES),
                             query_transpile=query_transpile, k=int(k), w=int(w), workers=int(workers),
                             preprocessor_port=int(port), npm_registry=registry, webpack_version=webpack,
                             max_versions_per_package=int(maxv), evaluate_every=int(evaluate_every),
                             keep_mirror=keep_mirror).items():
            setattr(cfg, key, val)
        save_config(cfg, cfg.config_path)
        st.sidebar.success("Saved")
        st.rerun()

pid = running_pid(cfg)
status = read_json(cfg.work / "status.json", {}) or {}
if pid:
    st.sidebar.success(f"Running: {status.get('mode', '?')} (pid {pid})")
else:
    st.sidebar.info(f"Idle. Last run: {status.get('state', '—')}")

tab_input, tab_run, tab_results, tab_metrics, tab_storage = st.tabs(
    ["Input", "Run", "Results", "Metrics", "Storage"])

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
        if st.button("Run batch", disabled=bool(pid) or not steps_sel, type="primary"):
            launch(cfg, ["batch", "--steps", ",".join(steps_sel)] + (["--force-detect"] if force else []))
            st.rerun()

        st.subheader("Stream")
        st.caption("One bundle at a time through all steps; scratch data is deleted after each bundle. "
                   "Keeps bundle, source map, fingerprints, results and the shared index. Resumable.")
        retry = st.checkbox("Retry failed bundles")
        if st.button("Start stream", disabled=bool(pid), type="primary"):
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
        if st.button("Evaluate now", disabled=bool(pid)):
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
                         "skipped (true version not indexed)": s["skipped_not_indexed"],
                         "bundles without compartments": s["bundles_without_compartments"]})
        st.dataframe(pd.DataFrame(rows), **WIDE)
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
if st.session_state.get("auto_refresh") and pid:
    time.sleep(3)
    st.rerun()
