"""Builds detection-methods/<method>/FOLDER_LAYOUT.pdf: one page per method with its folder tree (coloured by what a
folder is) and a short text on how to read it.

  python docs/guide-source/build_layouts.py        (needs pdflatex with the forest package)

Edit the trees below, then rebuild.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# kind -> (fill colour, legend text)
KINDS = {
    "orig": ("red!14", "the original authors' code, never modified"),
    "ours": ("green!16", "our code"),
    "shared": ("blue!12", "shared code: an identical copy in every method"),
    "hpc": ("orange!22", "code that runs on the GPU cluster (Marvin)"),
    "data": ("black!8", "data (not in git)"),
    "file": ("white", "a file"),
    "aside": ("yellow!18", "side study, not needed for the reported results"),
}

# One tree per method: "<indent><name> | <kind> | <what it is>"; two spaces per level.
METHODS = {
"aletheia": dict(title="Aletheia (the baseline)", tree="""
aletheia/ | file | the baseline method (Swierzy et al.)
  README.md | file | what it does, results, how to run
  aletheia-original-code/ | orig | the authors' code, never modified (checked by checksums)
  run-aletheia/ | ours | our scripts that run the authors' code, step by step
    index-builders/ | ours | 1. index: pseudo-bundle + fingerprints of every version (download: dataset-constructor/)
      index_top50.py | ours | top-50: fingerprint every version of every package
      index_debun_npm.py | ours | DEBUN: the npm versions
      index_debun_custom.py | ours | DEBUN: the CDN, GitHub and repaired versions
    detect.py | ours | 2. detect: match every bundle against the fingerprints
    evaluate.py | ours | 3. evaluate: score with the authors' own metric
    check_original_unchanged.py | ours | checks aletheia-original-code/ is unchanged
    rebuild_pseudobundles.py | ours | optional: rebuild the code an index fingerprinted (not kept)
    aletheia_runner/ | ours | the internals of index, detect, evaluate
    helpers/ | ours | start the authors' scripts unchanged, record what they do
    install/ | ours | installs what Aletheia needs
    tests/ | ours | unit tests
  configs/<dataset>/ | ours | the settings of each run: pass one with --config to rerun it
  indexes/<dataset>/ | data | the fingerprints of every package version
  runs/<run>/ | data | one run per dataset: answers per bundle and scores
""", text=r"""
\textbf{How to read it.} The authors' code is kept untouched in \path{aletheia-original-code/}. Everything we wrote to run it is
in \path{run-aletheia/}: run in order \path{index-builders/}, \path{detect.py}, \path{evaluate.py}. Their results land in
\path{indexes/} (the fingerprints) and \path{runs/} (answers and scores).

\textbf{Difference to the other methods:} Aletheia scores itself with the authors' own evaluation code, so it has no
\path{match-and-score/} copy.
"""),

"jsnorm": dict(title="JSNorm (normalised text)", tree="""
jsnorm/ | file | our method: functions normalised, then compared as text
  README.md | file | what it does, results, how to run
  run-jsnorm/ | ours | our code
    jsnorm.mjs | ours | the normaliser: one function in, its canonical text out
    detect.py | ours | detect: normalise, compare -> similarity cache
    evaluate.py | ours | evaluate: choose the versions and score them
    match-and-score/ | shared | the code every method shares (used by both)
    helpers/ | ours | optional compact storage of an index
  indexes/<dataset>/ | data | normalised functions and similarity caches
  runs/<run>/ | data | one folder per experiment (scores: match/eval*/report.md)
""", text=r"""
\textbf{How to read it.} All code is in \path{run-jsnorm/}. Start with \path{jsnorm.mjs} (the rules are at its top),
then \path{detect.py} (normalise and compare: the similarity cache), then \path{evaluate.py}: it chooses the versions
from the similarities and scores them exactly as Aletheia is scored, with the code every method shares (\path{match-and-score/}).

There is no authors' code folder: JSNorm is our own method.
"""),

"embeddings": dict(title="Code embeddings", tree="""
embeddings/ | file | our method: each function as a vector from a language model
  README.md | file | what it does, results, how to run
  run-embeddings/ | ours | the part that runs on your machine
    pack_units.py | ours | 1. pack the functions to send to the cluster
    evaluate.py | ours | 4. evaluate: choose the versions and score them
    match-and-score/ | shared | the code every method shares
    helpers/ | ours | add new functions to an existing run
  hpc-code/ | hpc | the part that runs on the GPU cluster (copied to Marvin)
    embed.py | hpc | 2. embed: a vector for every function
    match-and-score/ | shared | 3. detect: the similarity cache (simcache.py)
    slurm/ | hpc | the cluster jobs that start steps 2 and 3
    common/ | hpc | the embedding engine
    models/ | hpc | the model adapters (jina-code-0.5b)
    contrastive/ | hpc | fine-tuning the model (side study)
    helpers/ | hpc | output checks, timings
  indexes/<dataset>/ | data | vectors and similarity caches (copied back from the cluster)
  runs/<run>/ | data | one folder per experiment (scores: match/eval*/report.md)
