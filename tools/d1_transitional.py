"""Find transitional provisions that keep regulations alive after their basis was repealed.

For every statute B that appears as a dead basis in data/flags/d1.jsonl:
  1. take B's amending/repealing acts from ELI details ("Akty zmieniające", "Akty uchylające", ...),
  2. fetch their PDFs (cached; tools/pdf_fetch.py), extract plain text,
  3. find sentences like
       "Dotychczasowe przepisy wykonawcze wydane na podstawie art. 7 ust. 2 i 3 ustawy zmienianej w art. 7
        zachowują moc do dnia ..., jednak nie dłużej niż do dnia 31 grudnia 2028 r."
     where "ustawy zmienianej w art. 7" resolves (via "Art. 7. W ustawie z dnia 20 czerwca 1997 r. ...") to B,
  4. parse the cited units (plcite) and the outer deadline:
       "nie dłużej niż do dnia 31 grudnia 2028 r."           -> 2028-12-31
       "nie później niż po upływie 3 miesięcy od dnia wejścia w życie niniejszej ustawy" -> entry + 3 months
       "tracą moc z dniem wejścia w życie niniejszej ustawy"  -> entry - 1 day (no protection)
       "zachowują moc do dnia wejścia w życie przepisów wykonawczych wydanych na podstawie ..." with no outer
        bound -> 9999-12-31 (indefinite; flagged kind=indefinite)
Output: data/d1_transitional_auto.jsonl (one row per (basis act, cited unit, source act)).
A transitional rule can only REMOVE a fault in Lean, so auto-accepting them is the conservative direction.

  python tools/d1_transitional.py [--fetch]    # --fetch downloads missing PDFs of amending acts (slow, 1 req/s)
"""
import json, re, sys, datetime, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402

MONTHS = {"stycznia": 1, "lutego": 2, "marca": 3, "kwietnia": 4, "maja": 5, "czerwca": 6, "lipca": 7, "sierpnia": 8,
          "września": 9, "października": 10, "listopada": 11, "grudnia": 12}
NUMWORDS = {"jednego": 1, "jeden": 1, "dwóch": 2, "dwa": 2, "trzech": 3, "trzy": 3, "czterech": 4, "cztery": 4, "pięciu": 5,
            "sześciu": 6, "dziewięciu": 9, "dwunastu": 12, "osiemnastu": 18, "dwudziestu czterech": 24, "trzydziestu sześciu": 36}
REF_KEYS = ["Akty zmieniające", "Akty uchylające", "Akty uznane za uchylone", "Uchylenia wynikające z"]
DATE_RE = re.compile(r"(\d{1,2})\s+(" + "|".join(MONTHS) + r")\s+(\d{4})\s*r\.")


def pl_date(s):
    m = DATE_RE.search(s)
    if not m:
        return None
    return datetime.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    y += d.year
    m += 1
    import calendar
    return datetime.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def details(eli):
    pub, y, pos = eli.split("/")
    p = ROOT / "data/cache/eli/act" / pub / y / f"{pos}.json"
    if p.exists():
        return json.loads(p.read_text())
    import pdf_fetch
    return pdf_fetch.details(eli)


def pdf_text(eli, fetch):
    pub, y, pos = eli.split("/")
    fs = sorted((ROOT / "data/cache/pdf").glob(f"{pub}-{y}-{pos}-*.pdf"))
    if not fs and fetch:
        import pdf_fetch
        pdf_fetch.fetch_pdf(eli)
        fs = sorted((ROOT / "data/cache/pdf").glob(f"{pub}-{y}-{pos}-*.pdf"))
    if not fs:
        return None
    cache = ROOT / "data/cache/pdftext" / (fs[0].stem + ".txt")
    if cache.exists():
        return cache.read_text()
    import pymupdf
    t = "\n".join(p.get_text() for p in pymupdf.open(str(fs[0])))
    t = re.sub(r"©Kancelaria Sejmu\s*s\.\s*\d+/\d+\s*\d{4}-\d\d-\d\d", " ", t)
    t = re.sub(r"Dziennik Ustaw\s*–\s*\d+\s*–\s*Poz\.\s*\d+", " ", t)
    t = re.sub(r"-\n(?=[a-ząćęłńóśźż])", "", t)        # hyphenation at line end
    t = re.sub(r"\s+", " ", t)
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(t)
    return t


def statute_key(title):
    """'Ustawa z dnia 20 czerwca 1997 r. - Prawo o ruchu drogowym.' -> (date, first 3 content words)"""
    d = pl_date(title or "")
    rest = re.split(r"\d{4}\s*r\.", title or "", maxsplit=1)[-1]
    words = re.findall(r"[a-ząćęłńóśźż]{3,}", rest.lower())
    return d, tuple(words[:3])


def amended_articles(text):
    """map art number of the amending act -> (date, words) of the statute it amends."""
    out = {}
    for m in re.finditer(r"Art\.\s*(\d+[a-z]?)\.\s*(?:\d+\.\s*)?W ustawie z dnia (\d{1,2}\s+\w+\s+\d{4}\s*r\.)\s*(?:[–-]\s*)?([^(]{0,200})\(", text):
        d = pl_date(m.group(2))
        words = tuple(re.findall(r"[a-ząćęłńóśźż]{3,}", m.group(3).lower())[:3])
        out[m.group(1)] = (d, words)
    return out


