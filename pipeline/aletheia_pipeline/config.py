"""Configuration and directory layout."""
from __future__ import annotations

import dataclasses
import os
from pathlib import Path

import yaml

PIPELINE_DIR = Path(__file__).resolve().parent.parent  # .../pipeline
ROOT_DIR = PIPELINE_DIR.parent  # project root (contains aletheia-code/ and node_modules/)
ORIG_DIR = ROOT_DIR / "aletheia-code"
ORIG_SCRIPTS = ORIG_DIR / "scripts"
ORIG_EVAL = ORIG_DIR / "evaluation"
JS_DIR = PIPELINE_DIR / "js"
BIN_DIR = PIPELINE_DIR / "bin"
PY_DIR = PIPELINE_DIR / "py"

MODES = ("compartments", "no-compartments")


@dataclasses.dataclass
class Config:
    # --- input ---
    input_type: str = "packages"  # "packages" (list of npm packages to bundle) or "bundles" (existing .js + .js.map)
    input_path: str = "input/packages.txt"  # packages: text file, one "name" or "name@x.y.z" per line; bundles: directory
    work_dir: str = "work"

    # --- method parameters (paper defaults) ---
    k: int = 27
    w: int = 15
    modes: list = dataclasses.field(default_factory=lambda: list(MODES))

    # --- environment ---
    workers: int = 0  # <= 0: all CPU cores
    preprocessor_port: int = 55555
    preprocessor_load: float = 1.0  # ratio of preprocessor worker processes to CPU cores
    npm_registry: str = "https://registry.npmjs.com"  # original default; set e.g. https://registry.npmjs.org behind restrictive proxies
    # Lab evaluation ran 2025-04-11..14 (notebook timestamps); 5.98.0-5.99.5 give byte-identical bundles, 5.97.1 differs.
    webpack_version: str = "5.99.5"  # "latest" = original behaviour (breaks compartments from 5.104 on)
    webpack_cli_version: str = "6.0.1"
    deps_prefix: str = ""  # prefix with tree-sitter libs if not installed system-wide (set by setup/install.sh)

    # The published preprocessor calls an undefined wrapJson() for selected .json files, so those versions cannot
    # be indexed. True = provide the missing function (pipeline/js/alias-hook.mjs). False = published behaviour.
    define_wrapjson: bool = True

    # --- query side ---
    # False = published code (identify.mjs matches the untranspiled bundle/compartments).
    # True  = also run the original swc transpilation on the query, as §3.2 of the paper describes.
    query_transpile: bool = False

    # --- indexing ---
    max_versions_per_package: int = 0  # 0 = all versions (paper). >0 keeps the newest N plus any version a bundle needs.

    # --- downloads (extension; "original" = Aletheia's behaviour) ---
    download_source: str = "original"  # where the index step gets package versions from:
                                       # "original": Aletheia's npm_mirror.py into tmp/staging (skips failed versions
                                       #             silently, nothing kept unless keep_mirror)
                                       # "mirror":   download.py into the persistent mirror <download_dir>/mirror
                                       #             (resumable, retried, missing.txt); versions already there are
                                       #             NOT downloaded again; staging gets hard links to them
                                       # Both use the original local_version_fetcher.py for the version list.
    download_dir: str = ""  # "mirror" source: default <work_dir>/download
    redownload: str = "none"  # "mirror" source, before downloading what is missing: "none" = reuse what is there,
                              # "local" = check finished versions against their manifests, re-download damaged ones,
                              # "online" = download every version again and replace folders that differ
    download_workers: int = 8  # "mirror" source: tarballs downloaded at the same time
    keep_downloads: bool = True  # "mirror" source: False = delete a package's versions from the mirror once it is
                                 # indexed (a later run downloads them again if needed)

    # --- retention ---
    keep_mirror: bool = False  # keep tmp/staging (the package sources the index step used) after indexing
    keep_compartments: bool = False  # keep extracted compartment code (comp.json)
    save_pseudobundles: bool = True  # save every pseudo-bundle the preprocessor builds while indexing
                                     # (work/pseudobundles/<pkg>/<version>.js.gz; pipeline/js/bun-serve-capture.mjs)

    # --- extension: embedding units (pipeline/js/extract_units.mjs; does not change Aletheia's results) ---
    extract_units: bool = True  # while indexing, also extract each package's unique functions and useful
                                # outside-function code into work/units/<pkg>.units.jsonl, and while
                                # detecting, the same units of each bundle into work/bundle-units/
    units_files: str = "preprocessor"  # which files of a package the units come from:
                                   # "preprocessor": exactly the files the preprocessor put into each version's
                                   #   pseudo-bundle, from the record of its fileSelector() call
                                   #   (work/selected-files/, see record_file_selection); fileSelector() is not run
                                   #   again; units are extracted after indexing, only for indexed versions
                                   # "aletheia": the original fileSelector() called again by the unit extractor (it is
                                   #   not deterministic, so it can pick other files than the preprocessor did)
                                   # both -> js/extract_units_aletheia.mjs -> work/dataset/before-min/{packages,bundles}/
                                   # "readable": src/ > lib/ > esm/ (js/extract_units.mjs -> work/units/,
                                   #   work/bundle-units/); never overwrites the other two
    unit_kinds: list = dataclasses.field(default_factory=list)  # unit kinds to extract: function, object, array, regex, class,
                                                    # exports; empty = all. ["function"] = functions only (every
                                                    # function, inner ones included; each unique text once per
                                                    # package, with every occurrence in `where`)
    record_file_selection: bool = True  # record the files of every pseudo-bundle the preprocessor builds
                                        # (js/file-selector-capture.mjs -> work/selected-files/<pkg>/<version>.json:
                                        # paths, sizes, sha256); needed by units_files "preprocessor"
    minify_units: bool = True  # also write minified copies of the units (js/minify_units.mjs, Aletheia's swc
                               # settings; what gets embedded) to work/dataset/after-min/ (units_files aletheia) or
                               # work/units-min/, work/bundle-units-min/ (readable), right after each extraction
    units_overwrite: bool = False  # False = keep a package's existing units file (skip it); True = extract again
                                   # (index step and the `units` command; `units --force` = True)

    # --- streaming ---
    evaluate_every: int = 10  # re-compute metrics every N bundles in stream mode (0 = only at the end)

    config_path: str = ""

    # ---------- derived paths ----------
    def _abs(self, p: str) -> Path:
        p = Path(os.path.expanduser(p))
        if p.is_absolute():
            return p
        base = Path(self.config_path).resolve().parent if self.config_path else ROOT_DIR
        return (base / p).resolve()

    @property
    def work(self) -> Path:
        return self._abs(self.work_dir)

    @property
    def input(self) -> Path:
        return self._abs(self.input_path)

    @property
    def bundles_dir(self) -> Path:
        return self.work / "bundles"

    @property
    def index_dir(self) -> Path:
        return self.work / "index"

    @property
    def results_dir(self) -> Path:
        return self.work / "results"

    @property
    def tmp_dir(self) -> Path:
        return self.work / "tmp"

    @property
    def staging_dir(self) -> Path:  # NPM_DIR for indexing (package sources), emptied after use
        return self.tmp_dir / "staging"

    @property
    def pseudobundles_dir(self) -> Path:
        return self.work / "pseudobundles"

    @property
    def units_dir(self) -> Path:  # extension: embedding units per package
        # Aletheia's file selection: the unified dataset (work/dataset/README.md), not minified
        return self.work / ("dataset/before-min/packages" if self.units_files in ("aletheia", "preprocessor") else "units")

    @property
    def bundle_units_dir(self) -> Path:  # extension: embedding units per bundle (+ their originals)
        return self.work / ("dataset/before-min/bundles" if self.units_files in ("aletheia", "preprocessor") else "bundle-units")

    @property
    def units_min_dir(self) -> Path:  # extension: minified package units (embedded)
        return self.work / ("dataset/after-min/packages" if self.units_files in ("aletheia", "preprocessor") else "units-min")

    @property
    def bundle_units_min_dir(self) -> Path:  # extension: minified bundle units
        return self.work / ("dataset/after-min/bundles" if self.units_files in ("aletheia", "preprocessor") else "bundle-units-min")

    @property
    def selection_dir(self) -> Path:  # extension: record of the preprocessor's file selection per version
        return self.work / "selected-files"

    @property
    def original_download_root(self) -> Path:  # extension: record of the original npm_mirror.py downloads
        return self.work / "download-original"

    @property
    def download_root(self) -> Path:  # extension: persistent download (download.py): mirror/, state.jsonl, ...
        return self._abs(self.download_dir) if self.download_dir else self.work / "download"

    @property
    def logs_dir(self) -> Path:
        return self.work / "logs"

    @property
    def n_workers(self) -> int:
        return self.workers if self.workers > 0 else (os.cpu_count() or 1)

    def ensure_dirs(self):
        for d in (self.work, self.bundles_dir, self.index_dir, self.results_dir, self.tmp_dir, self.logs_dir):
            d.mkdir(parents=True, exist_ok=True)


