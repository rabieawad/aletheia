"""Settings and folder layout of one Aletheia run (a config YAML per dataset, e.g. detection-methods/aletheia/configs/top-50/aletheia.yaml).

Shared by the Aletheia tools (detection-methods/aletheia/run-aletheia/) and the dataset builders (dataset/)."""
from __future__ import annotations

import dataclasses
import os
from pathlib import Path

import yaml

TOOLS_DIR = Path(__file__).resolve().parent.parent  # detection-methods/aletheia/run-aletheia (our scripts that run the authors' code)
ROOT_DIR = TOOLS_DIR.parents[2]  # repository root (contains detection-methods/, dataset/)
ORIG_DIR = TOOLS_DIR.parent / "aletheia-original-code"
ORIG_SCRIPTS = ORIG_DIR / "scripts"
ORIG_EVAL = ORIG_DIR / "evaluation"
JS_DIR = TOOLS_DIR / "helpers"  # our wrappers around the original JS (preprocessor, compartments)
PY_DIR = TOOLS_DIR / "helpers"
DATASET_DIR = ROOT_DIR / "dataset-constructor"  # the code that builds the datasets
BIN_DIR = DATASET_DIR / "top-packages/bin"  # pnpm shim used while the original generate_bundles.py runs
UNITS_JS_DIR = DATASET_DIR / "units"  # unit extraction (extension)

MODES = ("compartments", "no-compartments")


@dataclasses.dataclass
class Config:
    # --- input ---
    input_type: str = "packages"  # "packages" (list of npm packages to bundle) or "bundles" (existing .js + .js.map)
    input_path: str = "input/packages.txt"  # packages: text file, one "name" or "name@x.y.z" per line; bundles: directory
    work_dir: str = "work"
    # Where each part lives. "" = inside work_dir (bundles/, index/, ...), as before. Set them to keep the
    # dataset, the index and the results apart (detection-methods/aletheia/configs/top-50/aletheia.yaml: dataset/, detection-methods/aletheia/indexes/, results/).
    bundles_path: str = ""        # the bundles: <id>/bundle.js, bundle.js.map, meta.json, or flat <id>.js, .js.map, .meta.json
    detections_path: str = ""     # detect's output per bundle: <id>/fingerprints.json, result.<mode>.json
    index_path: str = ""          # the fingerprint index: <pkg>.index.json
    pseudobundles_path: str = ""  # saved pseudo-bundles
    units_path: str = ""          # the units dataset: before-min/, after-min/ (units_files aletheia / preprocessor)
    results_path: str = ""        # evaluate's output: metrics.json, detections.csv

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
    deps_prefix: str = ""  # prefix with tree-sitter libs if not installed system-wide (set by install/install.sh)

    # The published preprocessor calls an undefined wrapJson() for selected .json files, so those versions cannot
    # be indexed. True = provide the missing function (detection-methods/aletheia/run-aletheia/helpers/alias-hook.mjs). False = published behaviour.
    define_wrapjson: bool = True

    # --- query side ---
    # False = published code (identify.mjs matches the untranspiled bundle/compartments).
    # True  = also run the original swc transpilation on the query, as §3.2 of the paper describes.
    query_transpile: bool = False

    # --- indexing ---
    max_versions_per_package: int = 0  # 0 = all versions (paper). >0 keeps the newest N plus any version a bundle needs.

    # --- where the index tool gets package versions from ---
    # "" = Aletheia's own npm_mirror.py downloads them into tmp/staging (the original behaviour).
    # A folder = versions already downloaded by dataset-constructor/top-packages/download_versions.py (<pkg>@<version>/); nothing is
    # downloaded, staging gets hard links to the versions local_version_fetcher.py lists (missing ones are skipped).
    mirror_dir: str = ""
    download_dir: str = ""  # dataset-constructor/top-packages/download_versions.py, archive/download__archive.py and dataset-constructor/units/units.py: default <work_dir>/download
    download_workers: int = 8

    # --- retention ---
    keep_mirror: bool = False  # keep tmp/staging (the package sources the index step used) after indexing
    keep_compartments: bool = False  # keep extracted compartment code (comp.json)
    save_pseudobundles: bool = True  # save every pseudo-bundle the preprocessor builds while indexing
                                     # (work/pseudobundles/<pkg>/<version>.js.gz; detection-methods/aletheia/run-aletheia/helpers/bun-serve-capture.mjs)

    # --- units (dataset-constructor/units/units.py; never changes Aletheia's results) ---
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
        d = self._abs(self.bundles_path) if self.bundles_path else self.work / "bundles"
        return _bundle_view(d, self.work / "bundles") if d != self.work / "bundles" else d

    @property
    def detections_dir(self) -> Path:  # detect's output; default: next to each bundle
        return self._abs(self.detections_path) if self.detections_path else self.bundles_dir

    @property
    def index_dir(self) -> Path:
        return self._abs(self.index_path) if self.index_path else self.work / "index"

    @property
    def results_dir(self) -> Path:
        return self._abs(self.results_path) if self.results_path else self.work / "results"

    @property
    def tmp_dir(self) -> Path:
        return self.work / "tmp"

    @property
    def staging_dir(self) -> Path:  # NPM_DIR for indexing (package sources), emptied after use
        return self.tmp_dir / "staging"

    @property
    def pseudobundles_dir(self) -> Path:
        return self._abs(self.pseudobundles_path) if self.pseudobundles_path else self.work / "pseudobundles"

    @property
    def units_dir(self) -> Path:  # extension: embedding units per package
        # Aletheia's file selection: the unified dataset (work/dataset/README.md), not minified
        return (self._units / "before-min/packages" if self.units_files in ("aletheia", "preprocessor") else self.work / "units")

    @property
    def bundle_units_dir(self) -> Path:  # extension: embedding units per bundle (+ their originals)
        return (self._units / "before-min/bundles" if self.units_files in ("aletheia", "preprocessor") else self.work / "bundle-units")

    @property
    def units_min_dir(self) -> Path:  # extension: minified package units (embedded)
        return (self._units / "after-min/packages" if self.units_files in ("aletheia", "preprocessor") else self.work / "units-min")

    @property
    def bundle_units_min_dir(self) -> Path:  # extension: minified bundle units
        return (self._units / "after-min/bundles" if self.units_files in ("aletheia", "preprocessor") else self.work / "bundle-units-min")

    @property
    def _units(self) -> Path:
        return self._abs(self.units_path) if self.units_path else self.work / "dataset"

    @property
    def selection_dir(self) -> Path:  # extension: record of the preprocessor's file selection per version
        return self.work / "selected-files"

    @property
    def original_download_root(self) -> Path:  # extension: record of the original npm_mirror.py downloads
        return self.work / "download-original"

    @property
    def download_root(self) -> Path:  # dataset-constructor/top-packages/download_versions.py: mirror/, missing.txt (archive/download__archive.py also state.jsonl, ...)
        return self._abs(self.download_dir) if self.download_dir else self.work / "download"

    @property
    def mirror(self) -> Path | None:  # versions the index tool links instead of downloading (mirror_dir)
        return self._abs(self.mirror_dir) if self.mirror_dir else None

    @property
    def logs_dir(self) -> Path:
        return self.work / "logs"

    @property
    def n_workers(self) -> int:
        return self.workers if self.workers > 0 else (os.cpu_count() or 1)

    def with_work_dir(self, work_dir, **changes) -> "Config":
        """A copy for another run (e.g. a DEBUN variant): a new work_dir, and every part (bundles, detections,
        index, pseudo-bundles, units, results) inside it again. Downloads (mirror_dir, download_dir) are shared."""
        return dataclasses.replace(self, work_dir=str(work_dir), bundles_path="", detections_path="", index_path="",
                                   pseudobundles_path="", units_path="", results_path="", **changes)

    def ensure_dirs(self):
        for d in (self.work, self.bundles_dir, self.detections_dir, self.index_dir, self.results_dir, self.tmp_dir,
                  self.logs_dir):
            d.mkdir(parents=True, exist_ok=True)


