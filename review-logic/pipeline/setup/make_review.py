#!/usr/bin/env python3
"""Build review/: all code that affects the logic (original and added), numbered in run order.

    python pipeline/setup/make_review.py

Whole files are byte-identical copies, excerpts contain only the listed functions; the pipeline runs the files at
their real paths. Re-run this script after any code change.
"""
import ast
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"

O = "ORIGINAL"  # Aletheia authors' file, unchanged
A = "ADDED"  # written for this pipeline
C = "COPY"  # added file whose logic is copied verbatim from the original code
# (step, real path, origin, functions to extract or None for the whole file, what it does)
FILES = [
    ("1 Bundling", "aletheia-code/scripts/generate_bundles.py", O, None,
     "Builds one webpack bundle + source map per package (webpack config template inside)."),
    ("1 Bundling", "pipeline/bin/pnpm", A, None,
     "Pins webpack to 5.99.5. The original installs the newest webpack, whose output (>= 5.104) the original "
     "compartment splitter cannot parse."),
    ("2 Ground truth", "pipeline/js/extract_deps.mjs", C, None,
     "Reads package names and true versions from the source map. Both functions are verbatim copies of "
     "fetchPnpmVersions/fetchNpmLibraries in identify.mjs (checked by `run.py verify`)."),
    ("2 Ground truth", "pipeline/aletheia_pipeline/steps.py", A, ["truth_pairs", "packages_in_bundle"],
     "Splits the pnpm names into package@version (like common.parse_pnpm_names), and picks the packages matched "
     "in no-compartment mode (pnpm names, else node_modules names), as the original no_compartments endpoint does."),
    ("3 Index", "aletheia-code/scripts/local_version_fetcher.py", O, None,
     "Lists the versions to index: all plain x.y.z versions of a package."),
    ("3 Index", "aletheia-code/scripts/npm_mirror.py", O, None,
     "Downloads each version and keeps its .js/.json files."),
    ("3 Index", "aletheia-code/scripts/file-selector.mjs", O, None,
     "Selects which files of a version are used (jsdelivr/unpkg/browser, exports, main/module/index, imports)."),
    ("3 Index", "aletheia-code/scripts/identification/aletheia-preprocessor.mjs", O, None,
     "Wraps the selected modules into one module([...]) file and transpiles it with swc (the IR)."),
    ("3 Index", "pipeline/js/alias-hook.mjs", A, None,
     "Defines wrapJson(), which the original preprocessor calls for .json files but never defines. "
     "Returns the JSON wrapped in parentheses. A guess: the authors' definition is unknown."),
    ("3 Index", "aletheia-code/scripts/identification/identify_bundler.mjs", O, None,
     "JS parser used by the file selector and preprocessor; bundler fingerprints used in step 4."),
    ("3 Index", "aletheia-code/dolospy/dolospy/__main__.py", O, None,
     "Preindexer: preprocesses every version and builds <pkg>.index.json (k=27, w=15)."),
    ("3 Index", "aletheia-code/dolospy/src/tokenizer.h", O, None, "Tokenizer interface."),
    ("3 Index", "aletheia-code/dolospy/src/tokenizer.cpp", O, None,
     "Code -> tree-sitter tree -> sequence of node types (names and values dropped)."),
    ("3 Index", "aletheia-code/dolospy/src/hashing.h", O, None,
     "Rolling hash over k=27 node types and winnowing over w=15 hashes -> fingerprints."),
    ("3 Index", "aletheia-code/dolospy/src/hashing.cpp", O, None, "Hashing helpers."),
    ("3 Index", "aletheia-code/dolospy/src/index.h", O, None, "Index and match result (Pair) definitions."),
    ("3 Index", "aletheia-code/dolospy/src/index.cpp", O, None,
     "Stores fingerprints per version; matchExternal/matchTokens count shared fingerprints (used in step 6)."),
    ("4 Compartments", "aletheia-code/scripts/identification/identify_compartments.mjs", O, None,
     "Splits a bundle into per-package compartments using the module table and the source map."),
    ("4 Compartments", "pipeline/js/compartments.mjs", C, None,
     "Calls the original bundler detection and compartment splitting; the bundler table and selection are "
     "copied from identify.mjs."),
    ("5 Query transpile", "pipeline/js/transpile.mjs", A, None,
     "Optional, OFF by default: runs the original swc step on the bundle side too, as paper 3.2 suggests."),
    ("6 Detection", "pipeline/aletheia_pipeline/detect.py", A, None,
     "Matches each compartment (or the whole bundle) against the package's index with dolospy, scores "
     "covered/leftTotal, keeps the top-scoring version(s). Replaces the unpublished code that connected the "
     "server to dolospy."),
    ("7 Evaluation", "aletheia-code/evaluation/real-aletheia.ipynb", O, None,
     "metric() and real_version_detection(): the scoring, executed as-is by pipeline/aletheia_pipeline/evaluate.py."),
    ("7 Evaluation", "aletheia-code/evaluation/common.py", O, None,
     "Helpers for the scoring: pnpm name parsing, version differences."),
]


