"""Contrastive fine-tuning of jina-code-embeddings-0.5b on the index-side training set (build_dataset.py).

Per step: a batch of B anchors (no two of the same package+name, i.e. never two members of one lineage), two
different views of each anchor (one of them the JSNorm view the runs embed, by default) -> 2B texts, plus the
mined hard negatives (JSNorm view, same package, another function) as extra candidates.
Loss: symmetric InfoNCE (temperature --tau) over all candidates. Masked out, never a negative:
  the anchor's own other view, any candidate with the same JSNorm text, any candidate with the same package+name
  (same lineage). Lineage members are never positives either: positives are only views of the SAME function.
Model: LoRA (peft) on the attention + MLP projections, last-token pooling, left padding, the code2code document
prefix (the same text embed.py puts in front of every function). At the end the adapter is merged and the full
model saved to <out>/model, a folder embed.py loads with --model-path.

Resumable: on SIGUSR1 (Slurm time limit) or every --save-every steps it saves adapter + optimizer + step to
<out>/ckpt and exits with code 99 (job_train.slurm resubmits).

  python contrastive/train.py --data <dir with contrastive-part*.tgz> --out <dir> [--workdir $TMPDIR]
"""
import argparse
import json
import math
import os
import random
import signal
import sys
import tarfile
import time
from pathlib import Path

import torch
import torch.nn.functional as F

PREFIX = "Candidate code snippet:\n"
VIEWS = ["raw", "swc", "mangled", "norm_mangled", "norm"]
STOP = False


def on_usr1(*_):
    global STOP
    STOP = True


def load(data: Path, work: Path):
    work.mkdir(parents=True, exist_ok=True)
    rows = []
    for p in sorted(data.glob("contrastive-part*.tgz")):
        with tarfile.open(p) as tf:
            tf.extractall(work, filter="data")
        f = work / p.name.replace(".tgz", ".jsonl")
        with open(f, encoding="utf-8") as fh:
            rows.extend(json.loads(l) for l in fh)
        f.unlink()   # unpacked one part at a time, deleted at once: no loose files left
    rows.sort(key=lambda r: r["i"])
    assert all(r["i"] == k for k, r in enumerate(rows)), "anchor indices are not contiguous"
    return rows


def batches(rows, bsz, seed, val_pkgs):
    """Shuffled anchors, greedily packed so a batch never holds two of the same (package, name)."""
    rng = random.Random(seed)
    order = [k for k, r in enumerate(rows) if r["pkg"] not in val_pkgs]
    rng.shuffle(order)
    pending, out = order, []
    while pending:
        cur, keys, rest = [], set(), []
        for k in pending:
            r = rows[k]
            key = (r["ds"], r["pkg"], r["name"]) if r["name"] else None
            if len(cur) < bsz and (key is None or key not in keys):
                cur.append(k)
                if key:
                    keys.add(key)
            else:
                rest.append(k)
            if len(cur) == bsz and len(rest) > 4 * bsz:   # keep the pass linear
                out.append(cur)
                cur, keys = [], set()
        if cur:
            out.append(cur)
        pending = rest if len(rest) < len(pending) else []
    return out


