"""ARCHIVE (replaced by make_bundles.py; kept for the bundler-variant experiment scripts). Lab bundles: one bundle per package, built by the ORIGINAL generate_bundles.py (pnpm + webpack, with source maps;
an unchanged copy sits next to this file: dataset-constructor/top-packages/generate_bundles.py),
and their ground truth from the source map (dataset-constructor/top-packages/extract_deps.mjs, copied from identify.mjs).

    python dataset-constructor/top-packages/archive/make_bundle__archive.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml [--deps-only]

Input: config input_path (input_type "packages": one "name" or "name@x.y.z" per line; "bundles": a folder of
existing .js + .js.map). Output: <work>/bundles/<id>/ bundle.js, bundle.js.map, meta.json (groundTruth, npmLibraries).
"""
from __future__ import annotations

import argparse
import ast
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parents[1]  # top-packages/ (generate_bundles.py, extract_deps.mjs); this file is in archive/
sys.path.insert(0, str(HERE.parents[1] / "detection-methods/aletheia/run-aletheia"))
from aletheia_runner.config import Config, bundle_dir, load_config  # noqa: E402
from aletheia_runner.util import (  # noqa: E402
    bundling_env, clear_dir, fs_name, is_plain_version, log, read_json, run, setup_logging, split_pkg_version,
    write_json,
)

META_CSV = Path("/tmp/lab-bundles-meta.csv")  # hard-coded in the original generate_bundles.py


PNPM_STORE = Path("/tmp/.pnpm-store")  # hard-coded in the original generate_bundles.py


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


def is_bundled(cfg: Config, bid: str) -> bool:
    p = bundle_dir(cfg, bid) / "bundle.js"
    return p.exists() and p.stat().st_size > 0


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
        # generate_bundles.py here is a byte-for-byte copy of the original (checked by check_original_unchanged.py).
        # "-n -1" cannot be parsed by the original argparse setup ("-1" is also a flag), so pass the count.
        run([sys.executable, "generate_bundles.py", "-o", out, "-1", "-n", len(r), "-p", 1],
            cwd=HERE, env=env, check=False, name="generate_bundles")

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


def extract_deps(cfg: Config, bid: str) -> dict:
    d = bundle_dir(cfg, bid)
    meta = read_json(d / "meta.json", {"id": bid})
    smap = d / "bundle.js.map"
    if smap.exists():
        cp = subprocess.run(["node", HERE / "extract_deps.mjs", smap], capture_output=True, text=True, check=True)
        deps = json.loads(cp.stdout)
    else:
        deps = {"groundTruth": [], "npmLibraries": []}
    meta.update(deps)
    write_json(d / "meta.json", meta)
    return meta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    ap.add_argument("--deps-only", action="store_true", help="only (re)write the ground truth of existing bundles")
    a = ap.parse_args()
    cfg = load_config(a.config)
    cfg.ensure_dirs()
    setup_logging(cfg)
    if cfg.input_type == "packages":
        items = [(package_bundle_id(n, v), n, v) for n, v in read_package_inputs(cfg)]
        if not a.deps_only:
            todo = [(n, v) for bid, n, v in items if not is_bundled(cfg, bid)]
            st = bundle_packages(cfg, todo) if todo else {}
            log.info("Bundled: %d ok, %d failed, %d already there", sum(v == "ok" for v in st.values()),
                     sum(v != "ok" for v in st.values()), len(items) - len(todo))
            shutil.rmtree(PNPM_STORE, ignore_errors=True)
        ids = [bid for bid, _, _ in items]
    else:
        ids = []
        for bid, js, smap in read_bundle_inputs(cfg):
            if not is_bundled(cfg, bid) and not a.deps_only:
                import_bundle(cfg, bid, js, smap)
            ids.append(bid)
    done = 0
    for bid in ids:
        if is_bundled(cfg, bid) and (a.deps_only or "groundTruth" not in read_json(bundle_dir(cfg, bid) / "meta.json", {})):
            extract_deps(cfg, bid)
            done += 1
    log.info("Ground truth written for %d bundle(s)", done)


if __name__ == "__main__":
    main()
