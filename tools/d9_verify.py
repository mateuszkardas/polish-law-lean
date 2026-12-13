"""D9 verify: is a defect that a court described still in the CURRENT text of the act?

Input: results/d9_claims.jsonl (Savant extracts from judgments). Claims are mapped to an act in force
(vendor/poland-law/data/ustawy.csv + the codes in akty.csv), grouped per act, and SubQ Savant gets the whole
current text of the act (vendor/poland-law/ustawa/<year>/<pos>/art-*.md) with the claims to check.
Output: results/d9_verify.jsonl. Savant only points; each "aktualna" item is read by hand before it is reported.

Run: uv run --no-project python tools/d9_verify.py [min_conf=0.5] [workers=3]
"""
import csv, json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "vendor" / "poland-law"
RES = ROOT / "results"

ABBR = {"k.c.": "kodeks cywilny", "k.p.c.": "kodeks postępowania cywilnego", "k.k.": "kodeks karny",
        "k.p.k.": "kodeks postępowania karnego", "k.p.a.": "kodeks postępowania administracyjnego",
        "k.p.": "kodeks pracy", "k.r.o.": "kodeks rodzinny i opiekuńczy", "k.s.h.": "kodeks spółek handlowych",
        "k.k.s.": "kodeks karny skarbowy", "k.k.w.": "kodeks karny wykonawczy", "k.w.": "kodeks wykroczeń",
        "k.p.w.": "kodeks postępowania w sprawach o wykroczenia", "k.p.s.w.": "kodeks postępowania w sprawach o wykroczenia",
        "o.p.": "ordynacja podatkowa", "u.s.p.": "prawo o ustroju sądów powszechnych",
        "p.p.s.a.": "prawo o postępowaniu przed sądami administracyjnymi", "k.m.": "kodeks morski",
        "k.e.": "kodeks wyborczy", "k.pr.": "kodeks pracy"}
GEN = {"kodeksu cywilnego": "kodeks cywilny", "kodeksu postępowania cywilnego": "kodeks postępowania cywilnego",
       "kodeksu karnego wykonawczego": "kodeks karny wykonawczy", "kodeksu karnego skarbowego": "kodeks karny skarbowy",
       "kodeksu karnego": "kodeks karny", "kodeksu postępowania karnego": "kodeks postępowania karnego",
       "kodeksu postępowania administracyjnego": "kodeks postępowania administracyjnego", "kodeksu pracy": "kodeks pracy",
       "kodeksu rodzinnego i opiekuńczego": "kodeks rodzinny i opiekuńczy", "kodeksu spółek handlowych": "kodeks spółek handlowych",
       "kodeksu wykroczeń": "kodeks wykroczeń", "kodeksu wyborczego": "kodeks wyborczy", "kodeksu morskiego": "kodeks morski",
       "kodeksu postępowania w sprawach o wykroczenia": "kodeks postępowania w sprawach o wykroczenia",
       "ordynacji podatkowej": "ordynacja podatkowa", "konstytucji": "konstytucja"}


def norm(s):
    s = s.lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"z dnia \d{1,2} \w+ \d{4} ?r\.?", " ", s)
    s = re.sub(r"^(ustaw\w*|kodeks\w*)\b", lambda m: m.group(0) if m.group(0).startswith("kodeks") else " ", s.strip())
    s = re.sub(r"[\s\-,.]+", " ", s)
    return s.strip()


def subject(title):
    t = title.lower()
    t = re.sub(r"^ustawa z dnia \d{1,2} \w+ \d{4} r\.\s*", "", t).strip(" .")
    t = t.lstrip("- ").strip()
    return re.sub(r"[\s\-,.]+", " ", t).strip()


LIVE = {"obowiązujący", "akt posiada tekst jednolity"}


def stems(t):
    return [w[:4] for w in re.findall(r"[a-ząćęłńóśźż0-9]+", t.lower()) if len(w) > 1 or w in "oiwz"]


def act_index():
    """subject stems -> (ELI, title) for statutes in force (ELI year lists in data/cache/eli/list)."""
    idx = {}
    for f in sorted((ROOT / "data/cache/eli/list/DU").glob("*.json")):
        for a in json.loads(f.read_text()).get("items", []):
            if a.get("type") in ("Ustawa", "Konstytucja") and a.get("status") in LIVE:
                sj = subject(a["title"])
                if sj.startswith(("o zmianie", "zmieniająca", "przepisy wprowadzające", "o ratyfikacji")):
                    continue
                idx[tuple(stems(sj))] = (a["ELI"], a["title"])
    return idx


