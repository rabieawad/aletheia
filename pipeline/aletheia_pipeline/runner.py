"""Batch and streaming orchestration."""
from __future__ import annotations

import datetime
import json
import time
import traceback

from . import steps
from .config import Config
from .detect import IndexCache, detect
from .evaluate import evaluate, format_table
from .util import dir_size, load_dolospy, log, read_json, write_json

BATCH_STEPS = ("bundle", "deps", "index", "detect", "evaluate")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def stop_requested(cfg: Config) -> bool:
    return (cfg.work / "STOP").exists()


def _status(cfg: Config, **kw):
    st = read_json(cfg.work / "status.json", {}) or {}
    st.update(kw, updated=_now())
    write_json(cfg.work / "status.json", st)


def list_items(cfg: Config) -> list[dict]:
    """Inputs as work items: {"id", "kind", ...}."""
    if cfg.input_type == "packages":
        return [{"id": steps.package_bundle_id(n, v), "kind": "package", "name": n, "version": v}
                for n, v in steps.read_package_inputs(cfg)]
    return [{"id": bid, "kind": "bundle", "js": str(js), "map": str(m) if m else None}
            for bid, js, m in steps.read_bundle_inputs(cfg)]


def _materialise(cfg: Config, items: list[dict]) -> dict[str, str]:
    """Make sure each item has bundles/<id>/bundle.js. Returns {id: ok|failed}."""
    status = {}
    to_bundle = []
    for it in items:
        if steps.is_bundled(cfg, it["id"]):
            status[it["id"]] = "ok"
        elif it["kind"] == "package":
            to_bundle.append((it["name"], it["version"]))
        else:
            from pathlib import Path
            steps.import_bundle(cfg, it["id"], Path(it["js"]), Path(it["map"]) if it["map"] else None)
            status[it["id"]] = "ok"
    if to_bundle:
        status.update(steps.bundle_packages(cfg, to_bundle))
    return status


def _detect_bundle(cfg: Config, bid: str, cache: IndexCache, modes) -> dict:
    meta = read_json(steps.bundle_dir(cfg, bid) / "meta.json", {})
    comp = steps.compartments(cfg, bid)
    q = steps.queries(cfg, bid, comp)
    steps.write_fingerprints(cfg, bid, q, cache.dolospy)
    out = {m: detect(cfg, bid, m, meta, comp, cache, q) for m in modes}
    if cfg.extract_units:  # extension: embedding units of the bundle; never affects detection
        from .units import extract_bundles
        extract_bundles(cfg, [bid])
    if not cfg.keep_compartments:
        steps.drop_compartments(cfg, bid)
    return out


# =====================================================================================
# Batch mode: every step over all inputs, then the next step
# =====================================================================================
def run_batch(cfg: Config, which=BATCH_STEPS, force_detect: bool = False):
    cfg.ensure_dirs()
    (cfg.work / "STOP").unlink(missing_ok=True)
    _status(cfg, mode="batch", state="running", step=None, started=_now())
    items = list_items(cfg)
    log.info("Batch: %d input(s), steps=%s, modes=%s", len(items), ",".join(which), ",".join(cfg.modes))
    pre = steps.Preprocessor(cfg)
    try:
        if "bundle" in which:
            _status(cfg, step="bundle")
            st = _materialise(cfg, items)
            log.info("Bundled: %d ok, %d failed", sum(v == "ok" for v in st.values()),
                     sum(v != "ok" for v in st.values()))
        ids = [it["id"] for it in items if steps.is_bundled(cfg, it["id"])]

        if "deps" in which:
            _status(cfg, step="deps")
            for bid in ids:
                if "groundTruth" not in read_json(steps.bundle_dir(cfg, bid) / "meta.json", {}):
                    steps.extract_deps(cfg, bid)

        if "index" in which:
            _status(cfg, step="index")
            req: dict[str, set] = {}
            for bid in ids:
                meta = read_json(steps.bundle_dir(cfg, bid) / "meta.json", {})
                comp_pkgs = []
                if "compartments" in cfg.modes:
                    comp_pkgs = list(steps.compartments(cfg, bid).get("packages", {}))
                for pkg, vers in steps.index_requirements(meta, comp_pkgs).items():
                    req.setdefault(pkg, set()).update(vers)
            steps.ensure_index(cfg, req, pre)

        if "detect" in which:
            _status(cfg, step="detect")
            cache = IndexCache(cfg, load_dolospy(cfg))
            for i, bid in enumerate(ids, 1):
                if stop_requested(cfg):
                    log.info("Stop requested")
                    break
                if not force_detect and all(
                        (read_json(steps.bundle_dir(cfg, bid) / f"result.{m}.json", {}) or {}).get("queryTranspiled")
                        == cfg.query_transpile for m in cfg.modes):
                    continue  # already detected with the same settings
                try:
                    _detect_bundle(cfg, bid, cache, cfg.modes)
                except Exception as e:
                    log.error("Detection failed for %s: %s", bid, e)
                if i % 50 == 0:
                    log.info("Detected %d/%d", i, len(ids))

        if "evaluate" in which:
            _status(cfg, step="evaluate")
            summary = evaluate(cfg)
            log.info("Metrics\n%s", format_table(summary))
        _status(cfg, state="finished", step=None)
    except Exception:
        _status(cfg, state="error", error=traceback.format_exc()[-2000:])
        raise
    finally:
        pre.stop()
        if not cfg.keep_mirror:
            steps.cleanup_scratch(cfg)


