"""D1 fault triage: why is a regulation still 'in force' in ISAP when all of its statutory bases are gone?

Input: the full D1 faults (lean/PlLaw/D1/C*.lean, theorem faults_eq) minus one-off acts, amending regulations and
rows where ISAP names the wrong basis (M1). For each remaining regulation (default: promulgated 2005 or later):
  1. find the act(s) R that removed its basis: 'Akty uchylające' of a dead statute, or for a repealed unit the
     statute's amending acts in force after the regulation;
  2. look in R's original text for transitional sentences about executive acts of that statute
     ('zachowują moc', 'przepisy wykonawcze wydane na podstawie', 'stosuje się do dnia') and pull a deadline;
  3. note whether R lists the regulation under 'Akty uznane za uchylone' (then ISAP is simply inconsistent).
Output: data/flags/d1_triage.jsonl, one row per regulation, for reading by hand. It does not decide defects.
"""
import collections
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import pdf_fetch as pf  # noqa: E402

ONEOFF = re.compile(
    r"w sprawie (?:utworzenia|zniesienia|połączenia|podziału|przekształcenia|likwidacji|nadania (?:statutu|nazwy|imienia|praw)"
    r"|zmiany (?:granic|nazwy|siedziby)|ustalenia granic|włączenia|wyłączenia|przejęcia|nadania niektórym|zmiany statutu"
    r"|uznania|zatwierdzenia statutu|emisji|zarządzenia wyborów|okręgów wyborczych|reorganizacji|ustanowienia wolnego obszaru)"
    r"|o utworzeniu|o zniesieniu|o połączeniu|o zmianie granic|o ustaleniu granic|o nadaniu|o włączeniu", re.I)
AMENDING = re.compile(r"zmieniające rozporządzenie|zmieniający rozporządzenie|o zmianie rozporządzenia|uchylające rozporządzenie", re.I)
# keyword; the clause around it is a +-350 char window ("art. 15 ust. 3" has dots, so no sentence split)
TRANS = re.compile(r"zachowuj[eą] moc|przepisy wykonawcze wydane na podstawie|dotychczasowe przepisy wykonawcze", re.I)
DEADLINE = re.compile(r"(?:nie dłużej niż|niedłużej niż|jednak nie dłużej|nie później niż)[^;]{0,60}", re.I)


def faults():
    out = set()
    for f in glob.glob(str(ROOT / "lean/PlLaw/D1/C*.lean")):
        m = re.search(r"faults_eq : faults snapshot regs = \[(.*?)\]", open(f).read(), re.S)
        if m:
            out |= set(re.findall(r'"(DU/\d+/\d+)"', m.group(1)))
    return out


def text_of(eli):
    stem = eli.replace("/", "-")
    for d in ("pdftext_orig", "pdftext"):
        p = ROOT / "data/cache" / d / f"{stem}-O.txt"
        if p.exists():
            return p.read_text(errors="ignore")
    try:
        import pymupdf
        pf.fetch_pdf(eli, "O")
        t = " ".join(pg.get_text() for pg in pymupdf.open(str(pf.ORIG / f"{stem}-O.pdf")))
        t = re.sub(r"\s+", " ", t)
        (ROOT / "data/cache/pdftext_orig" / f"{stem}-O.txt").write_text(t)
        return t
    except Exception as e:  # missing or broken PDF
        print("no text", eli, e, file=sys.stderr)
        return ""


def title_key(title):
    """'Ustawa z dnia 18 grudnia 2003 r. o ochronie roślin' -> ('18 grudnia 2003', 'o ochronie roślin')"""
    m = re.search(r"z dnia (\d{1,2} \w+ \d{4}) r\.\s*(.*)", title)
    return (m.group(1), m.group(2)[:40].rstrip(" .")) if m else (None, None)


def main():
    since = int(sys.argv[1]) if len(sys.argv) > 1 else 2005
    fl = faults()
    m1 = {json.loads(l)["reg"] for l in open(ROOT / "data/flags/m1.jsonl") if '"isap_differs"' in l}
    rows = collections.defaultdict(list)
    for l in open(ROOT / "data/flags/d1.jsonl"):
        r = json.loads(l)
        if r["reg"] in fl:
            rows[r["reg"]].append(r)
    out, stats = [], collections.Counter()
    for reg, rs in sorted(rows.items()):
        title = rs[0]["reg_title"]
        if int(reg.split("/")[1]) < since:
            continue
        if ONEOFF.search(title) or AMENDING.search(title) or reg in m1:
            stats["skipped"] += 1
            continue
        rd = pf.details(reg)
        reg_date = rd.get("entryIntoForce") or rd.get("promulgation") or ""
        rec = {"reg": reg, "title": title, "reg_entry": reg_date, "bases": []}
        for r in rs:
            b = pf.details(r["basis"])
            refs = b.get("references", {})
            if r["verdict"] == "basis_act_dead":
                cands = [x for x in refs.get("Akty uchylające", [])] or [x for x in refs.get("Uchylenia wynikające z", [])]
            else:
                cands = [x for x in refs.get("Akty zmieniające", []) if (x.get("date") or "") >= reg_date[:10]]
            date, name = title_key(b.get("title", ""))
            art = None
            m = re.match(r"art\.\s*(\d+[a-z]*)", r["cite"])
            if m:
                art = m.group(1)
            found = []
            for c in cands:
                rid = c["id"]
                cd = pf.details(rid)
                deemed = [x["id"] for x in cd.get("references", {}).get("Akty uznane za uchylone", [])]
                t = text_of(rid)
                hits = []
                seen = set()
                for mt in TRANS.finditer(t):
                    a = max(0, mt.start() - 350)
                    s = t[a:mt.end() + 350]
                    if (art and re.search(rf"art\.\s*{art}(?![a-z0-9])", s)) and a // 500 not in seen:
                        seen.add(a // 500)
                        dl = DEADLINE.search(s)
                        hits.append({"sentence": s.strip()[:760], "deadline": dl.group(0) if dl else None})
                if hits or reg in deemed:
                    found.append({"by": rid, "by_date": c.get("date"), "deems_reg_repealed": reg in deemed, "hits": hits[:4]})
            rec["bases"].append({"basis": r["basis"], "basis_title": b.get("title", "")[:120], "cite": r["cite"],
                                 "verdict": r["verdict"], "detail": r["detail"], "candidates": len(cands), "found": found})
        k = ("deemed" if any(f["deems_reg_repealed"] for b in rec["bases"] for f in b["found"]) else
             "transitional" if any(f["hits"] for b in rec["bases"] for f in b["found"]) else "nothing_found")
        rec["class"] = k
        stats[k] += 1
        out.append(rec)
        print(reg, k, file=sys.stderr)
    with open(ROOT / "data/flags/d1_triage.jsonl", "w") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(dict(stats))


if __name__ == "__main__":
    main()
