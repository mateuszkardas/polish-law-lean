"""Build evaluation sets (labels only from existing ground truth) -> sets/*.jsonl"""
import json, random, re, sys, collections, ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "sets"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "tools"))
from plcite import parse_cite  # noqa
import d1_semantic as D1  # noqa  (imports jevlib, sets env key; no calls)


def dump(name, rows):
    with open(OUT / name, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(name, len(rows), collections.Counter(r.get("label") for r in rows))


# ordered full texts for selected acts
d5 = [json.loads(l) for l in open(ROOT / "data/flags/d5_triage.jsonl")]
need_full = {r["act"] for r in d5}

texts = collections.defaultdict(dict)
order = {"pdf": collections.defaultdict(list), "lex": collections.defaultdict(list)}
for f, tag in [("data/units.jsonl", "lex"), ("data/units_pdf.jsonl", "pdf")]:
    for l in open(ROOT / f):
        u = json.loads(l)
        texts[u["eli"]][u["addr"]] = u["text"]
        if u["eli"] in need_full:
            order[tag][u["eli"]].append((u["addr"], u["text"]))
print("texts loaded", len(texts), file=sys.stderr)

# ---------------- D1
ps = D1.pairs(texts)
print("live pairs", len(ps))
# A: exact replication of `calibrate`
random.seed(7)
pos = random.sample(ps, 40)
neg = []
for p in random.sample(ps, 60):
    other = random.choice([q for q in ps if q["basis"] != p["basis"]])
    neg.append({**p, "provision": other["provision"], "neg": True})
    if len(neg) == 40:
        break
dump("d1_calib.jsonl", [{**p, "label": 1} for p in pos] + [{**n, "label": 0} for n in neg])

# B: larger cross-statute shuffle (150+150), seed 11
rng = random.Random(11)
posB = rng.sample(ps, 150)
negB = []
for p in rng.sample(ps, 150):
    other = rng.choice([q for q in ps if q["basis"] != p["basis"]])
    negB.append({**p, "provision": other["provision"], "neg_src": other["basis"] + " " + other["addr"], "label": 0})
dump("d1_big.jsonl", [{**p, "label": 1} for p in posB] + negB)

# C: hard negatives: another delegation from the SAME statute (contains 'w drodze rozporządze'),
#    not cited by any live regulation with this title, not ancestor/descendant of the true unit
cited = collections.defaultdict(set)
for p in ps:
    cited[p["reg"]].add((p["basis"], p["addr"]))
rngC = random.Random(13)
posC, negC = [], []
for p in rngC.sample(ps, 400):
    if len(negC) >= 100:
        break
    cands = [a for a, t in texts[p["basis"]].items()
             if a.count("/") <= 1 and a.startswith("art:") and "w drodze rozporządze" in t
             and not (a == p["addr"] or a.startswith(p["addr"] + "/") or p["addr"].startswith(a + "/"))
             and (p["basis"], a) not in cited[p["reg"]] and a.split("/")[0] != p["addr"].split("/")[0]]
    if not cands:
        continue
    a = rngC.choice(cands)
    t = D1.unit_text(texts, p["basis"], a)
    if not t:
        continue
    posC.append({**p, "label": 1})
    negC.append({**p, "provision": t, "addr": a, "neg_src": "same statute " + a, "label": 0})
dump("d1_hard.jsonl", posC + negC)

# D: M1 silver: preamble unit (binding) = positive, ISAP-cited different unit = negative
sys.path.insert(0, str(ROOT / "tools"))
import m1_report  # noqa
silverD = []
for l in open(ROOT / "data/flags/m1.jsonl"):
    r = json.loads(l)
    if r["verdict"] != "isap_differs" or int(r["reg"].split("/")[1]) < 2000:
        continue
    diffs = r["diffs"] if isinstance(r["diffs"], list) else ast.literal_eval(r["diffs"])
    for d in diffs:
        if not d.get("preamble") or m1_report.classify(d["isap"], d["preamble"]) != "differs":
            continue
        ia = [a.split("/pkt:")[0] for a in parse_cite(d["isap"])]
        pa = [a.split("/pkt:")[0] for a in parse_cite(d["preamble"])]
        if not ia or not pa or set(ia) & set(pa):
            continue
        it, pt = D1.unit_text(texts, d["basis"], ia[0]), D1.unit_text(texts, d["basis"], pa[0])
        if not it or not pt:
            continue
        base = {"reg": r["reg"], "reg_title": r["reg_title"], "basis": d["basis"]}
        silverD.append({**base, "addr": pa[0], "cite": d["preamble"], "provision": pt, "label": 1})
        silverD.append({**base, "addr": ia[0], "cite": d["isap"], "provision": it, "label": 0})
dump("d1_m1silver.jsonl", silverD)

# ---------------- D5 full statute texts (for the Snap long-context variant)
full = {}
for eli in need_full:
    src = order["pdf"].get(eli) or order["lex"].get(eli) or []
    full[eli] = "\n".join(f"[{a}] {t}" for a, t in src)
json.dump(full, open(OUT / "d5_fulltext.json", "w"), ensure_ascii=False)
print("full texts", len(full), "max chars", max(len(v) for v in full.values()),
      "empty", sum(1 for v in full.values() if not v))

# D1 full statute texts for set C basis statutes (for possible variant)
