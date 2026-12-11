"""Find how amending acts changed given units of a base act (history check for D2/D3 candidates).

  .venv/bin/python tools/amend_history.py DU/1997/602 "art\\. 130\\b" ["w art\\. 131"]

For every amending act of BASE (ELI 'Akty zmieniające', PDFs in data/cache/pdf, fetch with pdf_fetch.py one),
cut out the part that amends BASE (from 'W ustawie z dnia <date> r. ... <title words>' to the next
'Art. N. W ustawie' / 'Art. N.' that starts another act's section) and print matches of the patterns.
"""
import glob, json, re, sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
MONTHS = "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split()


def text_of(eli):
    stem = eli.replace("/", "-") + "-*.pdf"
    fs = sorted(glob.glob(str(ROOT / "data/cache/pdf_orig" / stem))) or sorted(glob.glob(str(ROOT / "data/cache/pdf" / stem)))
    if not fs:
        return None
    return re.sub(r"\s+", " ", " ".join(p.get_text() for p in pymupdf.open(fs[0])))


def section(text, base_title):
    """Part of an amending act that amends the base act."""
    m = re.search(r"z dnia (\d{1,2}) (\w+) (\d{4}) r\.", base_title)
    if not m:
        return text
    date = rf"{m.group(1)}\s+{m.group(2)}\s+{m.group(3)}\s*r\."
    lead = re.compile(rf"(?:W|w) ustawie z dnia {date}")
    starts = [x.start() for x in lead.finditer(text)]
    if not starts:
        return text if base_title.lower()[30:60].strip() and "o zmianie ustawy" in text[:400] else ""
    out = []
    for s in starts:
        nxt = re.search(r"Art\.\s*\d+[a-z]*\.\s*(?:W|w) ustawie z dnia|Art\.\s*\d+[a-z]*\.\s*(?:Ustawa|Przepisy|Do |Dotychczasow)", text[s + 20:])
        out.append(text[s: s + 20 + (nxt.start() if nxt else 200000)])
    return " ⟂ ".join(out)


def main():
    base, pats = sys.argv[1], [re.compile(p) for p in sys.argv[2:]]
    d = json.load(open(ROOT / "data/cache/eli/act" / (base + ".json")))
    title = d["title"]
    for r in sorted(d["references"].get("Akty zmieniające", []), key=lambda r: r.get("date") or ""):
        t = text_of(r["id"])
        if t is None:
            print(f"{r.get('date')} {r['id']} (no pdf)")
            continue
        sec = section(t, title)
        for p in pats:
            for m in p.finditer(sec):
                print(f"{r.get('date')} {r['id']} | …{sec[max(0, m.start() - 160):m.end() + 260]}…\n")


if __name__ == "__main__":
    main()
