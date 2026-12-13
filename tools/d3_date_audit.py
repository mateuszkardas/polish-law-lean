"""Audit of the 'gone' dates in the D3 Lean data (when the cited target stopped existing).

Bug reported 12.12.2026 (PoRD art. 130): the date was taken from the amending act's main entry-into-force date,
while its final provision listed the repealing point among the exceptions (4.06.2018, not 19.01.2013), and
transitional provisions kept the old regime in use. Lean only checks the data, not the source, so every date is
re-read here: SubQ Savant gets the full text of each amending act (unified text if there is one, otherwise the
published text plus the texts of the acts that later amended it) and, for each finding, has to quote the repealing
point, the entry-into-force rule that governs that very point (exceptions included) and any transitional rule that
keeps the target applicable.

Output: results/d3_date_audit.jsonl. Savant only points; every disagreement is read by hand.
Run: uv run --no-project python tools/d3_date_audit.py [pack_chars=2400000] [workers=2]
"""
import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
TXT = ROOT / "data" / "cache" / "pdftext"
OUT = ROOT / "results" / "d3_date_audit_v2.jsonl"


def lean_rows():
    s = (ROOT / "lean/PlLaw/D3/Findings.lean").read_text()
    rows = []
    for m in re.finditer(r'\{ id := "([^"]+)",(.*?)\}(?=,|\s*\])', s, re.S):
        b = m.group(2)
        g = lambda k: (re.search(k + r' := (?:some )?"?([^",\n]+)"?', b) or [None, None])[1]
        rows.append(dict(id=m.group(1), citing=g("citing"), target=g("target"), since=g("since"), gone=g("gone"),
                         goneBy=g("goneBy")))
    return rows


def text(eli, kind):
    for d in (TXT, ROOT / "data" / "cache" / "pdftext_orig"):
        f = d / f"{eli.replace('/', '-')}-{kind}.txt"
        if f.exists():
            return re.sub(r"\s+", " ", f.read_text())
    return None


def amenders(eli):
    p, y, n = eli.split("/")
    f = ROOT / f"data/cache/eli/act/{p}/{y}/{n}.json"
    if not f.exists():
        return []
    return [x["id"] for x in json.loads(f.read_text()).get("references", {}).get("Akty zmieniające", [])]


def title(eli):
    p, y, n = eli.split("/")
    f = ROOT / f"data/cache/eli/act/{p}/{y}/{n}.json"
    return json.loads(f.read_text()).get("title", eli) if f.exists() else eli


def meta(eli):
    p, y, n = eli.split("/")
    f = ROOT / f"data/cache/eli/act/{p}/{y}/{n}.json"
    if not f.exists():
        return ""
    d = json.loads(f.read_text())
    keys = [("announcementDate", "data aktu"), ("promulgation", "data ogłoszenia"), ("entryIntoForce", "wejście w życie (ELI, całość)"),
            ("validFrom", "obowiązuje od"), ("changeDate", None)]
    return "; ".join(f"{lab}: {d[k]}" for k, lab in keys if lab and d.get(k))


def bundle(eli):
    """Text block for one amending act: published text (has the amending articles), the unified text if any
    (has later changes of the entry-into-force rule; amending articles are 'pominięte' there), ELI dates,
    and the published texts of the acts that later amended it."""
    o, u = text(eli, "O"), text(eli, "U")
    out = f"##### AKT {eli} ({title(eli)}) [{meta(eli)}] – TEKST OGŁOSZONY\n{o or '(brak tekstu)'}\n"
    if u:
        out += (f"##### AKT {eli} – TEKST JEDNOLITY (aktualny; przepisy zmieniające inne ustawy są w nim pominięte, "
                f"ale przepis o wejściu w życie uwzględnia późniejsze zmiany)\n{u}\n")
    else:
        for a in amenders(eli):
            t = text(a, "O") or text(a, "U")
            if t:
                out += f"##### AKT {a} ({title(a)}) [{meta(a)}] – ZMIENIA AKT {eli} (szukaj zmian dotyczących {eli}, zwłaszcza przepisu o wejściu w życie)\n{t}\n"
            else:
                out += f"##### AKT {a} – zmienia {eli}; tekstu nie mamy\n"
    return out


