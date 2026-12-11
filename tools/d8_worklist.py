"""D8 reading list: flags + local-LLM triage -> results/d8_worklist.md, one row per (statute, EU act).

Drops units that amend another act (quoted new wording: the citation belongs to the amended act) and pairs the
model judged 'title_or_list' only. Order: statute enacted after the EU act expired ('born dead') first, then
'operative' by confidence, then the rest. Every row is a candidate until read.

  .venv/bin/python tools/d8_worklist.py
"""
import collections, csv, json, re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from d8_eu_refs import load_units

ROOT = Path(__file__).resolve().parent.parent
AMEND = re.compile(r"otrzymuje brzmienie|dodaje się|skreśla się|w brzmieniu:|wprowadza się następujące zmiany", re.I)
AMENDING_ACT = re.compile(r"\bo zmianie\b|przepisy wprowadzające|o wprowadzeniu|\bzmieniająca\b|o redukcji|o ułatwieniu|deregulac", re.I)


def main():
    meta = {r["eli"]: r for r in csv.DictReader(open(ROOT / "data/flags/statutes_meta.csv"))}
    units, _ = load_units()
    tri = {(r["eli"], r["addr"], r["celex"]): r for r in map(json.loads, open(ROOT / "data/flags/d8_triage.jsonl"))}
    st = json.loads((ROOT / "data/cache/eurlex/status.json").read_text())
    cites = {(c["eli"], c["addr"], c["celex"]): c for c in map(json.loads, open(ROOT / "data/flags/d8_cites.jsonl"))}
    groups = collections.defaultdict(list)
    dropped = collections.Counter()
    for f in map(json.loads, open(ROOT / "data/flags/d8.jsonl")):
        k = (f["eli"], f["addr"], f["celex"])
        if AMENDING_ACT.search(meta.get(f["eli"], {}).get("tytul", "")):
            dropped["amending-act"] += 1
            continue
        if AMEND.search(units.get((f["eli"], f["addr"]), ("", 0))[0] or ""):
            dropped["amending-unit"] += 1
            continue
        groups[(f["eli"], f["celex"])].append((f, tri.get(k, {"verdict": "untriaged", "confidence": 0})))
    rows = []
    for (eli, cx), items in groups.items():
        verdicts = collections.Counter(t["verdict"] for _, t in items)
        if set(verdicts) <= {"title_or_list"}:
            dropped["title-only pair"] += 1
            continue
        born = meta.get(eli, {}).get("data_aktu", "") > items[0][0]["eov"]
        op = max((t["confidence"] for _, t in items if t["verdict"] == "operative"), default=0)
        rows.append((not born, -op, eli, cx, items, verdicts, born))
    rows.sort(key=lambda r: r[:4])
    out = ["# D8: odesłania obowiązujących ustaw do aktów UE, które już nie obowiązują (lista do czytania)", "",
           "Generowane przez `tools/d8_worklist.py`. Kandydaci, nie znaleziska: każdy wiersz trzeba przeczytać.",
           f"Pominięte: {dict(dropped)}. Wierszy: {len(rows)} (para ustawa – akt UE).", "",
           "| # | Ustawa (data) | Akt UE | Koniec mocy | Uchylony przez | Przepisy | Qwen | Uwaga |",
           "|---|---|---|---|---|---|---|---|"]
    for n, (_, _, eli, cx, items, verdicts, born) in enumerate(rows, 1):
        m = meta.get(eli, {})
        units = ", ".join(sorted({f["addr"] for f, _ in items})[:6])
        v = " ".join(f"{k}:{c}" for k, c in verdicts.most_common())
        out.append(f"| {n} | {eli} {m.get('tytul', '')[:60]} ({m.get('data_aktu', '')}) | {cx} | {items[0][0]['eov']} | "
                   f"{', '.join(st.get(cx, {}).get('repealed_by', []))} | {units} | {v} | {'**ustawa późniejsza**' if born else ''} |")
    (ROOT / "results/d8_worklist.md").write_text("\n".join(out) + "\n")
    print(len(rows), "rows;", dict(dropped), "; born dead:", sum(1 for r in rows if r[6]),
          "; with operative:", sum(1 for r in rows if r[1] < 0))


if __name__ == "__main__":
    main()
