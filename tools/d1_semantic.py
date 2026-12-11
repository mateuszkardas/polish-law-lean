"""D1c: the cited basis exists and is live, but does it still authorise THIS regulation?

For each (in-force regulation, live basis provision) pair from data/flags/d1.jsonl, Jev answers
  auth: P(the provision authorises issuing, by regulation, rules on the regulation's subject)
Low P = candidate for "basis renumbered / content changed / ISAP points at the wrong unit".
Jev is a pointer, not evidence: every low pair is re-checked (Snap, Qwen, then a human/Claude read).

  python tools/d1_semantic.py calibrate      # 40 true pairs + 40 shuffled pairs, prints separation
  python tools/d1_semantic.py run            # all live pairs -> data/flags/d1c_jev.jsonl
Spend is recorded in data/spend.jsonl (provider typesafe).
"""
import json, random, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # vendored tools/jevlib.py
import keys, budget  # noqa: E402
import os
os.environ.setdefault("TYPESAFE_AI_API_KEY", keys.get("TYPESAFE_AI_API_KEY"))
import jevlib  # noqa: E402
from jevlib import batch, noul, value  # noqa: E402
from plcite import parse_cite  # noqa: E402

Q = {
    "auth": noul(
        "`provision` is a provision of a Polish statute (in Polish). `regulation_title` is the title of a Polish "
        "regulation (rozporządzenie). Answer yes if `provision` itself instructs or allows an authority to issue a "
        "regulation (\"określi, w drodze rozporządzenia\", \"może określić, w drodze rozporządzenia\" or similar) whose "
        "subject matter covers the subject in `regulation_title`. Answer no if `provision` contains no such "
        "authorisation, or authorises a regulation on a clearly different subject."),
}


def load_texts():
    texts = collections.defaultdict(dict)
    for f in ["data/units.jsonl", "data/units_pdf.jsonl"]:   # pdf second: overrides with fresher text
        p = ROOT / f
        if not p.exists():
            continue
        for l in open(p):
            u = json.loads(l)
            texts[u["eli"]][u["addr"]] = u["text"]
    return texts


def unit_text(texts, eli, addr, limit=3000):
    d = texts.get(eli, {})
    if addr not in d:
        return None
    parts = [d[addr]] + [d[a] for a in sorted(d) if a.startswith(addr + "/")]
    t = " ".join(p for p in parts if p)
    if len(t) < 120 and "/" in addr:            # short pkt: add the parent's lead-in
        parent = addr.rsplit("/", 1)[0]
        t = (d.get(parent, "") + " … " + t).strip()
    return t[:limit]


def pairs(texts):
    out = []
    for l in open(ROOT / "data/flags/d1.jsonl"):
        r = json.loads(l)
        if r["verdict"] != "ok" or not r.get("cite"):
            continue
        addrs = parse_cite(r["cite"])
        if not addrs:
            continue
        # the authorisation sits in the ust./art. level, not in the list items: cut at pkt
        a = addrs[0].split("/pkt:")[0]
        t = unit_text(texts, r["basis"], a)
        if t:
            out.append({"reg": r["reg"], "reg_title": r["reg_title"], "basis": r["basis"], "cite": r["cite"], "addr": a, "provision": t})
    return out


def run_jev(items):
    budget.guard("typesafe", est_usd=sum(len(i["provision"]) + len(i["reg_title"]) for i in items) / 3.5 / 1e6 * 0.042 * 1.5)
    before = jevlib._usage["input_tokens"]
    res = batch(items, Q, state=lambda it: {"provision": it["provision"], "regulation_title": it["reg_title"]})
    cost = (jevlib._usage["input_tokens"] - before) / 1e6 * jevlib.PRICE_PER_M_INPUT
    budget.record("typesafe", cost, model="jev-latest", note=f"d1_semantic {len(items)} items")
    print(jevlib.usage_report(), file=sys.stderr)
    return res


def main():
    mode = sys.argv[1]
    texts = load_texts()
    ps = pairs(texts)
    print(f"live pairs with text: {len(ps)}", file=sys.stderr)
    if mode == "calibrate":
        random.seed(7)
        pos = random.sample(ps, 40)
        neg = []
        for p in random.sample(ps, 60):
            other = random.choice([q for q in ps if q["basis"] != p["basis"]])
            neg.append({**p, "provision": other["provision"], "neg": True})
            if len(neg) == 40:
                break
        res = run_jev(pos + neg)
        sp = sorted(value(r["answers"], "auth") for r in res[:40])
        sn = sorted(value(r["answers"], "auth") for r in res[40:])
        print("true pairs  P(auth):", [round(x, 2) for x in sp])
        print("shuffled    P(auth):", [round(x, 2) for x in sn])
        for r in res[:40]:
            v = value(r["answers"], "auth")
            if v < 0.5:
                it = r["item"]
                print(f"\nLOW {v:.2f} {it['reg']} | {it['reg_title'][:120]}\n    {it['basis']} {it['cite']}: {it['provision'][:300]}")
    else:
        res = run_jev(ps)
        with open(ROOT / "data/flags/d1c_jev.jsonl", "w") as f:
            for r in res:
                it = dict(r["item"])
                it["p_auth"] = value(r["answers"], "auth") if not r.get("error") else None
                it["error"] = r.get("error")
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        print("written", len(res))


if __name__ == "__main__":
    main()
