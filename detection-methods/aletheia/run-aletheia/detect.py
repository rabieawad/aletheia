#!/usr/bin/env python3
"""Version detection for every bundle in <work>/bundles, against the fingerprint index (both of Aletheia's modes).

  python detection-methods/aletheia/run-aletheia/detect.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--bundles id1,id2] [--force]

Per bundle: compartments (the ORIGINAL identify_bundler / identify_compartments), the query (optionally transpiled,
config query_transpile), its fingerprints (fingerprints.json), and the matching against the index with dolospy
(aletheia_runner/detect.py) -> result.<mode>.json. Bundles already detected with the same settings are skipped.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aletheia_runner.config import bundle_dir, load_config  # noqa: E402
from aletheia_runner.detect import IndexCache, compartments, detect, drop_compartments, queries, write_fingerprints  # noqa: E402
from aletheia_runner.util import load_dolospy, log, read_json, setup_logging  # noqa: E402


def detect_bundle(cfg, bid: str, cache: IndexCache) -> dict:
    meta = read_json(bundle_dir(cfg, bid) / "meta.json", {})
    comp = compartments(cfg, bid)
    q = queries(cfg, bid, comp)
    write_fingerprints(cfg, bid, q, cache.dolospy)
    out = {m: detect(cfg, bid, m, meta, comp, cache, q) for m in cfg.modes}
    if not cfg.keep_compartments:
        drop_compartments(cfg, bid)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    ap.add_argument("--bundles", default="", help="comma-separated bundle ids (default: all)")
    ap.add_argument("--force", action="store_true", help="detect again even if results exist")
    a = ap.parse_args()
    cfg = load_config(a.config)
    cfg.ensure_dirs()
    setup_logging(cfg)
    ids = [b.strip() for b in a.bundles.split(",") if b.strip()] or \
        sorted(d.name for d in cfg.bundles_dir.iterdir() if (d / "bundle.js").exists())
    cache = IndexCache(cfg, load_dolospy(cfg))
    failed = 0
    for i, bid in enumerate(ids, 1):
        if not a.force and all((read_json(cfg.detections_dir / bid / f"result.{m}.json", {}) or {}).get("queryTranspiled")
                               == cfg.query_transpile for m in cfg.modes):
            continue  # already detected with the same settings
        try:
            detect_bundle(cfg, bid, cache)
        except Exception as e:
            failed += 1
            log.error("Detection failed for %s: %s", bid, e)
        if i % 50 == 0:
            log.info("Detected %d/%d", i, len(ids))
    log.info("Done: %d bundle(s), %d failed", len(ids), failed)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
