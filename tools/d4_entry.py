"""D4/C9: ELI entryIntoForce vs the act's own entry-into-force clause (deterministic, cached texts only).

For every act with inForce=IN_FORCE (or all with --all) and a cached text, find the act's own clause
"<Rozporządzenie|Ustawa|...> wchodzi w życie ..." (last occurrence whose subject matches the act type),
compute the date from the clause and the publication date (`promulgation`), and compare with ELI `entryIntoForce`.
Clauses handled: z dniem ogłoszenia; z dniem następującym po dniu ogłoszenia; po upływie N dni / N miesięcy /
N tygodni od dnia ogłoszenia; z dniem D miesiąca RRRR r. Skipped: "z mocą od" (retroactive), other forms.
Output: results/d4_entry_flags.jsonl (one line per mismatch) and counts on stdout.
"""
import json, glob, os, re, sys, datetime, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTHS = {m: i + 1 for i, m in enumerate(
    "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split())}
WORDS = {"jednego": 1, "trzech": 3, "siedmiu": 7, "czternastu": 14, "trzydziestu": 30, "dwóch": 2, "sześciu": 6,
         "dziesięciu": 10, "dwudziestu": 20, "dwudziestu jeden": 21, "jednego miesiąca": 1}
SUBJ = {"Rozporządzenie": "Rozporządzenie", "Ustawa": "Ustawa", "Zarządzenie": "Zarządzenie",
        "Obwieszczenie": "Obwieszczenie", "Dekret": "Dekret", "Uchwała": "Uchwała"}
MOJI = str.maketrans({"à": "ą", "∏": "ł", "˝": "ż", "´": "ę", "Ê": "ś", "ç": "ć", "ê": "ę", "Ù": "Ł",
                      "Ó": "Ó", "ƒ": "ń", "è": "č"})


def text(eli):
    s = eli.replace("/", "-")
    for p in (f"data/cache/pdftext_orig/{s}-O.txt", f"data/cache/pdftext/{s}-O.txt"):
        if os.path.exists(ROOT / p):
            return (ROOT / p).read_text(errors="ignore")
    for p in (f"data/cache/pdf_orig/{s}-O.pdf", f"data/cache/pdf/{s}-O.pdf", f"data/cache/pdf/{s}-U.pdf"):
        if os.path.exists(ROOT / p):
            try:
                import pymupdf
                return " ".join(pg.get_text() for pg in pymupdf.open(str(ROOT / p)))
            except Exception:
                return ""
    return ""


def add_months(d, n):
    m = d.month - 1 + n
    y, m = d.year + m // 12, m % 12 + 1
    import calendar
    return datetime.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def num(s):
    s = s.strip()
    return int(s) if s.isdigit() else WORDS.get(s)


def expected(clause, pub):
    c = clause
    if "z mocą od" in c:
        return None, "retro"
    m = re.match(r"z dniem (\d{1,2}) (\w+) (\d{4}) ?r", c)
    if m and m.group(2) in MONTHS:
        return datetime.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1))), "explicit"
    if pub is None:
        return None, "nopub"
    if re.match(r"z dniem ogłoszenia", c):
        return pub, "ogloszenia"
    if re.match(r"z dniem następującym po dniu (jego )?ogłoszenia", c):
        return pub + datetime.timedelta(days=1), "nastepny"
    m = re.match(r"po upływie ([\w ]{1,20}?) (dni|tygodni|tygodnia|miesięcy|miesiąca|miesiące) od dnia (jego )?ogłoszenia", c)
    if m:
        n = num(m.group(1))
        if n is None:
            return None, "word"
        u = m.group(2)
        if u == "dni":
            return pub + datetime.timedelta(days=n + 1), "dni"
        if u.startswith("tygod"):
            return pub + datetime.timedelta(days=7 * n + 1), "tyg"
        return add_months(pub, n) + datetime.timedelta(days=1), "mies"
    return None, "other"


def clause_of(t, typ):
    t = re.sub(r"\s+", " ", t.translate(MOJI)).replace("- ", "")
    subj = SUBJ.get(typ)
    if not subj:
        return None
    # last own clause: skip clauses quoted from an amended act (closing quote before the sentence ends)
    for m in reversed(list(re.finditer(rf"{subj} wchodzi w życie ", t))):
        tail = t[m.end():m.end() + 200]
        end = re.search(r"\.(\s|\d\)|$)", tail)
        sent = tail[:end.start() + 1] if end else tail
        if "”" in sent or "\"" in sent or "''" in sent:
            continue
        return tail[:160]
    return None


def main():
    allacts = "--all" in sys.argv
    only = None
    if "--only" in sys.argv:
        only = {json.loads(l)["eli"] for l in open(sys.argv[sys.argv.index("--only") + 1])}
    out = open(ROOT / ("results/d4_entry_flags.jsonl" if only is None else "results/d4_entry_recheck.jsonl"), "w")
    C = collections.Counter()
    for f in sorted(glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json"))):
        d = json.load(open(f))
        if not allacts and d.get("inForce") != "IN_FORCE":
            continue
        if only and d["ELI"] not in only:
            continue
        eif = d.get("entryIntoForce")
        if not eif:
            C["no_eif"] += 1
            continue
        t = text(d["ELI"])
        if not t:
            C["no_text"] += 1
            continue
        cl = clause_of(t, d.get("type"))
        if cl is None:
            C["no_clause"] += 1
            continue
        pub = datetime.date.fromisoformat(d["promulgation"]) if d.get("promulgation") else None
        exp, kind = expected(cl, pub)
        C["kind_" + kind] += 1
        if exp is None:
            continue
        diff = (datetime.date.fromisoformat(eif) - exp).days
        tol = 0 if kind == "explicit" else 1
        if abs(diff) > tol:
            C["mismatch_" + kind] += 1
            out.write(json.dumps(dict(eli=d["ELI"], type=d.get("type"), title=d.get("title", "")[:140],
                                      status=d.get("status"), eli_entry=eif, expected=exp.isoformat(), diff=diff,
                                      kind=kind, promulgation=d.get("promulgation"), clause=cl[:160]),
                                 ensure_ascii=False) + "\n")
            out.flush()
    for k, v in sorted(C.items()):
        print(f"{k:22s} {v}")


if __name__ == "__main__":
    main()