def load_config(path: str | None) -> Config:
    data = {}
    if path and Path(path).exists():
        with open(path) as f:
            data = yaml.safe_load(f) or {}
    known = {f.name for f in dataclasses.fields(Config)}
    unknown = set(data) - known
    if unknown:
        raise ValueError(f"Unknown config keys: {sorted(unknown)}")
    cfg = Config(**data)
    cfg.config_path = str(Path(path).resolve()) if path else ""
    bad = set(cfg.modes) - set(MODES)
    if bad or not cfg.modes:
        raise ValueError(f"modes must be a non-empty subset of {MODES}, got {cfg.modes}")
    if cfg.download_source not in ("original", "mirror"):
        raise ValueError("download_source must be 'original' or 'mirror'")
    if cfg.units_files not in ("preprocessor", "aletheia", "readable"):
        raise ValueError("units_files must be 'preprocessor', 'aletheia' or 'readable'")
    bad = [k for k in (cfg.unit_kinds or []) if k not in ("function", "object", "array", "regex", "class", "exports")]
    if bad:
        raise ValueError(f"unit_kinds: unknown kind(s) {bad}")
    if cfg.units_files == "preprocessor" and cfg.extract_units and not cfg.record_file_selection:
        raise ValueError("units_files 'preprocessor' needs record_file_selection: true")
    if cfg.redownload not in ("none", "local", "online"):
        raise ValueError("redownload must be 'none', 'local' or 'online'")
    if cfg.input_type not in ("packages", "bundles"):
        raise ValueError("input_type must be 'packages' or 'bundles'")
    return cfg


def save_config(cfg: Config, path: str):
    data = {f.name: getattr(cfg, f.name) for f in dataclasses.fields(Config) if f.name != "config_path"}
    with open(path, "w") as f:
        yaml.safe_dump(data, f, sort_keys=False)