def pick_views(r, rng, anchor_norm):
    have = [v for v in VIEWS if r["views"].get(v)]
    if anchor_norm and "norm" in have:
        a = "norm"
        others = [v for v in have if v != "norm" and r["views"][v] != r["views"]["norm"]]
    else:
        a = rng.choice(have)
        others = [v for v in have if v != a and r["views"][v] != r["views"][a]]
    b = rng.choice(others) if others else a
    return r["views"][a], r["views"][b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--workdir", type=Path, default=Path(os.environ.get("TMPDIR", "/tmp")) / "contrastive")
    ap.add_argument("--model", default="jinaai/jina-code-embeddings-0.5b")
    ap.add_argument("--batch", type=int, default=64, help="anchors per step (2 views each)")
    ap.add_argument("--hard", type=int, default=1, help="hard negatives used per anchor")
    ap.add_argument("--max-tokens", type=int, default=512)
    ap.add_argument("--epochs", type=float, default=1.0)
    ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--tau", type=float, default=0.05)
    ap.add_argument("--lora-r", type=int, default=16)
    ap.add_argument("--anchor-norm", type=float, default=0.7, help="share of pairs whose first view is JSNorm")
    ap.add_argument("--val-packages", type=int, default=10,
                    help="top-50 packages held out for validation (written to <out>/model/training.json; 0: train on everything, validation then\n                    uses fixed batches drawn from all anchors, a progress check, not a held-out score)")
    ap.add_argument("--save-every", type=int, default=500)
    ap.add_argument("--max-steps", type=int, default=0, help="test: stop after N steps")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    signal.signal(signal.SIGUSR1, on_usr1)
    a.out.mkdir(parents=True, exist_ok=True)
    ckpt = a.out / "ckpt"

    from peft import LoraConfig, PeftModel, get_peft_model
    from transformers import AutoModel, AutoTokenizer

    t0 = time.time()
    rows = load(a.data, a.workdir)
    pkgs = sorted({r["pkg"] for r in rows if r["ds"] == "top-50"})
    val_pkgs = set(random.Random(1).sample(pkgs, min(a.val_packages, len(pkgs))))
    plan = batches(rows, a.batch, 0, val_pkgs)
    total = math.ceil(len(plan) * a.epochs) if not a.max_steps else min(a.max_steps, math.ceil(len(plan) * a.epochs))
    print(f"{len(rows):,} anchors, {len(plan):,} batches per epoch, {total:,} steps; "
          f"validation packages: {sorted(val_pkgs)} ({time.time() - t0:.0f} s)", flush=True)

    dtype = torch.bfloat16 if a.device == "cuda" else torch.float32
    tok = AutoTokenizer.from_pretrained(a.model, padding_side="left")
    base = AutoModel.from_pretrained(a.model, dtype=dtype)
    base.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    base.enable_input_require_grads()
    if (ckpt / "adapter_config.json").exists():
        model = PeftModel.from_pretrained(base, ckpt, is_trainable=True)
        state = json.loads((ckpt / "state.json").read_text())
    else:
        cfg = LoraConfig(r=a.lora_r, lora_alpha=2 * a.lora_r, lora_dropout=0.05,
                         target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"])
        model = get_peft_model(base, cfg)
        state = {"step": 0, "log": []}
    model.to(a.device).train()
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=a.lr, weight_decay=0.01)
    if (ckpt / "opt.pt").exists():
        opt.load_state_dict(torch.load(ckpt / "opt.pt", map_location=a.device))
    warm = max(1, total // 50)
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: min(1.0, (s + 1) / warm) * 0.5 * (1 + math.cos(math.pi * min(1.0, s / max(1, total)))))
    for _ in range(state["step"]):
        sched.step()
    model.print_trainable_parameters()

    def embed(texts):
        enc = tok([PREFIX + t for t in texts], padding=True, truncation=True, max_length=a.max_tokens,
                  return_tensors="pt").to(a.device)
        h = model(**enc).last_hidden_state[:, -1]          # left padding: the last position is the last token
        return F.normalize(h.float(), dim=-1)

    def loss_of(ks, rng):
        q_txt, k_txt, k_ids = [], [], []
        for k in ks:
            x, y = pick_views(rows[k], rng, rng.random() < a.anchor_norm)
            q_txt.append(x)
            k_txt.append(y)
            k_ids.append(k)
        for k in ks:
            for n in rows[k]["neg"][:a.hard]:
                if rows[n]["views"].get("norm"):
                    k_txt.append(rows[n]["views"]["norm"])
                    k_ids.append(n)
        q, kk = embed(q_txt), embed(k_txt)
        B = len(ks)
        # mask: same JSNorm text or same lineage (package + name) as the query anchor, except its own positive
        nq = [rows[k]["views"]["norm"] for k in ks]
        lq = [(rows[k]["ds"], rows[k]["pkg"], rows[k]["name"]) if rows[k]["name"] else None for k in ks]
        mask = torch.zeros(B, len(k_ids), dtype=torch.bool)
        for i in range(B):
            for j, n in enumerate(k_ids):
                if j == i:
                    continue
                r = rows[n]
                if r["views"]["norm"] == nq[i] or (lq[i] and (r["ds"], r["pkg"], r["name"]) == lq[i]):
                    mask[i, j] = True
        mask = mask.to(a.device)
        lab = torch.arange(B, device=a.device)
        s = (q @ kk.T / a.tau).masked_fill(mask, -1e4)
        s2 = (kk[:B] @ q.T / a.tau).masked_fill(mask[:, :B].T, -1e4)   # keys -> queries (in-batch part)
        return 0.5 * (F.cross_entropy(s, lab) + F.cross_entropy(s2, lab)), (s.argmax(1) == lab).float().mean().item()

    def save():
        ckpt.mkdir(exist_ok=True)
        model.save_pretrained(ckpt)
        torch.save(opt.state_dict(), ckpt / "opt.pt")
        (ckpt / "state.json").write_text(json.dumps(state))

    def validate(n=20):
        model.eval()
        if val_pkgs:   # batches of the held-out packages only
            # exclude EVERY other package name (rows of the other datasets too, not only the other top-50 packages):
            # otherwise every batch mixes in other-dataset rows, the filter drops them all and validation is empty (0/0)
            other = {r["pkg"] for r in rows} - val_pkgs
            vb = [b for b in batches(rows, a.batch, 7, other) if all(rows[k]["pkg"] in val_pkgs for k in b)]
        else:          # nothing held out: the same fixed batches every time, from all anchors
            vb = batches(rows, a.batch, 7, set())
        vb = vb[:n]
        ls, acc = [], []
        with torch.no_grad():
            for b in vb:
                lo, ac = loss_of(b, random.Random(3))
                ls.append(lo.item())
                acc.append(ac)
        model.train()
        return sum(ls) / max(1, len(ls)), sum(acc) / max(1, len(acc))

    if state["step"] == 0:
        vl, va = validate()
        state["log"].append({"step": 0, "val_loss": vl, "val_top1": va})
        print(f"before training: validation loss {vl:.4f}, top-1 {va:.3f}", flush=True)
    rng = random.Random(state["step"])
    t1, run_loss = time.time(), []
    while state["step"] < total and not STOP:
        ep, b = divmod(state["step"], len(plan))
        ks = plan[b] if ep == 0 else batches(rows, a.batch, ep, val_pkgs)[b]
        loss, acc = loss_of(ks, rng)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
        state["step"] += 1
        run_loss.append(loss.item())
        if state["step"] % 50 == 0:
            print(f"step {state['step']}/{total} loss {sum(run_loss) / len(run_loss):.4f} top-1 {acc:.3f} "
                  f"lr {sched.get_last_lr()[0]:.2e} {(time.time() - t1) / len(run_loss):.2f} s/step", flush=True)
            run_loss, t1 = [], time.time()
        if state["step"] % a.save_every == 0:
            vl, va = validate()
            state["log"].append({"step": state["step"], "val_loss": vl, "val_top1": va})
            print(f"step {state['step']}: validation loss {vl:.4f}, top-1 {va:.3f}", flush=True)
            save()
    if state["step"] < total:
        save()
        print(f">>> stopped at step {state['step']}/{total}; checkpoint saved, resubmit to continue", flush=True)
        sys.exit(99)
    vl, va = validate()
    state["log"].append({"step": state["step"], "val_loss": vl, "val_top1": va})
    save()
    merged = model.merge_and_unload()
    merged.save_pretrained(a.out / "model")
    tok.save_pretrained(a.out / "model")
    (a.out / "model" / "training.json").write_text(json.dumps({"args": {k: str(v) for k, v in vars(a).items()}, "val_packages": sorted(val_pkgs),
                                                              "log": state["log"]}, indent=1))
    print(f">>> done: {state['step']} steps, validation loss {vl:.4f}, top-1 {va:.3f}; model in {a.out / 'model'}",
          flush=True)


if __name__ == "__main__":
    main()
