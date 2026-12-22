"""Logging, subprocess helpers, naming helpers and dolospy loading."""
from __future__ import annotations

import ctypes
import importlib.util
import json
import logging
import os
import shutil
import socket
import subprocess
import time
from pathlib import Path

from .config import BIN_DIR, Config

log = logging.getLogger("aletheia")


def setup_logging(cfg: Config):
    cfg.logs_dir.mkdir(parents=True, exist_ok=True)
    if log.handlers:
        return
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%Y-%m-%d %H:%M:%S")
    fh = logging.FileHandler(cfg.logs_dir / "aletheia.log")
    fh.setFormatter(fmt)
    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    log.addHandler(fh)
    log.addHandler(sh)


# ---------------- names ----------------
def fs_name(pkg: str) -> str:
    """npm name -> directory/index file name used by the original scripts (@scope/pkg -> @scope+pkg)."""
    return pkg.replace("/", "+")


def npm_name(fs: str) -> str:
    return fs.replace("+", "/", 1)


def split_pkg_version(spec: str) -> tuple[str, str | None]:
    """'@scope/pkg@1.2.3' -> ('@scope/pkg', '1.2.3'); 'pkg' -> ('pkg', None)."""
    spec = spec.strip()
    if spec.startswith("@"):
        name, sep, ver = spec[1:].partition("@")
        return "@" + name, (ver or None) if sep else None
    name, sep, ver = spec.partition("@")
    return name, (ver or None) if sep else None


def is_plain_version(v: str) -> bool:
    # Same rule as the original local_version_fetcher.py (PLAIN_VERSION_RE) and generate_bundles.py (int tuple)
    return bool(v) and all(p.isdigit() for p in v.split("."))


# ---------------- filesystem ----------------
def clear_dir(path: Path):
    if path.exists():
        shutil.rmtree(path, ignore_errors=True)
    path.mkdir(parents=True, exist_ok=True)


def dir_size(path: Path) -> int:
    total = 0
    if not path.exists():
        return 0
    for root, _dirs, files in os.walk(path):
        for f in files:
            try:
                total += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return total


def write_json(path: Path, obj):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.replace(tmp, path)


def read_json(path: Path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


# ---------------- dolospy ----------------
def dolospy_dir() -> Path:
    spec = importlib.util.find_spec("dolospy")
    if spec is None or not spec.submodule_search_locations:
        raise RuntimeError("dolospy is not installed. Run detection-methods/aletheia/run-aletheia/install/install.sh")
    return Path(list(spec.submodule_search_locations)[0])


def lib_path(cfg: Config) -> str:
    parts = [str(dolospy_dir())]
    if cfg.deps_prefix:
        parts.append(str(Path(cfg.deps_prefix) / "lib"))
    if os.environ.get("LD_LIBRARY_PATH"):
        parts.append(os.environ["LD_LIBRARY_PATH"])
    return ":".join(parts)


_dolospy = None


def load_dolospy(cfg: Config):
    """Import dolospy in-process. Its extension links libdoloslib.so (and tree-sitter) without an rpath,
    which the authors handled with LD_LIBRARY_PATH; we preload those libraries instead."""
    global _dolospy
    if _dolospy is not None:
        return _dolospy
    candidates = []
    if cfg.deps_prefix:
        lib = Path(cfg.deps_prefix) / "lib"
        candidates += [lib / "libtree-sitter.so", lib / "libtree-sitter-javascript.so"]
    candidates.append(dolospy_dir() / "libdoloslib.so")
    for c in candidates:
        if c.exists():
            ctypes.CDLL(str(c), mode=ctypes.RTLD_GLOBAL)
    import dolospy  # noqa: E402

    _dolospy = dolospy
    return dolospy


# ---------------- subprocess ----------------
def base_env(cfg: Config) -> dict:
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = lib_path(cfg)
    env["ALETHEIA_NPM_REGISTRY"] = cfg.npm_registry
    return env


def bundling_env(cfg: Config) -> dict:
    env = base_env(cfg)
    real = shutil.which("pnpm", path=os.environ.get("PATH", ""))
    if not real:
        raise RuntimeError("pnpm not found on PATH")
    env["ALETHEIA_REAL_PNPM"] = real
    env["ALETHEIA_WEBPACK_VERSION"] = cfg.webpack_version
    env["ALETHEIA_WEBPACK_CLI_VERSION"] = cfg.webpack_cli_version
    env["PATH"] = f"{BIN_DIR}:{env.get('PATH', '')}"
    return env


def run(cmd: list, *, cwd=None, env=None, timeout=None, check=True, name=None,
        collect: str | None = None) -> subprocess.CompletedProcess:
    """Run a command, streaming its output into the log. `collect`: lines containing this text are all kept
    (cp.collected), even when the rest of the output is trimmed."""
    name = name or Path(str(cmd[1] if len(cmd) > 1 else cmd[0])).name
    log.info("RUN %s", " ".join(map(str, cmd)))
    proc = subprocess.Popen(
        [str(c) for c in cmd], cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        errors="replace",
    )
    out_lines, collected = [], []
    start = time.time()
    try:
        for line in proc.stdout:
            line = line.rstrip()
            out_lines.append(line)
            if collect and collect in line:
                collected.append(line)
            if len(out_lines) > 2000:
                out_lines = out_lines[-1000:]
            if line:
                log.info("[%s] %s", name, line[:500])
            if timeout and time.time() - start > timeout:
                proc.kill()
                raise subprocess.TimeoutExpired(cmd, timeout)
        proc.wait(timeout=timeout)
    except BaseException:
        proc.kill()
        raise
    cp = subprocess.CompletedProcess(cmd, proc.returncode, "\n".join(out_lines), "")
    cp.collected = collected
    if check and proc.returncode != 0:
        raise subprocess.CalledProcessError(proc.returncode, cmd, output=cp.stdout)
    return cp


def port_open(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0
