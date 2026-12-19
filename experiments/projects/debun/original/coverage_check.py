"""For every instance the refined database (work-final) gets wrong: does the TRUE version's selected code match the
code in the site bundle? Uses Aletheia's own dolospy (tokenizer + winnowing, k/w of config.yaml), unmodified:
  B  = fingerprints of the bundle (Index.addToGroup on the crawled file)
  T  = fingerprints of the true version's pseudo-bundle (work-final index), P = the predicted version's
  L  = B ∩ (all versions of the package): the bundle's code that belongs to the library
  in_T   = |B∩T| / |T|      how much of the selected code is in the bundle
  L_notT = |L \\ T|          library code in the bundle that the selection lacks (another version has it)
  found  = of L_notT, how many are in OTHER .js files of the true version's folder (raw, not selected)
-> original/coverage-check.tsv
"""
import csv, json, os, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
REPO = P.parents[1]
sys.path.insert(0, str(REPO / "aletheia/tools"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
from aletheia_tools.config import load_config  # noqa
from aletheia_tools.util import load_dolospy  # noqa
cfg = load_config(str(P / "config.yaml")); dp = load_dolospy(cfg); K, W = int(cfg.k), int(cfg.w)
SKIP = re.compile(r"(^|/)(node_modules|test|tests|__tests__|spec|docs?|examples?|demos?|benchmarks?)(/|$)")


def hashes(name, code):
    ix = dp.Index(K, W); ix.addToGroup(name, code)
    return set(ix.index.keys()) if isinstance(ix.index, dict) else {h for h, _ in ix.index}


sel = {(e["package"], e["version"]): e for e in json.load(open(P / "original/selection-final.json"))}
gt = {}
for r in csv.DictReader(open(P / "ground-truth/ground-truth-clean.csv")):
    gt[((r["site"] + "__" + r["file"]).replace("/", "__")[:200], r["npm_package"])] = (r["site"], r["file"])
rows = []
for c in csv.DictReader(open(P / "work-final/compare.csv")):
    if c["after_status"] == "correct":
        continue
    pkg, true, pred = c["package"], c["true"], c["after"].split()
    site, file = gt[(c["bundle"], pkg)]
    B = hashes("b", (P / "input/bundles" / site / file).read_text(errors="replace"))
    ix = json.load(open(P / "work-final/index-complete" / f"{pkg}.index.json"))
    ids = {v: i for v, i in ix["identifiers"]}
    byv = {}
    for h, l in ix["index"]:
        for i in l:
            byv.setdefault(i, set()).add(h)
    allp = {h for h, _ in ix["index"]}
    tv = true if true in ids else true + ".0" if true + ".0" in ids else None
    T = byv.get(ids.get(tv), set())
    Pp = byv.get(ids.get(pred[0]), set()) if pred else set()
    L = B & allp
    notT = L - T
    # other files of the true version's folder
    e = sel.get((pkg, tv)); found = "-"; other_files = []
    if e and notT:
        root = Path(e["source_dir"]); picked = set(e.get("files") or [])
        if not picked:
            rec = P / "work-final/selected-files" / pkg / f"{tv}.json"
            picked = {f["path"] for f in json.load(open(rec))["files"]} if rec.exists() else set()
        H = set(); hits = {}
        for dpth, dn, fn in os.walk(root):
            rel = os.path.relpath(dpth, root); rel = "" if rel == "." else rel + "/"
            if SKIP.search(rel): dn[:] = []; continue
            for f in fn:
                if f.endswith((".js", ".mjs", ".cjs")) and rel + f not in picked:
                    try:
                        hs = hashes("f", open(os.path.join(dpth, f), errors="replace").read()) & notT
                    except Exception:
                        continue
                    if hs:
                        hits[rel + f] = len(hs); H |= hs
        found = len(H)
        other_files = sorted(hits, key=lambda x: -hits[x])[:3]
    rows.append([site, pkg, true, " ".join(pred[:3]) + (" …" if len(pred) > 3 else ""), len(B), len(L), len(T),
                 f"{len(B & T) / max(len(T), 1):.2f}", f"{len(B & Pp) / max(len(Pp), 1):.2f}", len(notT), found,
                 "; ".join(f"{f}({hits[f]})" for f in other_files) if other_files else ""])
    print(*rows[-1], sep="\t", flush=True)
with open(P / "original/coverage-check.tsv", "w") as fh:
    fh.write("site\tpackage\ttrue\tpredicted\tbundle_fp\tlibrary_fp_in_bundle\ttrue_fp\tin_T\tin_P\tlib_not_in_T\tfound_in_other_files\ttop_other_files\n")
    for r in rows:
        fh.write("\t".join(map(str, r)) + "\n")
