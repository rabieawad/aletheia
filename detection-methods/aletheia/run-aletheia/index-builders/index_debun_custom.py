"""Build the CDN / GitHub / repaired parts of the DEBUN index: pseudo-bundles and fingerprints of versions whose
files were selected OUTSIDE Aletheia's fileSelector() (a selection file from dataset-constructor/debun/dependency-downloader/bridge/
select_cdn.py / select_github.py / select_repair.py). Index only: the files were downloaded before
(dataset-constructor/debun/dependency-downloader/download_cdn.py, download_github.py); the units come from the recorded file selection
(dataset-constructor/debun/units-builder/unify_units.py).

Only the file selection is replaced; everything else is the standard pipeline, unchanged:
  1. each version folder is hard-linked into <work>/tmp/staging/<pkg>@<version>/ (as npm_mirror.py lays it out)
  2. its selection is written to <work>/selection-override/<pkg>/<version>.json
  3. the ORIGINAL preprocessor server runs with ALETHEIA_SELECTION_OVERRIDE set: detection-methods/aletheia/run-aletheia/helpers/file-selector-capture.mjs
     returns the override's files instead of calling fileSelector(); the original readDir() wraps them,
     rewriteImports(), swc minify -> pseudo-bundle (saved to <work>/pseudobundles/)
  4. the ORIGINAL dolospy preindexer fingerprints them (k, w of config.yaml) -> <work>/index/<pkg>.index.json
  5. the record of every pseudo-bundle's files -> <work>/selected-files/ (selected_by "override", with method/by/rule)
<work> = detection-methods/aletheia/indexes/debun/sources/<name> (one per source: cdn, github, repair), so the npm part
(sources/npm/) and the merged index (indexes/debun/fingerprints/index/) are never written.

Usage (repository root):
  .venv/bin/python detection-methods/aletheia/run-aletheia/index-builders/index_debun_custom.py <selection.json> <name>
"""
import dataclasses
import datetime
import json
import os
import shutil
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]          # run-aletheia/
REPO = RUN.parents[2]
SOURCES = RUN.parent / "indexes/debun/sources"
sys.path.insert(0, str(RUN))
os.environ["PATH"] = str(REPO / ".deps/node/bin") + os.pathsep + os.environ.get("PATH", "")
from aletheia_runner import index as steps  # noqa: E402
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.util import base_env, clear_dir, fs_name, log, run, setup_logging, write_json  # noqa: E402


def main(sel_file: str, work_name: str) -> int:
    cfg = load_config(str(RUN.parent / "configs/debun/aletheia.yaml"))
    cfg = cfg.with_work_dir(str(SOURCES / work_name))
    cfg.ensure_dirs()
    setup_logging(cfg)
    # an entry either brings its own files (selection override) or asks for the ORIGINAL fileSelector()
    # ("use_file_selector": true, e.g. when only the unpacking had to be bridged)
    entries = [e for e in json.loads(Path(sel_file).read_text()) if e.get("files") or e.get("use_file_selector")]
    log.info("custom index: %d version(s) with a selection from %s -> %s", len(entries), sel_file, cfg.work)

    over = cfg.work / "selection-override"
    clear_dir(cfg.staging_dir)
    for e in entries:
        name = f"{fs_name(e['package'])}@{e['version']}"
        shutil.copytree(e["source_dir"], cfg.staging_dir / name, copy_function=steps._link_or_copy)
        if e.get("use_file_selector"):
            continue
        o = over / fs_name(e["package"]) / f"{e['version']}.json"
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(json.dumps({k: e.get(k) for k in ("files", "method", "by", "rule", "note", "source",
                                                       "source_dir", "source_version")}, indent=1))

    os.environ["ALETHEIA_SELECTION_OVERRIDE"] = str(over)
    pre = steps.Preprocessor(cfg)
    try:
        pre.start()
        env = dict(base_env(cfg), NPM_DIR=str(cfg.staging_dir), INDEX_DIR=str(cfg.index_dir))
        cp = run([sys.executable, "-m", "dolospy", "preindexer",
                  "--preprocessor-url", f"http://localhost:{cfg.preprocessor_port}/preprocess",
                  "--worker", cfg.n_workers, "-k", cfg.k, "-w", cfg.w, "--log-level", "INFO"],
                 cwd=cfg.tmp_dir, env=env, check=False, name="dolospy")
        if cp.returncode != 0 and "StatisticsError" not in cp.stdout:
            raise RuntimeError("dolospy preindexer failed; see logs/pipeline.log")
    finally:
        pre.stop()

    want: dict[str, set] = {}
    for e in entries:
        want.setdefault(e["package"], set()).add(e["version"])
    man = steps.load_manifest(cfg)
    man["k"], man["w"] = cfg.k, cfg.w
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    for pkg, vers in want.items():
        idx = cfg.index_dir / f"{fs_name(pkg)}.index.json"
        got = steps._index_versions(idx)
        man["packages"][pkg] = {"versions": got, "unavailable": sorted(vers - set(got)), "built_at": now,
                                "file": idx.name if idx.exists() else None, "selection": "override"}
    write_json(steps.manifest_path(cfg), man)
    steps.selection_report(cfg)
    indexed = {p: man["packages"][p]["versions"] for p in want if man["packages"][p]["versions"]}
    clear_dir(cfg.staging_dir)
    n = sum(len(v) for v in indexed.values())
    log.info("custom index: %d of %d version(s) indexed in %s", n, len(entries), cfg.index_dir)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    raise SystemExit(main(sys.argv[1], sys.argv[2]))
