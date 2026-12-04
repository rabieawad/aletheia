#!/usr/bin/env python3
"""Builds review-logic/review/: the logic of the Aletheia tool as one sequence, in the order it runs.

    python review-logic/make_review.py

Only code that computes results is listed. Code that only starts servers or connects processes is left out.
ORIGINAL files are byte-identical copies (checked below); nothing in them is changed.
REBUILT files live in review-logic/rebuild/ and explain at their top what they do and why.
"""
import filecmp
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "review-logic" / "review"
O, R = "ORIGINAL", "REBUILT"
S = "aletheia-code/scripts/"
D = "aletheia-code/dolospy/"
B = "review-logic/rebuild/"

# (step, origin, real path, name in review/ (None = file name), what it does)
SEQUENCE = [
    ("1 Reference set", O, S + "local_version_fetcher.py", None, "Lists all x.y.z versions of each package."),
    ("1 Reference set", O, S + "npm_mirror.py", None,
     "Downloads every version into the mirror and keeps its .js/.json files (folders <package>@<version>)."),

    ("2 Lab bundles", R, B + "bin/pnpm", None, "Pins webpack 5.99.5 for the next file."),
    ("2 Lab bundles", O, S + "generate_bundles.py", None,
     "Bundles the latest version of each package in the mirror with webpack (one package per bundle)."),

    ("3 Index", O, D + "dolospy/__main__.py", "dolospy_preindexer.py",
     "For every package: gets each version's file from the preprocessor (next files) and builds "
     "<package>.index.json with k=27, w=15."),
    ("3 Index", O, S + "identification/aletheia-preprocessor.mjs", None,
     "Turns one version into one file (module array, paper 3.3) and normalises it with swc (3.2). "
     "Its main() only starts a server."),
    ("3 Index", O, S + "file-selector.mjs", None, "Selects the version's relevant files (paper 3.1)."),
    ("3 Index", O, S + "identification/utils.mjs", None,
     "String helpers: countChar (file selector; counts spaces instead of its argument, CODE_MAP item 17) "
     "and rsplit (step 4)."),
    ("3 Index", O, S + "identification/identify_bundler.mjs", None,
     "JavaScript parser for the file selector and preprocessor; bundler fingerprints for step 4."),
    ("3 Index", R, B + "identification/wrapjson.mjs", None,
     "wrapJson(): called by the preprocessor for .json files but defined nowhere in the published code."),
    ("3 Index", O, D + "src/tokenizer.h", None, "Tokenizer interface."),
    ("3 Index", O, D + "src/tokenizer.cpp", None, "Code -> syntax tree -> sequence of node types."),
    ("3 Index", O, D + "src/hashing.h", None, "k-gram hashes and winnowing -> fingerprints."),
    ("3 Index", O, D + "src/hashing.cpp", None, "Hashing helpers."),
    ("3 Index", O, D + "src/index.h", None, "Index and match result (Pair) definitions."),
    ("3 Index", O, D + "src/index.cpp", None,
     "Stores fingerprints per version (index); counts shared fingerprints (used again in step 4)."),

    ("4 Detection", R, B + "identification/identify-logic.mjs", None,
     "For one bundle: ground truth, bundler, compartments, then matching. Replaces the unpublished version."),
    ("4 Detection", O, S + "identification/identify_compartments.mjs", None,
     "Splits a bundle into one compartment per npm package."),
    ("4 Detection", R, B + "identification/dolospy_matching.py", None,
     "Matching with the original dolospy (matchExternal / matchTokens in index.cpp)."),

    ("5 Results", O, S + "aletheia_speed_eval_recover.py", None,
     "Copies each bundle's result back to every domain that loaded it (results are counted per domain)."),
    ("5 Results", O, "aletheia-code/evaluation/common.py", None, "Helpers: pnpm names, version differences."),
    ("5 Results", O, "aletheia-code/evaluation/lab-aletheia.ipynb", "lab-aletheia.py", "Scores the lab results (Table 2)."),
    ("5 Results", O, "aletheia-code/evaluation/real-aletheia.ipynb", "real-aletheia.py",
     "Scores the real-world results (Table 2)."),
    ("5 Results", O, "aletheia-code/evaluation/update-patterns-aletheia.ipynb", "update-patterns-aletheia.py",
     "Update patterns (Figure 5)."),
]