def extract(path: Path, names):
    src = path.read_text()
    parts = [ast.get_source_segment(src, n) for n in ast.parse(src).body
             if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in names]
    if len(parts) != len(names):
        sys.exit(f"functions not found in {path}: {names}")
    return (f"# EXCERPT from {path.relative_to(ROOT)}: only the functions {', '.join(names)}.\n"
            "# The rest of that file is glue that calls the original scripts.\n\n" + "\n\n\n".join(parts) + "\n")


def review_name(n: int, path: str, origin: str, excerpt: bool) -> str:
    p = Path(path)
    stem = "dolospy_preindexer" if p.name == "__main__.py" else p.stem
    return f"{n:02d}_{origin}_{stem}{'_excerpt' if excerpt else ''}{p.suffix}"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    rows = []
    for n, (step, path, origin, funcs, what) in enumerate(FILES, 1):
        src = ROOT / path
        if not src.exists():
            sys.exit(f"missing file: {path}")
        dst = OUT / review_name(n, path, origin, bool(funcs))
        if funcs:
            dst.write_text(extract(src, funcs))
        else:
            shutil.copy2(src, dst)
            if not filecmp.cmp(src, dst, shallow=False):
                sys.exit(f"copy differs: {path}")
        rows.append((n, step, dst.name, path, origin, what))

    count = {k: sum(r[4] == k for r in rows) for k in (O, A, C)}
    lines = [
        "# Code that affects the logic, in run order",
        "",
        "All code that can change results, numbered in the order it runs.",
        "",
        "- **ORIGINAL**: the Aletheia authors' file, unchanged (whole file; `python pipeline/run.py verify` checks it).",
        "- **ADDED**: written for this pipeline.",
        "- **COPY**: added file whose logic is copied verbatim from the authors' code.",
        "",
        f"{count[O]} original, {count[A]} added, {count[C]} copied. Left out: code that only starts servers, "
        "connects steps or reports results (run loop, config, UI, launchers, the preprocessor's worker and HTTP "
        "shim, dolospy's Python binding). Files are copies for reading; the pipeline runs them at their real "
        "paths. Regenerate with `python pipeline/setup/make_review.py`.",
        "",
        "| # | Step | File | Origin | What it does | Real path |",
        "|---|---|---|---|---|---|",
    ]
    for n, step, name, path, origin, what in rows:
        o = origin if origin == O else f"**{origin}**"
        lines.append(f"| {n:02d} | {step} | `{name}` | {o} | {what} | `{path}` |")
    (OUT / "README.md").write_text("\n".join(lines) + "\n")
    print(f"review/: {len(rows)} files ({count[O]} original, {count[A]} added, {count[C]} copied)")


if __name__ == "__main__":
    main()
