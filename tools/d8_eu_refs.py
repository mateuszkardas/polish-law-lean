"""D8: references from in-force Polish statutes to EU acts that are no longer in force.

1. extract: every citation of an EU regulation / directive / decision in the current text of the 1176 in-force
   statutes (data/flags/statutes_1176.txt): units_pdf.jsonl (Sejm unified texts) or, if absent, units.jsonl.
   Citation -> CELEX (3YYYY{R,L,D,F}NNNN). A citation inside the title of another EU act ("... oraz uchylenia
   dyrektywy 95/46/WE", "zmieniającego rozporządzenie ...") is kept but marked role=title.
2. status: EUR-Lex CELLAR SPARQL (in force flag, end-of-validity date), cached in data/cache/eurlex/.
3. flags: data/flags/d8.jsonl = direct (role=ref) citations of EU acts with end of validity before today, in
   units that are not repealed. Each flag is a candidate only; reading the provision decides (CLAUDE.md).

  .venv/bin/python tools/d8_eu_refs.py extract | status | flags
"""
import collections, datetime, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CITES = ROOT / "data" / "flags" / "d8_cites.jsonl"
STATUS = ROOT / "data" / "cache" / "eurlex" / "status.json"
FLAGS = ROOT / "data" / "flags" / "d8.jsonl"
SPARQL = "https://publications.europa.eu/webapi/rdf/sparql"

INSTR = re.compile(r"\b(rozporządze\w*|dyrektyw\w*|decyzj\w*)\b", re.I)
SERIES = r"(?:UE|WE|EWG|EWWiS|Euratom|UE,\s*Euratom|WE,\s*Euratom|EU)"
NUM_PAREN = re.compile(r"\(\s*" + SERIES + r"\s*\)\s*(nr\s*)?(\d{1,4})\s*/\s*(\d{1,4})")
NUM_SUFFIX = re.compile(r"\b(\d{2,4})\s*/\s*(\d{1,4})\s*/\s*(?:UE|WE|EWG|EWWiS|Euratom|WSiSW|WPZiB|PWBiS|EU)\b")
NUM_NR = re.compile(r"\bnr\s*(\d{1,4})\s*/\s*(\d{2,4})\b")
EU_HINT = re.compile(r"Parlamentu Europejskiego|\bRady\b|\bKomisji\b|\((?:UE|WE|EWG|Euratom)", re.I)
JOURNAL = re.compile(r"Dz\.\s*Urz\.[^)]{0,40}?\bz\s*\d{1,2}\.\d{1,2}\.(\d{4})")
TITLE_CTX = re.compile(r"(uchyl\w*|zmieniając\w*|zmiany|zmieniona\w*|zastępując\w*)\s*$", re.I)


def yr(y):
    y = int(y)
    return y + (1900 if y >= 50 else 2000) if y < 100 else y


def celex(kind, a, b, paren, nr=True):
    """kind letter, two numbers as written. Regulations before 2015 are 'nr N/YYYY', from 2015 'YYYY/N'."""
    a, b = int(a), int(b)
    if kind == "R":
        if paren and 2015 <= a <= 2030 and (not nr or not (1950 <= b <= 2014 or b < 100)):  # "(UE) 2024/1991"
            year, num = a, b
        else:
            year, num = yr(b), a
    else:
        year, num = yr(a), b
    if not 1951 <= year <= 2030:
        return None
    return f"3{year}{kind}{num:04d}"


def kind_of(word, ctx):
    w = word.lower()
    if w.startswith("dyrektyw"):
        return "L"
    if w.startswith("decyzj"):
        return "F" if re.match(r"\s*ramow", ctx) else "D"
    return "R"


def load_units():
    elis = {l.strip() for l in open(ROOT / "data/flags/statutes_1176.txt") if l.strip() and not l.startswith("#")}
    units, pdf_acts = {}, set()
    for l in open(ROOT / "data/units_pdf.jsonl"):
        u = json.loads(l)
        if u["eli"] in elis:
            units[(u["eli"], u["addr"])] = (u["text"], u["repealed"])
            pdf_acts.add(u["eli"])
    for l in open(ROOT / "data/units.jsonl"):
        u = json.loads(l)
        if u["eli"] in elis and u["eli"] not in pdf_acts:
            units[(u["eli"], u["addr"])] = (u.get("text", ""), u.get("repealed", False))
    return units, elis


def extract():
    units, elis = load_units()
    n = 0
    with open(CITES, "w") as out:
        for (eli, addr), (text, rep) in units.items():
            if not text:
                continue
            for m in INSTR.finditer(text):
                # the number must follow before the next instrument word, ';' or 160 chars
                end = len(text)
                nxt = INSTR.search(text, m.end())
                if nxt:
                    end = nxt.start()
                seg = text[m.end():min(end, m.end() + 160)]
                seg = seg.split(";")[0]
                k = kind_of(m.group(1), seg)
                c, how = None, None
                p = NUM_PAREN.search(seg)
                s = NUM_SUFFIX.search(seg)
                r = NUM_NR.search(seg)
                if p and (not s or p.start() < s.start()):
                    c, how = celex(k, p.group(2), p.group(3), True, bool(p.group(1))), "paren"
                elif s:
                    c, how = celex(k if k != "R" else "R", s.group(1), s.group(2), False), "suffix"
                    if k == "R":            # old-style regulations '(EWG) nr 1408/71' are caught above
                        c = celex("R", s.group(2), s.group(1), False) if False else c
                elif r and EU_HINT.search(seg[:r.start()] + text[max(0, m.start() - 40):m.start()]):
                    c, how = celex(k, r.group(1), r.group(2), False), "nr"
                if not c:
                    continue
                if k == "R" and how != "paren" and not EU_HINT.search(seg):
                    continue                # Polish regulation with a number-like token
                role = "title" if TITLE_CTX.search(text[max(0, m.start() - 60):m.start()]) else "ref"
                after = text[m.end():m.end() + 600]
                j = JOURNAL.search(after)
                if role == "ref" and j and int(j.group(1)) > int(c[1:5]) + 1:
                    role = "title2"     # the first OJ reference belongs to a later act whose title names this one
                out.write(json.dumps({"eli": eli, "addr": addr, "repealed": rep, "celex": c, "role": role,
                                      "how": how, "cite": text[m.start():m.end() + 140].replace("\n", " "),
                                      "pre": text[max(0, m.start() - 120):m.start()].replace("\n", " ")},
                                     ensure_ascii=False) + "\n")
                n += 1
    print(f"{n} citations in {len(elis)} statutes -> {CITES}")


