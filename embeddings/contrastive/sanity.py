"""Sanity check of a fine-tuned model, loaded the way embed.py loads it (models.get_model + --model-path).

For N anchors of the training set: embed the JSNorm view (what the runs embed) and the mangled / raw views, then
  top-1: share of mangled (and raw) views whose nearest JSNorm view is their own function
  pos / neg: mean cosine to the own JSNorm view vs to the mined hard negative
for the base model and the fine-tuned one. After training, top-1 and the pos-neg gap should be higher.

  python contrastive/sanity.py --data <dataset dir> --model <fine-tuned model dir> [--n 500]
"""
import argparse
import json
import random
import sys
import tarfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import get_model  # noqa: E402


def score(m, rows, idx):
    enc = lambda t: np.asarray(m.encode([x[:2000] for x in t]), np.float32)
    norm = enc([r["views"]["norm"] for r in rows])
    out = {}
    for v in ("mangled", "raw"):
        q = enc([r["views"].get(v) or r["views"]["swc"] for r in rows])
        out[f"top1_{v}->norm"] = round(float(((q @ norm.T).argmax(1) == np.arange(len(rows))).mean()), 4)
    q = enc([r["views"].get("mangled") or r["views"]["swc"] for r in rows])
    pos = (q * norm).sum(1)
    neg = [float(q[i] @ enc([idx[r["neg"][0]]["views"]["norm"]])[0]) for i, r in enumerate(rows) if r["neg"]]
    out |= {"cos_pos": round(float(pos.mean()), 4), "cos_hard_neg": round(float(np.mean(neg)), 4) if neg else None}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--base", default="jinaai/jina-code-embeddings-0.5b")
    ap.add_argument("--n", type=int, default=500)
    a = ap.parse_args()
    rows = []
    for p in sorted(a.data.glob("contrastive-part*.tgz")):
        with tarfile.open(p) as tf:
            for mem in tf:
                rows += [json.loads(l) for l in tf.extractfile(mem).read().decode("utf-8", "surrogatepass").split("\n") if l]
    idx = {r["i"]: r for r in rows}
    sample = random.Random(5).sample(rows, min(a.n, len(rows)))
    res = {}
    for name, path in (("base", a.base), ("fine-tuned", a.model)):
        m = get_model("jina-code-0.5b", model_path=path)
        m.load()
        res[name] = score(m, sample, idx)
        print(name, json.dumps(res[name]), flush=True)
        m.free_memory()
        del m
    ok = res["fine-tuned"]["top1_mangled->norm"] >= res["base"]["top1_mangled->norm"]
    print(">>> SANITY", "OK" if ok else "WORSE THAN BASE", flush=True)


if __name__ == "__main__":
    main()