# =====================================================================================
# Streaming mode: one bundle at a time through every step, then delete its scratch data
# =====================================================================================
def stream_log_path(cfg: Config):
    return cfg.work / "stream.jsonl"


def stream_done(cfg: Config) -> dict:
    done = {}
    p = stream_log_path(cfg)
    if p.exists():
        for line in p.read_text().splitlines():
            try:
                rec = json.loads(line)
                done[rec["id"]] = rec
            except (json.JSONDecodeError, KeyError):
                pass
    return done


def _stream_record(cfg: Config, rec: dict):
    with open(stream_log_path(cfg), "a") as f:
        f.write(json.dumps(rec) + "\n")


def run_stream(cfg: Config, retry_failed: bool = False):
    cfg.ensure_dirs()
    (cfg.work / "STOP").unlink(missing_ok=True)
    steps.cleanup_scratch(cfg)  # leftovers from an interrupted run
    items = list_items(cfg)
    done = stream_done(cfg)
    queue = [it for it in items if it["id"] not in done or (retry_failed and done[it["id"]]["status"] != "done")]
    log.info("Stream: %d input(s), %d already processed, %d queued", len(items), len(items) - len(queue), len(queue))
    _status(cfg, mode="stream", state="running", total=len(items), done=len(items) - len(queue), current=None,
            step=None, started=_now())

    pre = steps.Preprocessor(cfg)
    cache = None
    processed = 0
    try:
        for it in queue:
            if stop_requested(cfg):
                log.info("Stop requested, halting before %s", it["id"])
                break
            bid, t0, step = it["id"], time.time(), "bundle"
            rec = {"id": bid, "started": _now()}
            try:
                _status(cfg, current=bid, step="bundle")
                if _materialise(cfg, [it]).get(bid) != "ok":
                    raise RuntimeError("bundling failed")

                step = "deps"
                _status(cfg, step=step)
                meta = steps.extract_deps(cfg, bid)

                step = "index"
                _status(cfg, step=step)
                comp_pkgs = list(steps.compartments(cfg, bid).get("packages", {})) if "compartments" in cfg.modes else []
                rec["indexed_now"] = steps.ensure_index(cfg, steps.index_requirements(meta, comp_pkgs), pre)

                step = "detect"
                _status(cfg, step=step)
                if cache is None:
                    cache = IndexCache(cfg, load_dolospy(cfg))
                else:
                    for pkg in rec["indexed_now"]:  # re-indexed packages must be reloaded
                        cache.cache.pop(pkg, None)
                res = _detect_bundle(cfg, bid, cache, cfg.modes)
                rec.update(status="done", detected={m: r.get("detected", {}) for m, r in res.items()})
            except Exception as e:
                log.error("Stream: %s failed at %s: %s", bid, step, e)
                rec.update(status="failed", step=step, error=str(e)[-1000:])
            finally:
                step = "cleanup"
                steps.drop_compartments(cfg, bid)
                steps.cleanup_scratch(cfg)
                rec.update(seconds=round(time.time() - t0, 1), finished=_now())
                _stream_record(cfg, rec)
                processed += 1
                st = read_json(cfg.work / "status.json", {})
                _status(cfg, done=st.get("done", 0) + 1, step=None,
                        disk={"index": dir_size(cfg.index_dir), "bundles": dir_size(cfg.bundles_dir),
                              "scratch": dir_size(cfg.tmp_dir)})
            if cfg.evaluate_every and processed % cfg.evaluate_every == 0:
                _safe_evaluate(cfg)
        _safe_evaluate(cfg)
        _status(cfg, state="stopped" if stop_requested(cfg) else "finished", current=None, step=None)
    except Exception:
        _status(cfg, state="error", error=traceback.format_exc()[-2000:])
        raise
    finally:
        pre.stop()
        steps.cleanup_scratch(cfg)


def _safe_evaluate(cfg: Config):
    try:
        summary = evaluate(cfg)
        log.info("Metrics\n%s", format_table(summary))
    except Exception as e:
        log.warning("Evaluation failed: %s", e)