SENT_RE = re.compile(r"[^.]*?(?:wydane|wydanych|wydanego|wydany)\s+na\s+podstawie\s+(?P<cite>art\.[^;]*?)\s+ustawy(?P<which>\s+zmienianej\s+w\s+art\.\s*\d+[a-z]?|,\s*o\s+której\s+mowa\s+w\s+art\.\s*\d+[a-z]?|\s+z\s+dnia\s+\d{1,2}\s+\w+\s+\d{4}\s*r\.[^,]*|\s+wymienionej\s+w\s+art\.\s*\d+[a-z]?)?(?P<tail>.{0,700}?\.(?=\s+(?:Art\.|\d+\.|[A-ZŁŚŻ])|$))", re.S)


def deadline(tail, entry):
    """-> (kind, last_day: date|None)"""
    t = tail
    if re.search(r"trac[ąi]\s+moc\s+z\s+dniem\s+wejścia\s+w\s+życie\s+niniejszej\s+ustawy\s*\.", t) and entry:
        return "lose_on_entry", entry - datetime.timedelta(days=1)
    m = re.search(r"nie\s*(?:dłużej|później)\s+(?:jednak\s+)?niż\s+do\s+dnia\s+(\d{1,2}\s+\w+\s+\d{4}\s*r\.)", t)
    if m:
        return "until_date", pl_date(m.group(1))
    m = re.search(r"nie\s*(?:dłużej|później)\s+(?:jednak\s+)?niż\s+(?:przez\s+(?:okres\s+)?|po\s+upływie\s+|w\s+okresie\s+)?(\d+|" + "|".join(NUMWORDS) + r")\s+(miesięcy|miesiące|miesiąca|lat|lata|roku|dni)\s+od\s+dnia\s+wejścia\s+w\s+życie\s+niniejszej\s+ustawy", t)
    if m and entry:
        n = int(m.group(1)) if m.group(1).isdigit() else NUMWORDS[m.group(1)]
        unit = m.group(2)
        if unit.startswith("mies"):
            return "until_relative", add_months(entry, n)
        if unit in ("lat", "lata", "roku"):
            return "until_relative", add_months(entry, 12 * n)
        return "until_relative", entry + datetime.timedelta(days=n)
    m = re.search(r"(?:zachowuj[ąe]\s+moc|stosuje\s+się|obowiązuj[ąe])\s+do\s+dnia\s+(\d{1,2}\s+\w+\s+\d{4}\s*r\.)", t)
    if m:
        return "until_date", pl_date(m.group(1))
    if re.search(r"zachowuj[ąe]\s+moc", t):
        return "indefinite", datetime.date(9999, 12, 31)
    if re.search(r"trac[ąi]\s+moc", t):
        return "lose_unclear", None
    return "unclear", None


def main():
    fetch = "--fetch" in sys.argv
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d1.jsonl")]
    dead = collections.defaultdict(set)
    for r in rows:
        if r["verdict"] in ("basis_unit_repealed", "basis_act_dead", "basis_unit_missing", "basis_unit_dropped"):
            dead[r["basis"]].add(r.get("detail") or "")
    out = open(ROOT / "data/d1_transitional_auto.jsonl", "w")
    n_rules = 0
    for bi, (b, units) in enumerate(sorted(dead.items())):
        bd = details(b)
        if not bd:
            continue
        bkey = statute_key(bd.get("title"))
        amenders = []
        for k in REF_KEYS:
            amenders += [x["id"] for x in (bd.get("references") or {}).get(k, [])]
        amenders = list(dict.fromkeys(amenders))
        print(f"[{bi+1}/{len(dead)}] {b} {bd.get('title','')[:60]} amenders={len(amenders)}", flush=True)
        for a in amenders:
            t = pdf_text(a, fetch)
            if not t:
                continue
            ad = details(a) or {}
            entry = None
            if ad.get("entryIntoForce"):
                entry = datetime.date.fromisoformat(ad["entryIntoForce"])
            arts = amended_articles(t)
            for m in SENT_RE.finditer(t):
                which = (m.group("which") or "").strip()
                target = None
                if mw := re.search(r"w\s+art\.\s*(\d+[a-z]?)", which):
                    k = arts.get(mw.group(1))
                    if k and k[0] == bkey[0]:
                        target = b
                elif which.startswith("z dnia"):
                    if pl_date(which) == bkey[0]:
                        target = b
                elif not which and len(arts) <= 1:
                    k = next(iter(arts.values()), None)
                    if k and k[0] == bkey[0]:
                        target = b
                if target != b:
                    continue
                sent = m.group(0).strip()
                if not re.search(r"zachowuj|trac[ąi]\s+moc|stosuje\s+się|mogą\s+być\s+zmieniane", sent):
                    continue
                cited = parse_cite(m.group("cite"))
                kind, last = deadline(m.group("tail"), entry)
                hit = [u for u in units if any(u == c or u.startswith(c + "/") or c.startswith(u + "/") for c in cited) or u == ""]
                rec = {"basis": b, "src": a, "src_entry": str(entry) if entry else None, "cited": cited, "matches_flagged": hit,
                       "kind": kind, "last_day": str(last) if last else None, "quote": sent[:1500],
                       "may_amend": bool(re.search(r"mogą\s+być\s+(w\s+tym\s+czasie\s+)?zmieniane", sent))}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                n_rules += 1
    out.close()
    print("transitional sentences found:", n_rules)


if __name__ == "__main__":
    main()
