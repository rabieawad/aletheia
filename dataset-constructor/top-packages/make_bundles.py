"""Build the lab bundles: one webpack bundle per package, made by the authors' generate_bundles.py.

    export PATH=$PWD/.deps/node/bin:$PATH
    python dataset-constructor/top-packages/make_bundles.py detection-methods/aletheia/configs/top-50/aletheia.yaml

Reads from the Aletheia config: input_path (one "name@x.y.z" per line) and bundles_path (output).
For each package it writes <bundles_path>/<name>@<version>/ bundle.js, bundle.js.map, meta.json.
Packages already built are skipped, so the script can be rerun.

Per package:
  1. generate_bundles.py (unchanged copy of the original) bundles the newest version it finds in NPM_DIR,
     using only the folder names. So NPM_DIR gets one empty folder "<name>@<version>".
  2. It writes bundle-0000.js + bundle-0000.js.map. We move them into the package's folder.
  3. extract_deps.mjs (the authors' fetchPnpmVersions/fetchNpmLibraries from identify.mjs) reads the
     source map and gives the ground truth: every package@version with code in the bundle -> meta.json.

One change to the original's behaviour: it installs the newest webpack, whose output (>= 5.104) Aletheia's own
compartment detector rejects. bin/pnpm pins that one install to webpack 5.99.5 (config key webpack_version).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def main(config_file):
    config_file = Path(config_file).resolve()
    cfg = yaml.safe_load(config_file.read_text())
    packages = config_file.parent / cfg["input_path"]
    bundles = config_file.parent / cfg["bundles_path"]

    env = dict(os.environ)
    env["PATH"] = f"{HERE / 'bin'}:{env['PATH']}"  # bin/pnpm: pins webpack, passes everything else on
    env["ALETHEIA_REAL_PNPM"] = shutil.which("pnpm")
    env["ALETHEIA_WEBPACK_VERSION"] = cfg.get("webpack_version", "5.99.5")
    env["ALETHEIA_WEBPACK_CLI_VERSION"] = cfg.get("webpack_cli_version", "6.0.1")

    for line in packages.read_text().splitlines():
        spec = line.split("#")[0].strip()  # "name@version", e.g. "@floating-ui/dom@1.8.0"
        if not spec:
            continue
        name, version = spec.rsplit("@", 1)
        bundle_id = f"{name.replace('/', '+')}@{version}"  # folder name, as the original scripts write it
        target = bundles / bundle_id
        if (target / "meta.json").exists():
            continue

        with tempfile.TemporaryDirectory() as tmp:
            npm_dir, out = Path(tmp, "npm"), Path(tmp, "out")
            (npm_dir / bundle_id).mkdir(parents=True)
            out.mkdir()
            subprocess.run([sys.executable, "generate_bundles.py", "-o", out, "-1", "-n", "1", "-p", "1"],
                           cwd=HERE, env={**env, "NPM_DIR": str(npm_dir)})
            js, smap = out / "bundle-0000.js", out / "bundle-0000.js.map"
            if not (js.exists() and js.stat().st_size > 0 and smap.exists()):
                print("FAILED", spec)
                continue
            target.mkdir(parents=True, exist_ok=True)
            shutil.move(js, target / "bundle.js")
            shutil.move(smap, target / "bundle.js.map")

        deps = subprocess.run(["node", HERE / "extract_deps.mjs", target / "bundle.js.map"],
                              capture_output=True, text=True, check=True).stdout
        meta = {"id": bundle_id, "package": name, "version": version, "source": "package", **json.loads(deps)}
        (target / "meta.json").write_text(json.dumps(meta))
        print("ok", spec)

    shutil.rmtree("/tmp/.pnpm-store", ignore_errors=True)  # pnpm cache, path hard-coded in the original


if __name__ == "__main__":
    main(sys.argv[1])