""", text=r"""
\textbf{How to read it.} Same layout as the other methods, plus one extra folder: embedding needs a GPU, so that code is
kept apart in \path{hpc-code/}. The steps alternate between the two: \textbf{1}~pack (your machine) $\to$
\textbf{2}~embed (cluster) $\to$ \textbf{3}~detect: similarity cache (cluster) $\to$ \textbf{4}~\path{evaluate.py}: choose and score (your machine).

There is no authors' code folder: the embedding pipeline is ours; only the model (jina-code-0.5b) is downloaded.
"""),

"debun-graphs": dict(title="DEBUN graphs (code structure)", tree="""
debun-graphs/ | file | DEBUN's function graphs, used to find versions
  README.md | file | what it does, results, how to run
  debun-original-code/ | orig | DEBUN's own code, never modified (KU PLRG)
  debun-exact-graphs/ | ours | approach 1: a function matches if its graph is identical
    detect.py | ours | detect: graph of every function -> similarity cache (0 or 1)
    evaluate.py | ours | evaluate: choose the versions and score them
    helpers/ | ours | call DEBUN's code on one function at a time
    match-and-score/ | shared | the code every method shares (used by evaluate)
    install/ | ours | Node packages DEBUN's code needs
  debun-graph-similarity/ | ours | approach 2: graphs compared by similarity (WL kernel)
    detect.py | ours | detect: graph of every function -> similarity cache (0 to 1)
    evaluate.py | ours | evaluate: choose the versions and score them
    helpers/ | ours | call DEBUN's code on one function at a time
    match-and-score/ | shared | the code every method shares (used by evaluate)
    install/ | ours | Node packages DEBUN's code needs
  indexes/<dataset>/ | data | graphs and similarity caches
  runs/<run>/ | data | one folder per experiment (scores: match/eval*/report.md)