COLLOQ = {"ustawa zasiłkowa": "o świadczeniach pieniężnych z ubezpieczenia społecznego w razie choroby i macierzyństwa",
          "ustawa emerytalna": "o emeryturach i rentach z Funduszu Ubezpieczeń Społecznych",
          "z fus": "o emeryturach i rentach z Funduszu Ubezpieczeń Społecznych",
          "ustawa systemowa": "o systemie ubezpieczeń społecznych",
          "ustawa wypadkowa": "o ubezpieczeniu społecznym z tytułu wypadków przy pracy i chorób zawodowych",
          "u.g.n.": "o gospodarce nieruchomościami", "u.k.w.h.": "o księgach wieczystych i hipotece",
          "u.o.p.l.": "o ochronie praw lokatorów", "u.w.l.": "o własności lokali",
          "ustawa lustracyjna": "o ujawnianiu informacji o dokumentach organów bezpieczeństwa państwa",
          "pr. aut.": "o prawie autorskim i prawach pokrewnych", "u.p.d.o.f.": "o podatku dochodowym od osób fizycznych",
          "updof": "o podatku dochodowym od osób fizycznych", "u.p.d.o.p.": "o podatku dochodowym od osób prawnych",
          "ustawa o vat": "o podatku od towarów i usług", "ustawa o ptu": "o podatku od towarów i usług",
          "ustawa o kosztach komorniczych": "o kosztach komorniczych", "ustawa covidowa": "o szczególnych rozwiązaniach związanych z zapobieganiem, przeciwdziałaniem i zwalczaniem COVID-19"}


def match(act, idx):
    la = act.lower()
    for k, full in COLLOQ.items():
        if k in la:
            act = "ustawa " + full
            break
    low = re.sub(r"\(.*?\)", " ", act.strip().lower())
    for ab, full in ABBR.items():
        if low == ab or low.endswith(" " + ab):
            low = full
    cs = stems(low)
    best = None
    for sj, (eli, _) in idx.items():
        L = len(sj)
        if L < 2 or (best and L <= len(best[0])):
            continue
        for i in range(len(cs) - L + 1):
            if tuple(cs[i:i + L]) == sj:
                best = (sj, eli)
                break
    if not best:
        # short citation of a long title: "ustawa o ochronie praw lokatorów" -> the title starts with it
        for i, w in enumerate(cs):
            if w == "o" and len(cs) - i >= 3:
                tail = tuple(cs[i:])
                for sj, (eli, _) in idx.items():
                    if sj[:len(tail)] == tail and (best is None or len(sj) < len(best[0])):
                        best = (sj, eli)
                break
    return best[1] if best else None


def act_text(eli):
    """Current text: our Sejm unified text (d6text / -U.pdf) first, else the vendor article files."""
    import d6_snap_triage
    stem = eli.replace("/", "-")
    title = None
    for l in (ROOT / "data" / "acts.jsonl").read_text().rstrip("\n").split("\n"):
        if l.startswith('{"eli": "%s"' % eli):
            title = json.loads(l)["title"]
            break
    t = d6_snap_triage.load_text(eli)
    if t and len(t) > 2000:
        return title or eli, t
    _, y, p = eli.split("/")
    d = V / "ustawa" / y / p
    if not d.exists():
        return title, None
    def key(f):
        m = re.match(r"art-(\d+)(.*)\.md", f.name)
        return (int(m.group(1)), m.group(2)) if m else (10 ** 6, f.name)
    parts = [f.read_text() for f in sorted(d.glob("art-*.md"), key=key)]
    return title or eli, ("\n".join(parts) or None)


PROMPT = """Jesteś legislatorem. Poniżej jest AKTUALNY tekst ustawy „{title}” (stan z repozytorium poland-law, wg najnowszego tekstu jednolitego) oraz wady tej ustawy, które sądy opisały w orzeczeniach (często sprzed lat, więc przepis mógł się od tego czasu zmienić).

Dla każdej wady sprawdź w AKTUALNYM tekście:
- "aktualna": wada nadal jest w obecnym brzmieniu (ten sam błąd, ta sama sprzeczność lub luka; podaj dosłowny cytat obecnego przepisu);
- "usunieta": przepis zmieniono tak, że wady już nie ma;
- "uchylony": przepis (albo cały mechanizm) uchylono;
- "nie_bylo": w tekście nie widać wady (sąd mógł się mylić albo chodziło o wykładnię);
- "nie_wiadomo": nie da się ustalić z samego tekstu (np. wada dotyczy relacji z inną ustawą, której tu nie ma).
Uwaga na zmianę numeracji: przepis mógł zostać przeniesiony; szukaj treści, nie tylko numeru.

Odpowiedz wyłącznie tablicą JSON, po jednym obiekcie na każdą wadę, w tej samej kolejności:
[{{"k": 0, "status": "aktualna|usunieta|uchylony|nie_bylo|nie_wiadomo", "units_now": "art. ... (obecne oznaczenie)", "quote_now": "dosłowny cytat obecnego przepisu", "note": "1–2 zdania"}}]

WADY OPISANE PRZEZ SĄDY:
{claims}

AKTUALNY TEKST USTAWY:
{text}
"""