def status():
    cites = [json.loads(l) for l in open(CITES)]
    want = sorted({c["celex"] for c in cites})
    STATUS.parent.mkdir(parents=True, exist_ok=True)
    have = json.loads(STATUS.read_text()) if STATUS.exists() else {}
    todo = [c for c in want if c not in have]
    print(f"{len(want)} CELEX, {len(todo)} to query")
    for i in range(0, len(todo), 80):
        chunk = todo[i:i + 80]
        q = ("PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\n"
             "PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"   # VALUES hits the index; FILTER IN scanned (minutes)
             "SELECT ?celex ?inforce ?eov WHERE { VALUES ?celex { "
             + " ".join(f'"{c}"^^xsd:string' for c in chunk) + " } ?w cdm:resource_legal_id_celex ?celex . "
             "OPTIONAL {?w cdm:resource_legal_in-force ?inforce} "
             "OPTIONAL {?w cdm:resource_legal_date_end-of-validity ?eov} }")
        data = urllib.parse.urlencode({"query": q}).encode()
        for attempt in range(4):
            try:
                req = urllib.request.Request(SPARQL, data=data, headers={
                    "User-Agent": "research-script", "Accept": "application/sparql-results+json"})
                res = json.load(urllib.request.urlopen(req, timeout=120))
                break
            except Exception as e:  # noqa: BLE001
                print("retry", attempt, e); time.sleep(10 * (attempt + 1))
        else:
            continue
        rows = collections.defaultdict(list)
        for b in res["results"]["bindings"]:
            rows[b["celex"]["value"]].append((b.get("inforce", {}).get("value"), b.get("eov", {}).get("value")))
        for c in chunk:
            r = rows.get(c)
            if not r:
                have[c] = {"found": False}
                continue
            inforce = any(x == "1" for x, _ in r)
            eovs = sorted({e for _, e in r if e})
            have[c] = {"found": True, "inforce": inforce, "eov": eovs[-1] if eovs else None, "eov_all": eovs}
        STATUS.write_text(json.dumps(have, indent=0))
        time.sleep(1)
    print(collections.Counter("missing" if not v.get("found") else ("in" if v["inforce"] else "out")
                              for k, v in have.items() if k in set(want)))


def flags():
    st = json.loads(STATUS.read_text())
    today = datetime.date.today().isoformat()
    cites = [json.loads(l) for l in open(CITES)]
    out, cnt = [], collections.Counter()
    for c in cites:
        s = st.get(c["celex"], {})
        if not s.get("found"):
            cnt["celex-not-found"] += 1
            continue
        dead = not s["inforce"] and s.get("eov") and s["eov"] < today
        if not dead:
            cnt["alive"] += 1
            continue
        if c["repealed"]:
            cnt["dead-in-repealed-unit"] += 1
            continue
        if c["role"] in ("title", "title2"):
            cnt["dead-in-title"] += 1
            continue
        cnt["FLAG"] += 1
        out.append({**c, "eov": s["eov"], "repealed_by": s.get("repealed_by", [])})
    with open(FLAGS, "w") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(cnt.most_common(), f"-> {FLAGS}", len({(r['eli'], r['celex']) for r in out}), "act-celex pairs")


def successors():
    """For every expired cited act: the acts that repeal it (EUR-Lex 'repeals' relation), into the status cache."""
    st = json.loads(STATUS.read_text())
    todo = [c for c, v in st.items() if v.get("found") and not v["inforce"] and "repealed_by" not in v]
    for i in range(0, len(todo), 60):
        chunk = todo[i:i + 60]
        q = ("PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\n"
             "PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
             "SELECT ?celex ?by WHERE { VALUES ?celex { " + " ".join(f'"{c}"^^xsd:string' for c in chunk) + " } "
             "?w cdm:resource_legal_id_celex ?celex . ?o cdm:resource_legal_repeals_resource_legal ?w . "
             "?o cdm:resource_legal_id_celex ?by }")
        req = urllib.request.Request(SPARQL, data=urllib.parse.urlencode({"query": q}).encode(), headers={
            "User-Agent": "research-script", "Accept": "application/sparql-results+json"})
        res = json.load(urllib.request.urlopen(req, timeout=120))
        by = collections.defaultdict(set)
        for b in res["results"]["bindings"]:
            by[b["celex"]["value"]].add(b["by"]["value"])
        for c in chunk:
            st[c]["repealed_by"] = sorted(by.get(c, ()))
        time.sleep(1)
    STATUS.write_text(json.dumps(st, indent=0))
    print(sum(1 for v in st.values() if v.get("repealed_by")), "expired acts with a known repealing act")


if __name__ == "__main__":
    {"extract": extract, "status": status, "flags": flags, "successors": successors}[sys.argv[1]]()