""", text=r"""
\textbf{How to read it.} DEBUN's code is kept untouched in \path{debun-original-code/}; we use only its function-graph builder.
There are two approaches, so there are two code folders with the \emph{same} inside: \path{detect.py} builds the graphs
and the similarity cache, \path{evaluate.py} chooses the versions and scores them. They differ only in how two graphs are
compared: identical (exact) or similar (Weisfeiler-Lehman).
"""),

"dataset-constructor": dict(path="dataset-constructor", title="Dataset constructor", ssep="3pt", footer=False, tree="""
dataset-constructor/ | file | the code that builds the datasets (output: dataset/)
  README.md | file | what each folder builds and how to run it
  top-packages/ | ours | dataset 1, top-50 (lab): bundles we build ourselves
    top_packages.py | ours | 1. the 50 most used npm packages (jsDelivr ranking)
    make_bundles.py | ours | 2. one webpack bundle per package (authors' script)
    extract_deps.mjs | orig | the authors' ground truth from the source map (exact copy)
    download_versions.py | ours | 3. every version of every package the bundles need (retries)
    tests/ | ours | tests of the downloader
  bundler-variants/ | ours | the same 50 packages built with 7 other bundler settings
    build_all.py | ours | webpack, rollup, esbuild; minified or not (tools/build.mjs)
  units/ | ours | the functions of every package version and every bundle
    units.py | ours | 4. package units, bundle units, minified copies (calls the .mjs)
    extract_units_aletheia.mjs | ours | files chosen as Aletheia chooses them
    minify_units.mjs | ours | minified copies, with Aletheia's own swc settings
  debun/ | ours | dataset 2, DEBUN: real websites, versions per file
    download_zenodo.sh | ours | 1. download DEBUN-Data (Zenodo)
    extract_ground_truth.py | ours | 2. library and version of every site file
    version_sources.py | ours | 3. where each version exists: npm, CDN, GitHub
    plan_downloads.py | ours | 4. what to download, with the numbers expected
    download_npm.py | ours | 5. download: npm versions
    download_cdn.py | ours | 5. download: CDN-only versions
    download_github.py | ours | 5. download: GitHub-only versions
    bridge/ | ours | 6. choose the files of non-npm versions (select_*.py)
    unify_units.py | ours | 7. the functions of every version, all sources together
    provenance.py | ours | where every version came from -> provenance.csv
    agentic-indexing/ | aside | file picks made by the agent
  jsnorm/ | ours | JSNorm datasets: normalised functions, de-duplication
  contrastive/ | aside | training pairs for fine-tuning the embedding model
""", text=r"""
\textbf{How to read it.} Two datasets, one folder each: \path{top-packages/} (top-50, bundles we build) and
\path{debun/} (real websites). The numbers are the order to run the scripts in. Both end with the downloaded
package versions in \path{dataset/<dataset>/dependencies-of-bundles-downloads/}; \path{units/} then extracts their
functions. \path{bundler-variants/}, \path{jsnorm/} and \path{contrastive/} build further versions of top-50.

\textbf{Not here:} indexing. The fingerprint index is built from the downloads by Aletheia's index builders,
\path{detection-methods/aletheia/run-aletheia/index-builders/}. Downloading and indexing are kept apart:
\textbf{download} (here) $\to$ \textbf{index} $\to$ \textbf{detect} $\to$ \textbf{evaluate} (\path{detection-methods/}).
"""),
}

PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}
\usepackage[margin=1.6cm]{geometry}\usepackage[hyphens]{url}\urlstyle{tt}
\usepackage[edges]{forest}\usepackage{xcolor}
\pagestyle{empty}\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}
\begin{document}
"""


FOOTER = r"""\textbf{Every method has this shape:} the original authors' code if there is any (never modified), our code
(index, detect, evaluate), \path{match-and-score/} (the matching and scoring every method shares), \path{indexes/}
(what bundles are matched against) and \path{runs/} (one folder per experiment). Each folder has a short
\path{README.md}."""


def tex(s: str) -> str:
    return s.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("<", r"\textless{}").replace(">", r"\textgreater{}").replace("&", r"\&").replace("#", r"\#").replace("$", r"\$").replace("%", r"\%")


def desc(s: str) -> str:
    s = tex(s).replace("-\\textgreater{}", r"$\to$")
    for word in ("match/eval*/report.md", "simcache.py", "aletheia-original-code/", "--config"):
        s = s.replace(tex(word), r"\texttt{" + tex(word) + "}")
    return s.replace("--", "-{}-")


def build_tree(spec: str) -> str:
    rows = []
    for line in spec.strip("\n").split("\n"):
        depth = (len(line) - len(line.lstrip(" "))) // 2
        name, kind, what = [x.strip() for x in line.strip().split("|")]
        rows.append((depth, name, kind, what))
    out, stack = [], []
    for i, (d, name, kind, what) in enumerate(rows):
        while stack and stack[-1] >= d:
            out.append("]"); stack.pop()
        out.append(f"[{{{tex(name)}}}, fill={KINDS[kind][0]}, desc={{{desc(what)}}}")
        stack.append(d)
    out += ["]"] * len(stack)
    return "\n".join(out)


def page(m: str, spec: dict) -> str:
    used = []
    for line in spec["tree"].strip("\n").split("\n"):
        k = line.split("|")[1].strip()
        if k not in used and k != "file":
            used.append(k)
    legend = r" \quad ".join(
        rf"\tikz[baseline=-0.6ex]\node[draw,rounded corners=2pt,fill={KINDS[k][0]},minimum width=7mm,minimum height=3mm]{{}}; {KINDS[k][1]}"
        for k in used)
    return PREAMBLE + rf"""
{{\LARGE\bfseries {spec['title']}}}\par
{{\large Folder layout of \path{{{spec.get('path', 'detection-methods/' + m)}/}}}}\par\medskip
\begin{{forest}}
for tree={{grow'=0, folder, draw, rounded corners=2pt, font=\ttfamily\small, inner sep=3pt, s sep={spec.get('ssep', '7pt')}, l sep=7pt,
  anchor=west, child anchor=west, parent anchor=south, line width=0.5pt,
  edge={{gray!80, line width=0.7pt}},
  edge path={{\noexpand\path[\forestoption{{edge}}] (!u.parent anchor) |- (.child anchor)\forestoption{{edge label}};}},
  desc/.style={{tikz+={{\draw[dotted,gray!60] (.east) -- (9.0,0 |- .center);
                       \node[anchor=west,font=\footnotesize,text width=8.2cm,inner sep=1pt] at ([xshift=1mm]9.0,0 |- .center) {{#1}};}}}}}},
before drawing tree={{for descendants={{x/.pgfmath={{x("!u")+(min_x("!u")+max_x("!u"))/2+5mm}}}}}}
{build_tree(spec['tree'])}
\end{{forest}}

\medskip
{{\small {legend}}}

\medskip
{spec['text'].strip()}

{FOOTER if spec.get('footer', True) else ''}
\end{{document}}
"""


def main():
    with tempfile.TemporaryDirectory() as tmp:
        for m, spec in METHODS.items():
            src = Path(tmp) / f"{m}.tex"
            src.write_text(page(m, spec))
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", src.name], cwd=tmp,
                               capture_output=True, text=True)
            if r.returncode:
                print(r.stdout[-3000:]); sys.exit(f"{m}: LaTeX failed")
            log = (Path(tmp) / f"{m}.log").read_text(errors="replace")
            pages = re.search(r"Output written on .*\((\d+) page", r.stdout)
            if "Overfull" in log or (pages and pages.group(1) != "1"):
                print(f"warning: {m}: wider than the page or more than one page")
            dest = REPO / spec.get("path", f"detection-methods/{m}") / "FOLDER_LAYOUT.pdf"
            shutil.copy(Path(tmp) / f"{m}.pdf", dest)
            print("built", dest.relative_to(REPO))


if __name__ == "__main__":
    main()
