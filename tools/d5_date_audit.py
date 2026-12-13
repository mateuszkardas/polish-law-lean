"""Audit of the D5 dates (since, impl.from, lost_on, kept_from, kept_by) against the sources.

Same reason as tools/d3_date_audit.py (12.12.2026 report: a date taken from an amending act's main entry-into-force
date, without its exceptions). SubQ Savant gets, per delegation, the statute's unified text (Sejm footnotes give
the act that set each unit's wording and, often, its entry-into-force date) and the published text of the act whose
transitional rule keeps the regulation alive (kept_by), and has to quote the provision behind every date.

Output: results/d5_date_audit.jsonl. Savant only points; every disagreement is read by hand.
Run: uv run --no-project python tools/d5_date_audit.py [pack_chars=2200000] [workers=3]
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d3_date_audit as d3

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "d5_date_audit.jsonl"


def statute_text(eli):
    t = d3.text(eli, "U") or d3.text(eli, "O")
    if t:
        return t, "tekst jednolity Kancelarii Sejmu (z przypisami)" if d3.text(eli, "U") else "tekst ogłoszony"
    import d9_verify
    r = d9_verify.act_text(eli)
    t = next((x for x in r if isinstance(x, str) and len(x) > 1000), None) if isinstance(r, tuple) else r
    return t, "tekst bieżący (bez przypisów)"


PROMPT = """Jesteś legislatorem. Sprawdzasz daty w ustaleniach o upoważnieniach ustawowych i rozporządzeniach wykonawczych. Poniżej są teksty ustaw (teksty jednolite mają przypisy wskazujące, która ustawa nadała brzmienie danej jednostce) oraz teksty ustaw zawierających przepisy przejściowe, a na końcu ustalenia.

Pola ustalenia:
- unit: przepis upoważniający; since: dzień, od którego upoważnienie ma obecne brzmienie (jeśli podane);
- impl: rozporządzenie wykonawcze; from: wejście w życie rozporządzenia; lost_on: pierwszy dzień, w którym rozporządzenie już nie obowiązuje (null = obowiązuje); kept_from i kept_by: od tego dnia rozporządzenie obowiązuje tylko na podstawie przepisu przejściowego kept_by (np. „dotychczasowe przepisy wykonawcze wydane na podstawie art. … zachowują moc do dnia …, nie dłużej niż …”).

Dla KAŻDEGO ustalenia:
1. since: znajdź w tekście (przypis albo przepis) ustawę, która nadała jednostce unit obecne brzmienie, i ustal, kiedy ten konkretny przepis wszedł w życie (z wyjątkami w przepisie o wejściu w życie). Zacytuj podstawę.
2. kept_by: zacytuj przepis przejściowy; sprawdź, czy dotyczy tego rozporządzenia (tej podstawy prawnej), od kiedy działa (kept_from = wejście w życie zmiany upoważnienia) i do kiedy utrzymuje rozporządzenie (lost_on: dzień po upływie terminu „nie dłużej niż …” albo wskazany dzień; licz od dnia wejścia w życie ustawy z przepisem przejściowym, z uwzględnieniem wyjątków).
3. Porównaj z datami w ustaleniu.

Odpowiedz wyłącznie tablicą JSON, po jednym obiekcie na ustalenie:
[{{"id": "...", "since_ok": true/false/null, "since_basis": "cytat albo null", "since_found": "RRRR-MM-DD albo null", "kept_ok": true/false/null, "kept_quote": "cytat albo null", "kept_from_found": "RRRR-MM-DD albo null", "lost_on_found": "RRRR-MM-DD albo null", "note": "1–3 zdania; null tam, gdzie z tych tekstów nie da się ustalić"}}]

TEKSTY:
{texts}

USTALENIA:
{claims}
"""


def main():
    import subq
    kw = dict(a.split("=", 1) for a in sys.argv[1:])
    pack_chars, workers = int(kw.get("pack_chars", 2200000)), int(kw.get("workers", 3))
    L = json.loads((ROOT / "results/d5_findings.json").read_text())["delegations"]
    by_st = {}
    for d in L:
        by_st.setdefault(d["unit"].split(" ")[0], []).append(d)
    packs, cur, size = [], [], 0
    for st, ds in sorted(by_st.items()):
        t, kind = statute_text(st)
        b = f"##### USTAWA {st} ({d3.title(st)}) [{d3.meta(st)}] – {kind}\n{t or '(brak tekstu)'}\n"
        for kb in sorted({i["kept_by"].split(" ")[0] for d in ds for i in d["impls"] if i.get("kept_by")}):
            o = d3.text(kb, "O") or d3.text(kb, "U")
            b += f"##### AKT {kb} ({d3.title(kb)}) [{d3.meta(kb)}] – TEKST OGŁOSZONY (przepis przejściowy)\n{o or '(brak tekstu)'}\n"
        for i in {i["id"] for d in ds for i in d["impls"]}:
            b += f"##### ROZPORZĄDZENIE {i} ({d3.title(i)}) [{d3.meta(i)}]\n"
        b = b[:pack_chars]
        if cur and size + len(b) > pack_chars:
            packs.append(cur)
            cur, size = [], 0
        cur.append((b, ds))
        size += len(b)
    if cur:
        packs.append(cur)
    print(f"{len(L)} delegations, {len(by_st)} statutes, {len(packs)} packs, chars {[sum(len(b) for b, _ in p) for p in packs]}",
          flush=True)

    def one(pk):
        texts = "\n".join(b for b, _ in pk)
        claims = "\n".join(f"- id {d['id']}: unit {d['unit']}; since {d.get('since')}; impls "
                           + json.dumps(d["impls"], ensure_ascii=False) for _, ds in pk for d in ds)
        ids = [d["id"] for _, ds in pk for d in ds]
        try:
            res = subq.chat([{"role": "user", "content": PROMPT.format(texts=texts, claims=claims)}], effort="high",
                            max_tokens=64000, note=f"d5 date audit {len(ids)}", retries=2)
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
                  [(v.get("id"), v.get("since_ok"), v.get("kept_ok")) for v in r.get("verdicts", [])], flush=True)


if __name__ == "__main__":
    main()