HEADER = """# Aletheia: the logic, in the order it runs

Only code that computes results is listed. Code that only starts servers or connects processes is left out
(see "Not listed" below).

- **ORIGINAL**: the authors' file, copied byte for byte. Nothing in it is changed.
  The authors' notebooks (`.ipynb`) are shown as `.py` files for reading: every cell exactly as written,
  markdown cells (which hold the authors' run commands) as `#` comments, `# %%` between cells. The script
  checks that each cell equals the notebook.
- **REBUILT**: our file, plugged in where the authors' logic is missing. It never edits an original file.
  Each REBUILT file explains at its top what it does and why.

## What had to be rebuilt, and why

The authors' code (DOI 10.60507/FK2/F4VQRH, GitHub commit 9c70e05) is missing two pieces of logic:

1. **Matching a bundle against the index (the core of the method).** The index is built with dolospy, the
   authors' C++ version of Dolos (notebooks: `python -m dolospy preindexer`). The published `identify.mjs`
   still matches with the older JavaScript Dolos and cannot read dolospy's index, and the notebooks score
   dolospy's result fields (`covered`, `leftTotal`, `rightTotal`). The version the authors ran was never
   published. -> REBUILT `identify-logic.mjs` and `dolospy_matching.py`.
2. **`wrapJson()`.** The preprocessor calls it for every selected `.json` file, but it is defined nowhere, so about
   1 in 5 package versions cannot be indexed. -> REBUILT `wrapjson.mjs`.

Plus one setting: the newest webpack breaks the compartment splitter, so webpack is pinned. -> REBUILT `pnpm`.

## Why the result is faithful to Aletheia

- **Everything that computes a number is ORIGINAL:** file selection (paper 3.1), swc normalisation (3.2), the
  module-array file (3.3), tokenizer, k-grams (k=27) and winnowing (w=15), counting shared fingerprints (dolospy),
  bundler fingerprints and compartments (4), ground truth from pnpm paths (4.2.2), and the scoring
  `covered / leftTotal` and version differences (3, 4.3) in the authors' notebooks.
- **`identify-logic.mjs` keeps the published server's steps** (same functions, same bundler choice, same packages
  without compartments) and changes only the matcher, from JavaScript Dolos to the original dolospy. That the
  authors used dolospy here is shown by the notebooks: dolospy index, dolospy result fields, and dolospy's library
  folder on `LD_LIBRARY_PATH` when their drivers run.
- **The run follows the notebooks' own commands** (preprocessor -> `dolospy preindexer` -> drivers ->
  `aletheia_speed_eval_recover.py` -> notebook), so results are counted per domain, as in the paper's tables.

## Our own decisions (not in any published code)

- `wrapJson()` wraps a JSON file in parentheses. The authors' version is unknown.
- Results include `groundTruth` (the notebooks read it) and `noCompartments` when no package compartment was
  found (the notebooks skip those in compartment mode).
- webpack 5.99.5, chosen from the notebooks' run dates.

## Which bundles are analysed

These rules sit in the ORIGINAL drivers, which are not listed because they otherwise only send bundles to the
analysis and store the answers:

- Lab and real-world (`aletheia_speed_eval_real_vd.py`, Table 2): only JavaScript files that have a source map,
  and only if that source map contains pnpm paths (`/.pnpm/`); all others are marked `ignore` and skipped by
  the notebooks. Each distinct file+map pair is analysed once.
- Update patterns (`aletheia_speed_eval.py`, Figure 5): all JavaScript files except those loaded from CDNs
  (jsDelivr, cdnjs, unpkg, Google, Microsoft, jQuery); with `--requires-sourcemap` (as in the notebook) only
  files with a source map. `aletheia_speed_eval_recover.py` applies the same CDN rule.

## Not listed (servers and connections only; no results computed)

- ORIGINAL: the drivers `aletheia_speed_eval_real_vd.py` and `aletheia_speed_eval.py` (send bundles to the
  server; their selection rules are described above), `aletheia-preprocessor.worker.mjs`, `bun-serve.mjs`, dolospy's Python binding `python.cpp`, the
  published `identify.mjs` (replaced), `vulnerability-database.py` (Snyk scraper for Metric 3).
- REBUILT, in `review-logic/rebuild/`: `identify.mjs` (web server around identify-logic.mjs),
  `dolospy_matcher.py` (process around dolospy_matching.py), `start-preprocessor.mjs`, `preprocessor-fixes.mjs`,
  `preprocessor-loader.mjs` (start the original preprocessor; fix its worker's old import name),
  `pack_bundles.py` (packs lab bundles in the drivers' input format), `vulnerability_database.py` (import name).

## The sequence
"""


