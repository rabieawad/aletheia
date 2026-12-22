#!/usr/bin/env bash
# Builds everything the Aletheia tools need, without root. Run from the project root:
#   bash detection-methods/aletheia/run-aletheia/install/install.sh
#
# Installs into ./.deps (tree-sitter, tree-sitter-javascript, Boost headers) and builds dolospy from an
# untouched COPY of detection-methods/aletheia/aletheia-original-code/dolospy (its CMake config builds in-source, so the original stays clean).
# Requirements on PATH: git, curl, tar, make, cmake (>= 3.25), ninja (or make), a C++23 compiler
# (g++ >= 13 or clang >= 17), python3 (>= 3.10) with pip, node (>= 20), pnpm.
# On HPC clusters, load the matching modules first (e.g. GCC 13, CMake, Python, Node.js).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
PREFIX="${PREFIX:-$ROOT/.deps}"
PY="${PYTHON:-python3}"
TS_VERSION="${TS_VERSION:-v0.24.7}"
TSJS_VERSION="${TSJS_VERSION:-v0.23.1}"
BOOST_VERSION="${BOOST_VERSION:-1.86.0}"
JOBS="${JOBS:-$(nproc)}"

echo "== root: $ROOT"
echo "== prefix: $PREFIX"
mkdir -p "$PREFIX/src"
cd "$PREFIX/src"

# ---- tree-sitter + JavaScript grammar (dolospy tokenizer) ----
if [ ! -f "$PREFIX/lib/libtree-sitter.so" ]; then
  [ -d tree-sitter ] || git clone -q --depth 1 -b "$TS_VERSION" https://github.com/tree-sitter/tree-sitter.git
  make -s -C tree-sitter -j"$JOBS" install PREFIX="$PREFIX"
fi
if [ ! -f "$PREFIX/lib/libtree-sitter-javascript.so" ]; then
  [ -d tree-sitter-javascript ] || git clone -q --depth 1 -b "$TSJS_VERSION" https://github.com/tree-sitter/tree-sitter-javascript.git
  make -s -C tree-sitter-javascript -j"$JOBS" install PREFIX="$PREFIX"
fi

# ---- Boost headers (dolospy uses header-only Boost.JSON) ----
BOOST_DIR="$PREFIX/src/boost-$BOOST_VERSION"
if [ ! -f "$BOOST_DIR/boost/json/src.hpp" ]; then
  curl -sSL -o boost.tar.xz \
    "https://github.com/boostorg/boost/releases/download/boost-$BOOST_VERSION/boost-$BOOST_VERSION-b2-nodocs.tar.xz"
  tar xf boost.tar.xz
  rm boost.tar.xz
fi

# ---- dolospy (built from a copy of the original sources) ----
"$PY" -m pip install -q pybind11 build
BUILD="$PREFIX/build/dolospy"
rm -rf "$BUILD"
mkdir -p "$(dirname "$BUILD")"
cp -r "$ROOT/aletheia-original-code/dolospy" "$BUILD"
cd "$BUILD"
GEN="-G Ninja"; command -v ninja >/dev/null || GEN=""
LDF="-L$PREFIX/lib -Wl,-rpath,$PREFIX/lib"
cmake $GEN . -DCMAKE_BUILD_TYPE=Release \
  -DPython_EXECUTABLE="$(command -v "$PY")" \
  -Dpybind11_DIR="$("$PY" -m pybind11 --cmakedir)" \
  -DCMAKE_CXX_FLAGS="-isystem $BOOST_DIR -I$PREFIX/include" \
  -DCMAKE_EXE_LINKER_FLAGS="$LDF" -DCMAKE_SHARED_LINKER_FLAGS="$LDF" -DCMAKE_MODULE_LINKER_FLAGS="$LDF"
cmake --build . -j"$JOBS"
cp dolospy.cpython-*.so libdoloslib.so dolospy/
"$PY" -m pip install -q .

# ---- Python dependencies of the original scripts, notebooks and the tools ----
"$PY" -m pip install -q -r "$ROOT/run-aletheia/requirements.txt"

# ---- Node dependencies of the original scripts, installed at the project root ----
# (ESM resolution walks up from detection-methods/aletheia/aletheia-original-code/scripts/, so nothing is added inside the original folder)
cd "$ROOT"
cp detection-methods/aletheia/aletheia-original-code/scripts/package.json package.json
NODEDIR="$(dirname "$(dirname "$(command -v node)")")"
if [ -f "$NODEDIR/include/node/node.h" ]; then export npm_config_nodedir="$NODEDIR"; fi
npm install --no-audit --no-fund

# ---- config ----
if [ ! -f "$ROOT/run-aletheia/config.yaml" ]; then
  sed "s#^deps_prefix:.*#deps_prefix: \"$PREFIX\"#" "$ROOT/run-aletheia/config.example.yaml" > "$ROOT/run-aletheia/config.yaml"
  echo "== wrote detection-methods/aletheia/run-aletheia/config.yaml"
fi
mkdir -p "$ROOT/input"
[ -f "$ROOT/input/packages.txt" ] || printf "is-odd@3.0.1\nms@2.1.2\naxios@1.6.0\n" > "$ROOT/input/packages.txt"

echo "== verifying"
"$PY" "$ROOT/run-aletheia/check_original_unchanged.py" --config "$ROOT/run-aletheia/config.yaml"
