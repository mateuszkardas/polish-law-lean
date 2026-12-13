"""Audit of D5 'since' dates (day the delegating provision got its current wording).

For each delegation with a 'since' date: the published texts of the statute's amending acts that change that
article (found via ELI 'Akty zmieniające' and a text match), or the statute's own published text when the
wording is original, go to SubQ Savant, which must quote the amending point and the entry-into-force rule that
governs it (exceptions and later postponements included). Companion to tools/d5_date_audit.py.

Output: results/d5_since_audit.jsonl. Run: uv run --no-project python tools/d5_since_audit.py [workers=3]
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d3_date_audit as d3

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "d5_since_audit.jsonl"
PACK = 2200000


def amending_acts(st, art):
    pat = re.compile(r"w art\. " + art + r"\b|art\. " + art + r" otrzymuje|dodaje się art\. [\w ,i–-]*\b" + art + r"\b")
    out = []
    for am in d3.amenders(st):
        t = d3.text(am, "O")
        if t and pat.search(t):
            out.append(am)
    return out


PROMPT = """Jesteś legislatorem. Dla każdego ustalenia sprawdź, od kiedy przepis upoważniający („unit”) ma obecne brzmienie. Poniżej są teksty ogłoszone ustaw, które ten artykuł zmieniały (albo samej ustawy, gdy brzmienie jest pierwotne), z datami z ELI.

Dla KAŻDEGO ustalenia:
1. Znajdź ostatnią zmianę jednostki unit (albo jej dodanie) i zacytuj przepis zmieniający z oznaczeniem (np. „art. 30 pkt 5 lit. d”).
2. Ustal, kiedy ten konkretny przepis wszedł w życie (wyjątki w przepisie o wejściu w życie, terminy od ogłoszenia, późniejsze przesunięcia, jeśli są w tekstach). Zacytuj podstawę.
3. Porównaj z „since”. Jeśli zmiana nie dotyczyła treści upoważnienia (np. tylko numeracji), napisz to.

Odpowiedz wyłącznie tablicą JSON:
[{{"id": "...", "change_point": "...", "change_quote": "...", "effective": "RRRR-MM-DD albo null", "effective_quote": "...", "since_ok": true/false/null, "note": "1–2 zdania"}}]

TEKSTY:
{texts}

USTALENIA:
{claims}
"""


def main():
    import subq
    kw = dict(a.split("=", 1) for a in sys.argv[1:])
    workers = int(kw.get("workers", 3))
    L = [d for d in json.loads((ROOT / "results/d5_findings.json").read_text())["delegations"] if d.get("since")]
    items = []
    for d in L:
        st, u = d["unit"].split(" ")
        art = re.search(r"art:(\w+)", u).group(1)
        acts = amending_acts(st, art)[-6:] or [st]
        items.append((d, acts))
    packs, cur, seen, size = [], [], set(), 0
    for d, acts in items:
        new = [x for x in acts if x not in seen]
        add = sum(len(d3.text(x, "O") or "") for x in new)
        if cur and size + add > PACK:
            packs.append(cur)
            cur, seen, size = [], set(), 0
            new, add = acts, sum(len(d3.text(x, "O") or "") for x in acts)
        cur.append((d, acts, new))
        seen.update(new)
        size += add
    if cur:
        packs.append(cur)
    print(f"{len(L)} delegations, {len(packs)} packs", [[(d['id'], a) for d, a, _ in p] for p in packs], flush=True)

    def one(pk):
        texts = ""
        for d, acts, new in pk:
            for x in new:
                t = (d3.text(x, "O") or "")[:PACK]
                texts += f"##### AKT {x} ({d3.title(x)}) [{d3.meta(x)}]\n{t}\n"
        claims = "\n".join(f"- id {d['id']}: unit {d['unit']}; since {d['since']}; kandydaci: {', '.join(acts)}" for d, acts, _ in pk)
        ids = [d["id"] for d, _, _ in pk]
        try:
            res = subq.chat([{"role": "user", "content": PROMPT.format(texts=texts, claims=claims)}], effort="high",
                            max_tokens=48000, note=f"d5 since audit {len(ids)}", retries=2)
            m = re.search(r"\[.*\]", res["content"], re.S)
            return {"ids": ids, "verdicts": json.loads(m.group(0)) if m else [], "usd": res["usd"], "finish": res["finish"]}
        except Exception as e:
            return {"ids": ids, "error": str(e)[:300]}

    with ThreadPoolExecutor(workers) as ex, OUT.open("a") as fh:
        for r in ex.map(one, packs):
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
            fh.flush()
            print(time.strftime("%H:%M:%S"), len(r["ids"]), r.get("usd"), r.get("finish"), r.get("error", ""),
                  [(v.get("id"), v.get("since_ok"), v.get("effective")) for v in r.get("verdicts", [])], flush=True)


if __name__ == "__main__":
    main()
