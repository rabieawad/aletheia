"""REBUILT — dolospy matching (replaces useCachedIndex of the published server, which used the old Dolos-JS).

What it does
    match({"compartments": {pkg: code}})            -> each compartment vs. the index of its own package
    match({"bundle": code, "packages": [pkg, ...]}) -> the whole bundle vs. the index of each listed package
    Result: {"similarities": {pkg: {version: {"covered", "leftTotal", "rightTotal"}}}}

Why it is faithful
    - All matching is done by the ORIGINAL dolospy (C++): Index.deserialize, Index.matchExternal, Index.matchTokens.
      Nothing is computed here; the numbers are dolospy's Pair fields, exactly the fields the notebooks score.
    - Index files are the ones the ORIGINAL preindexer writes: <index dir>/<pkg>.index.json ('/' -> '+').
    - A package without index file gets {}, like the empty list of the published server; the notebooks
      skip both as "not indexed".
    - matchExternal(code) is tokenize(code) + matchTokens (dolospy src/index.cpp), so tokenizing the whole
      bundle once and calling matchTokens per package gives the same numbers.
"""
import os

import dolospy  # ORIGINAL

loaded = {}  # index files already read, by package


def load_index(index_dir, pkg):
    if pkg not in loaded:
        path = os.path.join(index_dir, pkg.replace("/", "+", 1) + ".index.json")
        loaded[pkg] = dolospy.Index.deserialize(open(path).read()) if os.path.exists(path) else None
        if len(loaded) > 32:  # keep memory bounded: forget the oldest index
            del loaded[next(iter(loaded))]
    return loaded[pkg]


def as_dict(pairs):
    return {p.right: {"covered": p.covered, "leftTotal": p.leftTotal, "rightTotal": p.rightTotal} for p in pairs}


def match(request):
    index_dir = request["indexDir"]
    similarities = {}

    for pkg, code in request.get("compartments", {}).items():
        index = load_index(index_dir, pkg)
        similarities[pkg] = as_dict(index.matchExternal(code)) if index else {}

    if "bundle" in request:
        tokens = dolospy.tokenize(request["bundle"])
        for pkg in request["packages"]:
            index = load_index(index_dir, pkg)
            similarities[pkg] = as_dict(index.matchTokens(tokens)) if index else {}

    return {"similarities": similarities}