PROMPT = """Jesteś legislatorem. Sprawdzasz daty, od których przepisy polskich ustaw przestały istnieć (uchylenie albo zmiana brzmienia). Poniżej są pełne teksty ustaw zmieniających (nowelizacji) oraz tekstów, które te nowelizacje później zmieniały, a na końcu lista ustaleń do sprawdzenia.

Dla KAŻDEGO ustalenia:
1. W tekście ustawy zmieniającej (AKT goneBy) znajdź przepis, który uchyla albo zmienia jednostkę „target” (np. „w art. 25 uchyla się ust. 3”, „art. 130 otrzymuje brzmienie”, „uchyla się art. 130”). Zacytuj go dosłownie i podaj jego oznaczenie w ustawie zmieniającej (np. „art. 125 pkt 13”).
2. Znajdź przepis o wejściu w życie ustawy zmieniającej i ustal, KIEDY wszedł w życie właśnie ten punkt (uwzględnij wyjątki „z wyjątkiem art. …”, terminy liczone od ogłoszenia — data ogłoszenia jest w przypisie albo w nagłówku Dz.U. — oraz późniejsze zmiany przepisu o wejściu w życie w aktach, które go zmieniały). Zacytuj przepis o wejściu w życie (fragment dotyczący tego punktu).
3. Sprawdź przepisy przejściowe, które każą nadal stosować uchylony przepis albo „dotychczasowe przepisy” w zakresie targetu (np. „do dnia … stosuje się art. 130 w dotychczasowym brzmieniu”). Zacytuj, jeśli są.
4. Porównaj z datą „gone” podaną w ustaleniu.

Odpowiedz wyłącznie tablicą JSON, po jednym obiekcie na ustalenie:
[{{"id": "...", "repeal_point": "art. … pkt …", "repeal_quote": "...", "effective": "RRRR-MM-DD albo null", "effective_quote": "...", "transitional": "cytat albo null", "gone_ok": true/false/null, "note": "1–2 zdania; null w gone_ok, gdy nie da się ustalić z tych tekstów"}}]

TEKSTY:
{texts}

USTALENIA DO SPRAWDZENIA:
{claims}
"""


def main():
    import subq
    kw = dict(a.split("=", 1) for a in sys.argv[1:])
    pack_chars, workers = int(kw.get("pack_chars", 2400000)), int(kw.get("workers", 2))
    rows = [r for r in lean_rows() if r["goneBy"] and r["goneBy"] != "none"]
    done = set()
    if OUT.exists():
        for l in OUT.read_text().splitlines():
            done.update(v.get("id") for v in json.loads(l).get("verdicts", []))
    rows = [r for r in rows if r["id"] not in done]
    by_act = {}
    for r in rows:
        by_act.setdefault(r["goneBy"], []).append(r)
    packs, cur, size = [], [], 0
    for eli, rs in sorted(by_act.items()):
        b = bundle(eli)
        if len(b) > pack_chars:
            b = b[:pack_chars]
        if cur and size + len(b) > pack_chars:
            packs.append(cur)
            cur, size = [], 0
        cur.append((eli, b, rs))
        size += len(b)
    if cur:
        packs.append(cur)
    print(f"{len(rows)} findings, {len(by_act)} acts, {len(packs)} packs, chars {[sum(len(b) for _, b, _ in p) for p in packs]}",
          flush=True)

    def one(pk):
        texts = "\n".join(b for _, b, _ in pk)
        claims = "\n".join(f'- id {r["id"]}: target {r["target"]} (cytowany przez {r["citing"]}); gone {r["gone"]}; goneBy {r["goneBy"]}'
                           for _, _, rs in pk for r in rs)
        ids = [r["id"] for _, _, rs in pk for r in rs]
        try:
            res = subq.chat([{"role": "user", "content": PROMPT.format(texts=texts, claims=claims)}], effort="high",
                            max_tokens=64000, note=f"d3 date audit {len(ids)}", retries=2)
            m = re.search(r"\[.*\]", res["content"], re.S)
            v = json.loads(m.group(0)) if m else []
            return {"ids": ids, "verdicts": v, "usd": res["usd"], "finish": res["finish"], "usage": res["usage"]}
        except Exception as e:
            return {"ids": ids, "error": str(e)[:300]}

    with ThreadPoolExecutor(workers) as ex, OUT.open("a") as fh:
        for r in ex.map(one, packs):
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
            fh.flush()
            print(time.strftime("%H:%M:%S"), len(r["ids"]), r.get("usd"), r.get("finish"), r.get("error", ""),
                  [(v.get("id"), v.get("gone_ok")) for v in r.get("verdicts", [])], flush=True)


if __name__ == "__main__":
    main()