CELL = "# %% "


def notebook_cells(path: Path) -> list[tuple[str, str]]:
    """(cell type, source) of every code and markdown cell, exactly as stored in the notebook."""
    cells = json.loads(path.read_text())["cells"]
    return [(c["cell_type"], "".join(c["source"])) for c in cells if c["cell_type"] in ("code", "markdown")]


def notebook_as_python(path: Path) -> str:
    """Code cells unchanged; markdown cells as '# ' comments; '# %% <type>' before each cell."""
    parts = [f"# ORIGINAL notebook {path.name}, shown as Python for reading. Cells unchanged.\n"]
    for kind, src in notebook_cells(path):
        body = src if kind == "code" else "\n".join("# " + line if line else "#" for line in src.split("\n"))
        parts.append(f"{CELL}{kind}\n{body}\n")
    return "\n".join(parts)


def python_cells(path: Path) -> list[tuple[str, str]]:
    """Reads the cells back from the .py file, to check the extraction."""
    cells = []
    for chunk in path.read_text().split("\n" + CELL)[1:]:
        kind, _, body = chunk.partition("\n")
        body = body[:-1] if body.endswith("\n") else body
        if kind == "markdown":
            body = "\n".join(line[2:] if line.startswith("# ") else line[1:] for line in body.split("\n"))
        cells.append((kind, body))
    return cells


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    rows = []
    for n, (step, origin, path, name, what) in enumerate(SEQUENCE, 1):
        src = ROOT / path
        if not src.exists():
            sys.exit(f"missing file: {path}")
        dst = OUT / f"{n:02d}_{origin}_{name or src.name}"
        if src.suffix == ".ipynb":
            dst.write_text(notebook_as_python(src))
            if notebook_cells(src) != python_cells(dst):
                sys.exit(f"notebook extraction differs: {path}")
        else:
            shutil.copy2(src, dst)
            if not filecmp.cmp(src, dst, shallow=False):
                sys.exit(f"copy differs: {path}")
        label = "ORIGINAL" if origin == O else "**REBUILT**"
        rows.append(f"| {n:02d} | {step} | {label} | `{dst.name}` | {what} | `{path}` |")

    # The only copied code: fetchPnpmVersions in identify-logic.mjs must equal the published one
    body = re.compile(r"function fetchPnpmVersions\(rawMap\) \{.*?\n\}", re.S)
    published = body.search((ROOT / S / "identification/identify.mjs").read_text()).group(0)
    rebuilt = body.search((ROOT / B / "identification/identify-logic.mjs").read_text()).group(0)
    if published != rebuilt:
        sys.exit("fetchPnpmVersions in identify-logic.mjs differs from the published one")

    table = ["| # | Step | Origin | File | What it does | Real path |", "|---|---|---|---|---|---|"] + rows
    (OUT / "README.md").write_text(HEADER + "\n" + "\n".join(table) + "\n")
    n_o = sum(f[1] == O for f in SEQUENCE)
    print(f"review/: {len(rows)} files ({n_o} original, {len(rows) - n_o} rebuilt)")


if __name__ == "__main__":
    main()
