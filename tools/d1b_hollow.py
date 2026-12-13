"""D1b: regulations whose statutory basis is formally alive but serves only provisions that are gone.

Example that motivated it (results/d3_findings.md #19): art. 4a ust. 10 of the 1993 family-planning act authorises a
regulation on "konsultacje, o których mowa w ust. 6"; ust. 6 applies only "w przypadku, o którym mowa w ust. 1 pkt 4";
pkt 4 lost force in 1997. D1 does not see it (ust. 10 is not repealed), but the regulation regulates nothing.

A unit is *hollow* when it cites at least one unit of its own act and every such citation leads to a unit that is
gone (repealed / missing) or itself hollow (fixed point, cycles count as not hollow). Only explicit internal
citations count (data/flags/refgraph.jsonl, written by d2_refs.py). This is a candidate generator: a hollow unit may
still have content of its own, so every hit is read by hand before it goes anywhere.

Output: data/flags/d1b.jsonl (one row per regulation whose every basis unit in that statute is hollow or gone and at
least one is hollow) and a short summary on stdout.

  python tools/d1b_hollow.py
"""
import collections, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402

GONE = {"repealed", "repealed_gap", "missing"}


def load_graph():
    g = collections.defaultdict(lambda: collections.defaultdict(list))
    state = {}
    for l in open(ROOT / "data/flags/refgraph.jsonl"):
        r = json.loads(l)
        g[r["act"]][r["unit"]].append(r["target"])
        state[(r["act"], r["target"])] = r["state"]
    return g, state


def hollow_fn(g, state):
    memo = {}

    def units_under(act, addr):
        # a cited unit counts with everything below it (citing 'ust. 6' cites the text of ust. 6 and its points)
        return [u for u in g[act] if u == addr or u.startswith(addr + "/")]

    def hollow(act, addr, stack=()):
        key = (act, addr)
        if key in memo:
            return memo[key]
        if key in stack:
            return False
        subs = units_under(act, addr)
        targets = [t for u in subs for t in g[act][u]]
        if not targets:
            memo[key] = False
            return False
        res = all(state.get((act, t)) in GONE or hollow(act, t, stack + (key,)) for t in targets)
        memo[key] = res
        return res

    return hollow


def main():
    g, state = load_graph()
    hollow = hollow_fn(g, state)
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d1.jsonl")]
    by_reg = collections.defaultdict(list)
    for r in rows:
        by_reg[r["reg"]].append(r)
    out = open(ROOT / "data/flags/d1b.jsonl", "w")
    n = collections.Counter()
    for reg, rs in by_reg.items():
        if any(r["verdict"] != "ok" for r in rs):
            n["skip-not-ok-in-d1"] += 1     # D1 already flags or cannot verify it
            continue
        per = []
        for r in rs:
            addrs = [a for a in parse_cite(r["cite"] or "") if a.startswith("art:")]
            if not addrs:
                per.append(None)
                continue
            per.append([(a, hollow(r["basis"], a)) for a in addrs])
        if not per or any(p is None for p in per):
            n["skip-unparsed-basis"] += 1
            continue
        flat = [h for p in per for _a, h in p]
        if all(flat):
            n["hollow"] += 1
            out.write(json.dumps({"reg": reg, "reg_title": rs[0]["reg_title"],
                                  "bases": [{"act": r["basis"], "cite": r["cite"],
                                             "units": [a for a, _h in p],
                                             "cites": sorted({t for a, _h in p for u in g[r["basis"]]
                                                              if u == a or u.startswith(a + "/") for t in g[r["basis"]][u]})}
                                            for r, p in zip(rs, per)]}, ensure_ascii=False) + "\n")
        else:
            n["ok"] += 1
    out.close()
    print(dict(n))


if __name__ == "__main__":
    main()