def load_config(path: str | None) -> Config:
    data = {}
    if path and Path(path).exists():
        with open(path) as f:
            data = yaml.safe_load(f) or {}
    known = {f.name for f in dataclasses.fields(Config)}
    # keys of the removed pipeline modes (stream, download source, units while indexing) are ignored
    REMOVED = {"evaluate_every", "download_source", "redownload", "keep_downloads", "extract_units"}
    unknown = set(data) - known - REMOVED
    if unknown:
        raise ValueError(f"Unknown config keys: {sorted(unknown)}")
    cfg = Config(**{k: v for k, v in data.items() if k in known})
    cfg.config_path = str(Path(path).resolve()) if path else ""
    bad = set(cfg.modes) - set(MODES)
    if bad or not cfg.modes:
        raise ValueError(f"modes must be a non-empty subset of {MODES}, got {cfg.modes}")
    if cfg.units_files not in ("preprocessor", "aletheia", "readable"):
        raise ValueError("units_files must be 'preprocessor', 'aletheia' or 'readable'")
    bad = [k for k in (cfg.unit_kinds or []) if k not in ("function", "object", "array", "regex", "class", "exports")]
    if bad:
        raise ValueError(f"unit_kinds: unknown kind(s) {bad}")
    if cfg.input_type not in ("packages", "bundles"):
        raise ValueError("input_type must be 'packages' or 'bundles'")
    return cfg


_VIEWS: dict[Path, Path] = {}


def _bundle_view(src: Path, view: Path) -> Path:
    """Aletheia reads one folder per bundle (<id>/bundle.js, bundle.js.map, meta.json). A flat bundles folder
    (<id>.js, <id>.js.map, <id>.meta.json, as dataset/top-50/bundles-bundler-variants/<variant>/) is shown to it through
    links in the run folder (<work>/bundles/<id>/), made once per run; the bundles themselves stay where they are."""
    if src in _VIEWS:
        return _VIEWS[src]
    metas = sorted(src.glob("*.meta.json")) if src.is_dir() else []
    if not metas:
        _VIEWS[src] = src
        return src
    for m in metas:
        bid = m.name[: -len(".meta.json")]
        d = view / bid
        d.mkdir(parents=True, exist_ok=True)
        for name, target in (("bundle.js", src / f"{bid}.js"), ("bundle.js.map", src / f"{bid}.js.map"), ("meta.json", m)):
            link = d / name
            if not link.is_symlink() and target.exists():
                link.symlink_to(os.path.relpath(target, d))
    _VIEWS[src] = view
    return view


def bundle_dir(cfg: Config, bid: str) -> Path:
    """The bundle itself (bundle.js, bundle.js.map, meta.json)."""
    return cfg.bundles_dir / bid


def detection_dir(cfg: Config, bid: str) -> Path:
    """What detect writes for the bundle (fingerprints.json, result.<mode>.json, temporary comp.json)."""
    d = cfg.detections_dir / bid
    d.mkdir(parents=True, exist_ok=True)
    return d
