"""D5 helper: for each D5 candidate, the live regulation of the same statute whose title best matches the delegation.

Word-stem overlap (6-letter prefixes of words of 5+ letters, minus boilerplate) between the delegation's object
(text after 'w drodze rozporządzenia') and regulation titles. A high score usually means the regulation exists but
ELI lists another article as its basis (renumbering). Writes data/flags/d5_ranked.jsonl.

  python tools/d5_titlematch.py
"""
import collections, glob, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d5_unimplemented import is_live  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STOP = set("""rozpo sprawi minist właści spraw określ drodze uwzglę mając względ potrze zapewn konieczn szczegó
sposób zakres warunk ustawy ustawa przepis którym których mowa porozu zasięg opinii także oraz również""".split())


def stems(t):
    return {w[:6] for w in re.findall(r"[a-ząćęłńóśźż]{5,}", t.lower())} - STOP


def main():
    regs = collections.defaultdict(list)
    for f in glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json")):
        d = json.load(open(f))
        if d.get("type") != "Rozporządzenie" or not is_live(d):
            continue
        for b in {b["id"] for b in d.get("references", {}).get("Podstawa prawna", []) + d.get("references", {}).get("Podstawa prawna z art.", [])}:
            regs[b].append((d["ELI"], d["title"]))
    out = open(ROOT / "data/flags/d5_ranked.jsonl", "w")
    for l in open(ROOT / "data/flags/d5.jsonl"):
        r = json.loads(l)
        obj = r["text"].split("rozporządzenia", 1)[-1]
        s = stems(obj[:350])
        best = (0.0, None, None)
        for eli, title in regs.get(r["act"], []):
            t = stems(title.split(" w sprawie ", 1)[-1])
            if not s or not t:
                continue
            sc = len(s & t) / len(t)
            if sc > best[0]:
                best = (sc, eli, title)
        r["best_score"], r["best_reg"], r["best_title"] = round(best[0], 2), best[1], best[2]
        out.write(json.dumps(r, ensure_ascii=False) + "\n")
    out.close()


if __name__ == "__main__":
    main()