def main():
    import subq
    kw = dict(a.split("=", 1) for a in sys.argv[1:])
    min_conf, workers = float(kw.get("min_conf", 0.5)), int(kw.get("workers", 3))
    claims_file = ROOT / kw.get("claims", "results/d9_claims.jsonl")
    out = ROOT / kw.get("out", "results/d9_verify.jsonl")
    idx = act_index()
    claims, unmatched = {}, []
    for l in claims_file.read_text().rstrip("\n").split("\n"):
        r = json.loads(l)
        for c in r.get("claims", []):
            if c.get("confidence", 0) < min_conf or c.get("type") == "konstytucja_ue" or c.get("stance") == "watpliwosc":
                continue
            eli = match(c.get("act", ""), idx)
            if eli:
                claims.setdefault(eli, []).append(c)
            else:
                unmatched.append(c)
    # merge claims about the same article of the same act (several courts often describe one defect)
    merged = {}
    for eli, cs in claims.items():
        for c in cs:
            a = re.search(r"art\.?\s*([0-9]+[a-z]*(?:\s*\(\d+\)|\^?\d+)?)", c.get("units", ""))
            key = (eli, a.group(1).replace(" ", "") if a else c.get("units", "")[:30])
            m = merged.setdefault(key, {"units": c.get("units"), "defect": c.get("defect"), "type": c.get("type"),
                                        "quotes": [], "ids": [], "confidence": 0})
            m["ids"].append(c.get("id"))
            if len(m["quotes"]) < 3:
                m["quotes"].append(c.get("quote", "")[:300])
            m["confidence"] = max(m["confidence"], c.get("confidence", 0))
    done = set()
    if out.exists():
        done = {(json.loads(l)["eli"], json.loads(l).get("part", 0)) for l in out.read_text().rstrip("\n").split("\n")}
    (out.with_name(out.stem + "_unmatched.json")).write_text(json.dumps(unmatched, ensure_ascii=False, indent=1))
    per_act = {}
    for (eli, _), m in merged.items():
        per_act.setdefault(eli, []).append(m)
    jobs = []
    for eli, ms in per_act.items():
        ms.sort(key=lambda m: -len(m["ids"]))
        for part in range(0, len(ms), 40):
            if (eli, part // 40) not in done:
                jobs.append((eli, part // 40, ms[part:part + 40]))
    def prio(job):
        ms = job[2]
        textual = sum(1 for m in ms if m.get("type") not in ("luka", "inne"))
        return -(3 * textual + sum(len(m["ids"]) for m in ms))
    jobs.sort(key=prio)
    print(f"{sum(map(len, claims.values()))} claims -> {len(merged)} merged in {len(per_act)} acts, "
          f"{len(unmatched)} unmatched, {len(jobs)} calls", flush=True)

    import budget

    def one(job):
        eli, part, cs = job
        if budget.spent()["subq"] > budget.CAPS["subq"] - 0.3:
            return {"eli": eli, "part": part, "claims": cs, "error": "skipped: keeping 0.30 $ reserve"}
        title, text = act_text(eli)
        if not text:
            return {"eli": eli, "part": part, "error": "no text", "claims": cs}
        cl = "\n".join(f"[{k}] {c.get('units')} — {c.get('defect')} (sądy: {len(c['ids'])}; cytat: "
                       f"{' / '.join(c['quotes'][:2])})" for k, c in enumerate(cs))
        try:
            r = subq.chat([{"role": "user", "content": PROMPT.format(title=title, claims=cl, text=text)}],
                          effort="high", max_tokens=32000, note=f"d9 verify {eli}", retries=2)
            m = re.search(r"\[.*\]", r["content"], re.S)
            ans = json.loads(m.group(0)) if m else []
            return {"eli": eli, "part": part, "title": title, "claims": cs, "verdicts": ans, "usd": r["usd"]}
        except Exception as e:
            return {"eli": eli, "part": part, "title": title, "claims": cs, "error": str(e)[:300]}

    with ThreadPoolExecutor(workers) as ex, out.open("a") as fh:
        for res in ex.map(one, jobs):
            fh.write(json.dumps(res, ensure_ascii=False) + "\n")
            fh.flush()
            st = [v.get("status") for v in res.get("verdicts", [])]
            print(time.strftime("%H:%M:%S"), res["eli"], len(res["claims"]), st, res.get("usd"),
                  res.get("error", ""), flush=True)


if __name__ == "__main__":
    main()
