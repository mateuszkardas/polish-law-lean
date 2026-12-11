"""D5 triage: Jev vs Snap, same state + same choice question; Snap variant with full statute text, one request per act.
  python run_d5.py [--models jev,snap,snapfull]
"""
import sys, json
from common import JEV, SNAP, run_many, save, ROOT, HERE
sys.path.insert(0, str(ROOT / "tools"))
import d5_triage as T  # noqa

models = (sys.argv[sys.argv.index("--models") + 1] if "--models" in sys.argv else "jev,snap,snapfull").split(",")
rows = [json.loads(l) for l in open(ROOT / "data/flags/d5_triage.jsonl")]
states = [{"act_title": r["act_title"], "act_in_force": r["act_in_force"], "provision": r["text"]} for r in rows]
KIND = T.Q["kind"]
MAXC = 800_000


def unpack(a, key="kind"):
    x = a.get(key) or {}
    return {"kind": x.get("choice"), "probs": x.get("probabilities")}


for m in models:
    if m in ("jev", "snap"):
        cfg = JEV if m == "jev" else SNAP
        res, wall = run_many(cfg, states, T.Q, note=f"snapjev d5 {m}")
        out = [{"i": i, **unpack(r["answers"]), **{k: r[k] for k in ("in_tok", "latency", "retries", "n429", "error")}}
               for i, r in enumerate(res)]
        save(f"d5_{m}.json", {"wall": wall, "rows": out})
    elif m == "snapfull":
        full = json.load(open(HERE / "sets/d5_fulltext.json"))
        by = {}
        for i, r in enumerate(rows):
            by.setdefault(r["act"], []).append(i)
        acts = list(by)
        gstates, trunc = [], []
        for a in acts:
            t = full[a]
            if len(t) > MAXC:  # keep a window around the first unit of this act in the list
                u = rows[by[a][0]]["unit"]
                p = max(0, t.find(f"[{u}]"))
                s = max(0, min(p - MAXC // 2, len(t) - MAXC))
                t = t[s:s + MAXC]
                trunc.append(a)
            gstates.append({"act_title": rows[by[a][0]]["act_title"], "act_in_force": rows[by[a][0]]["act_in_force"],
                            "act_text": t,
                            "provisions": [{"i": k, "unit": rows[j]["unit"], "provision": rows[j]["text"]}
                                           for k, j in enumerate(by[a])]})

        def qs(gi):
            return {f"kind_{k}": {"type": "choice", "criteria": KIND["criteria"], "instructions":
                    f"Consider only the entry with i={k} in `provisions` (its `unit` address is marked as [unit] in "
                    "`act_text`, the full current text of the statute; use it to check transitional, time-limit, "
                    "expiry or conditional rules that apply to this provision). Below, `provision` means that entry's "
                    "text. " + KIND["instructions"]} for k in range(len(by[acts[gi]]))}
        res, wall = run_many(SNAP, gstates, None, note="snapjev d5 snapfull", qs_per_item=qs)
        out = [None] * len(rows)
        for a, r in zip(acts, res):
            for k, j in enumerate(by[a]):
                out[j] = {"i": j, **unpack(r["answers"], f"kind_{k}"), "error": r["error"]}
        reqs = [{"act": a, "chars": len(s["act_text"]), **{k: r[k] for k in ("in_tok", "latency", "retries", "n429", "error")}}
                for a, s, r in zip(acts, gstates, res)]
        save("d5_snapfull.json", {"wall": wall, "truncated": trunc, "requests": reqs, "rows": out})
