"""Property-order graph matching (version evidence independent of Aletheia's winnowing).
Minifiers rename locals but keep property names (`.name`, `{name: ...}`) and their order. For a file we take the
sequence of property names and build a graph of edges between consecutive names (a -> b). For every indexed release
of the library (hand/explicit.tsv picks) the same graph is built from its code. Edges that every release has carry no
version information; a release's score is the number of the file's version-specific edges it contains.
Usage: python3 dataset-constructor/debun/agentic-indexing/prop_graph.py <cases.tsv>   (site, library, file, [expected])
"""
import csv, os, re, sys, collections, urllib.parse
PROJ = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "results", "debun")
NPM = {"lodash.js": "lodash", "underscore.js": "underscore", "three.js": "three", "jqueryui": "jquery-ui"}
CMT = re.compile(r"/\*.*?\*/|(?<![:\\\"'])//[^\n]*", re.S)
PROP = re.compile(r"\.\s*([A-Za-z_$][\w$]{2,})|[{,]\s*([A-Za-z_$][\w$]{2,}|\"[A-Za-z_$][\w$]{2,}\")\s*:(?!:)")
STOP = {"prototype", "length", "call", "apply", "push", "exports", "default", "value", "join", "slice", "this"}


def edges(text):
    seq = [(a or b).strip('"') for a, b in PROP.findall(CMT.sub(" ", text))]
    seq = [s for s in seq if s not in STOP]
    return {(a, b) for a, b in zip(seq, seq[1:]) if a != b}


def vkey(v):
    return [int(x) if x.isdigit() else -1 for x in re.split(r"[.\-]", v)[:3]]


_tab = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(PROJ, "hand/explicit.tsv")), delimiter="\t"):
    _tab[r["package"]].append(r)
_cache = {}


def release_graphs(pkg):
    if pkg not in _cache:
        g = {}
        for r in _tab[pkg]:
            if "-" in r["version"] or (pkg == "lodash" and r["version"] == "4.17.16"):
                continue
            t = []
            for f in r["files"].split(";"):
                try:
                    t.append(open(os.path.join(r["source_dir"].strip(), f), errors="ignore").read())
                except OSError:
                    pass
            g[r["version"]] = edges("\n".join(t))
        _cache[pkg] = g
    return _cache[pkg]


def match(pkg, text):
    gs = release_graphs(pkg)
    allv = set.intersection(*gs.values())
    anyv = set.union(*gs.values())
    disc = (edges(text) & anyv) - allv
    sc = {v: len(disc & e) for v, e in gs.items()}
    best = max(sc.values()) if sc else 0
    top = sorted((v for v, s in sc.items() if s == best), key=vkey)
    ranked = sorted(sc.items(), key=lambda x: -x[1])
    return top, best, len(disc), ranked


if __name__ == "__main__":
    for line in open(sys.argv[1]):
        p = line.rstrip("\n").split("\t")
        if len(p) < 3 or p[0] == "site":
            continue
        site, lib, f = p[:3]
        exp = p[3] if len(p) > 3 else ""
        pkg = NPM.get(lib, lib)
        path = os.path.join(os.path.dirname(os.path.dirname(PROJ)), "dataset/debun/bundles/bundles", site, f)
        path = path if os.path.isfile(path) else urllib.parse.unquote(path)
        if not os.path.isfile(path):
            print(f"{site}\t{lib}\tno file")
            continue
        if pkg not in _tab:
            print(f"{site}\t{lib}\tnot indexed")
            continue
        top, best, nd, ranked = match(pkg, open(path, errors="ignore").read())
        span = f"{top[0]}..{top[-1]} ({len(top)})" if len(top) > 3 else ", ".join(top)
        hit = "" if not exp else ("OK" if exp in top else "MISS")
        runner = next((f"{v}:{s}" for v, s in ranked if v not in top), "")
        print(f"{site}\t{lib}\t{span}\t{best}/{nd} edges\tnext {runner}\t{exp}\t{hit}")
