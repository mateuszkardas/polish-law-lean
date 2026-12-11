"""D1c: P(auth) from Jev and Snap on identical states/questions; plus Snap batched variant.
  python run_d1.py SETNAME [--models jev,snap,snapbatch] [--batch 40]
"""
import sys, json
from common import JEV, SNAP, run_many, save, load_set, ROOT
sys.path.insert(0, str(ROOT / "tools"))
import d1_semantic as D1  # noqa

name = sys.argv[1]
models = (sys.argv[sys.argv.index("--models") + 1] if "--models" in sys.argv else "jev,snap,snapbatch").split(",")
B = int(sys.argv[sys.argv.index("--batch") + 1]) if "--batch" in sys.argv else 40
items = load_set(name + ".jsonl")
states = [{"provision": it["provision"], "regulation_title": it["reg_title"]} for it in items]
AUTH = D1.Q["auth"]["instructions"]

for m in models:
    if m in ("jev", "snap"):
        cfg = JEV if m == "jev" else SNAP
        res, wall = run_many(cfg, states, D1.Q, note=f"snapjev d1 {name} {m}")
        out = [{"label": it["label"], "p": (r["answers"].get("auth") or {}).get("noul"), **{k: r[k] for k in
                ("in_tok", "latency", "retries", "n429", "error")}} for it, r in zip(items, res)]
        save(f"d1_{name}_{m}.json", {"wall": wall, "rows": out})
    elif m == "snapbatch":
        # shuffle order deterministically so labels are not grouped within a request
        import random
        idx = list(range(len(items)))
        random.Random(5).shuffle(idx)
        groups = [idx[s:s + B] for s in range(0, len(idx), B)]
        gstates = [{"pairs": [{"i": k, **states[j]} for k, j in enumerate(g)]} for g in groups]

        def qs(gi):
            return {f"auth_{k}": {"type": "noul", "instructions":
                    f"Consider only the entry with i={k} in `pairs`; below, `provision` and `regulation_title` mean "
                    f"that entry's fields. " + AUTH} for k in range(len(groups[gi]))}
        res, wall = run_many(SNAP, gstates, None, note=f"snapjev d1 {name} snapbatch{B}", qs_per_item=qs)
        p = [None] * len(items)
        for g, r in zip(groups, res):
            for k, j in enumerate(g):
                p[j] = (r["answers"].get(f"auth_{k}") or {}).get("noul")
        reqs = [{k: r[k] for k in ("in_tok", "latency", "retries", "n429", "error")} for r in res]
        save(f"d1_{name}_snapbatch.json", {"wall": wall, "batch": B, "requests": reqs,
                                           "rows": [{"label": it["label"], "p": pp} for it, pp in zip(items, p)]})
