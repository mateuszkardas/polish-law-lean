"""Mechanical quote check for the published findings: no language model involved.

For each finding: fetch fresh act details from the ELI API (eli.gov.pl), download the current unified text
(type U PDF, Kancelaria Sejmu) into data/cache/quote_check/<date>/, and check that every quoted fragment is in it.
Two match levels: "exact" (after whitespace normalisation) and "letters" (letters and digits only, which tolerates
hyphenation, quote styles and page headers splitting a word). Also prints the cited articles for human reading.

  uv run python tools/verify_quotes.py            # writes results/quote_check.md
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eli_fetch as ef  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data/cache/quote_check" / date.today().isoformat()
REPORT = ROOT / "results/quote_check.md"

# id, act ELI, quotes that must appear verbatim, articles to print, fragments that must NOT appear
FINDINGS = [
    {"id": "D8 #5 (prekursory)", "eli": "DU/2016/669",
     "quotes": ["wbrew przepisom rozporządzenia (UE) nr 98/2013", "wprowadza, posiada lub używa"],
     "absent": ["2019/1148"],
     "arts": ["12", "13"]},
    {"id": "D8 #29 (nasiona konopi)", "eli": "DU/2004/963",
     "quotes": ["art. 17a ust. 2 rozporządzenia Komisji (WE) nr 245/2001", "60 % wartości celnej", "1207 99 91"],
     "absent": ["2016/1237", "507/2008"],
     "arts": ["39a"]},
    {"id": "D6 #122 (ustawa sankcyjna)", "eli": "DU/2022/835",
     "quotes": ["z wyłączeniem art. 8, art. 12 i art. 16",
                "lub na podstawie art. 7 ust. 1 lub art. 8 rozporządzenia 269/2014", "w wysokości do 20 000 000 zł"],
     "absent": [],
     "arts": ["1", "6"]},
    {"id": "D6 #92 (Prawo pocztowe)", "eli": "DU/2012/1529",
     "quotes": ["stosuje opłaty za usługi powszechne przekraczające maksymalne roczne poziomy tych opłat", "w cenniku objętym zgodą"],
     "absent": [],
     "arts": ["55", "57", "58", "126"]},
    {"id": "D6 #146 (zabytki)", "eli": "DU/2003/1568",
     "quotes": ["kto bez pozwolenia umieszcza na zabytku wpisanym do rejestru",
                "tablicę reklamową lub urządzenie reklamowe"],
     "absent": [],
     "arts": ["36aa", "107da", "118"]},
    {"id": "D3 #17 (komunikacja miejska)", "eli": "DU/2001/1371",
     "quotes": ["któremu powierzono to zadanie na mocy porozumienia, o którym mowa w art. 4 pkt 7a",
                "w granicach określonych w art. 4 pkt 7a lit. a albo lit. b",
                "będącego siedzibą związku międzygminnego, o którym mowa w art. 4 pkt 7a",
                "7a) (uchylony)"],
     "absent": [],
     "arts": ["18"]},
    # kandydaci do drugiego posta (oceny GPT, Fable, Gemini, Grok, 13.12.2026)
    {"id": "D5 #1 (karetki pod SOR)", "eli": "DU/2006/1410",
     "quotes": ["maksymalny czas na przyjęcie pacjenta od zespołu ratownictwa medycznego"],
     "absent": [], "arts": ["45a"]},
    {"id": "D6 #125 (laptopy z przyszłości)", "eli": "DU/2023/1369",
     "quotes": ["wyprodukowany nie wcześniej niż 9 miesięcy od dnia sprzedaży"], "absent": [], "arts": ["23"]},
    {"id": "D6 #59 (Karta Dużej Rodziny)", "eli": "DU/2014/1863",
     "quotes": ["1 541,55 mln zł"], "absent": [], "arts": ["36"]},
    {"id": "D6 #60 (kara łączna biegłych rewidentów)", "eli": "DU/2017/1089",
     "quotes": ["ani nie może być niższa od najwyższej z orzeczonych kar pieniężnych"], "absent": [], "arts": ["159", "162"]},
    {"id": "D6 #151 (świadectwa energetyczne)", "eli": "DU/2014/1200",
     "quotes": ["w terminie 3 miesięcy od dnia ogłoszenia niniejszej ustawy"], "absent": [], "arts": ["46", "52"]},
    {"id": "D6 #147 (Służba Więzienna, 28 lat i 6 miesięcy)", "eli": "DU/2010/523",
     "quotes": ["25 lat służby, ale niewięcej niż 28 lat i 6 miesięcy", "28 lat i 6 miesięcy służby"], "absent": [], "arts": ["208f"]},
    {"id": "D6 #58 (dwa art. 38a)", "eli": "DU/2010/857",
     "quotes": [], "absent": [], "arts": ["38a"]},
    {"id": "D6 #72 (stoczniowcy, równo 10 lat)", "eli": "DU/2008/1569",
     "quotes": ["więcej niż 5 lat, lecz mniej niż 10 lat", "więcej niż 10 lat, lecz mniej niż 25 lat"], "absent": [], "arts": ["118"]},
    {"id": "D5 #12 (pieczęcie i tablice, 1955)", "eli": "DU/1980/18",
     "quotes": [], "absent": [], "arts": ["3", "16d"]},
    {"id": "D6 #74 (szczepienia w aptece z Funduszu)", "eli": "DU/2008/1570",
     "quotes": ["podlegają finansowaniu ze środków Funduszu"], "absent": [], "arts": ["17a", "19"]},
]

HEADER = re.compile(r"©\s*Kancelaria Sejmu\s*s\.\s*\d+/\d+|\b\d{4}-\d{2}-\d{2}\b")


def details(eli):
    pub, y, pos = eli.split("/")
    return ef.get(f"/acts/{pub}/{y}/{pos}")  # fresh, not cached


def fetch_u(eli, d):
    texts = {t["type"]: t["fileName"] for t in d.get("texts") or []}
    fn = texts.get("U")
    if not fn or not fn.lower().endswith(".pdf"):
        return None, None
    pub, y, pos = eli.split("/")
    dst = OUT_DIR / f"{pub}-{y}-{pos}-U.pdf"
    if not dst.exists():
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        url = f"{ef.BASE}/acts/{pub}/{y}/{pos}/text/U/{urllib.parse.quote(fn)}"
        req = urllib.request.Request(url, headers={"User-Agent": ef.UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            dst.write_bytes(r.read())
        time.sleep(1)
    return dst, fn


def pdf_text(p):
    import pymupdf
    t = " ".join(pg.get_text() for pg in pymupdf.open(p))
    t = HEADER.sub(" ", t)
    return re.sub(r"\s+", " ", t)


def letters(s):
    return re.sub(r"[^0-9a-ząćęłńóśźż]", "", s.lower())


def article(text, num):
    m = re.search(rf"Art\. {re.escape(num)}\. ", text)
    if not m:
        return None
    nxt = re.search(r"Art\. \d+[a-z]*\. ", text[m.end():])
    end = m.end() + nxt.start() if nxt else m.end() + 4000
    return text[m.start():min(end, m.start() + 4000)]


def main():
    lines = [f"# Mechaniczna kontrola cytatów ({date.today().isoformat()})", "",
             "Bez modeli językowych: świeży tekst ujednolicony (PDF typu U) z API ELI, porównanie znak po znaku.",
             "`exact` = po normalizacji spacji; `letters` = tylko litery i cyfry (odporne na dzielenie wyrazów).",
             "Skrypt: `tools/verify_quotes.py`.", ""]
    ok_all = True
    for f in FINDINGS:
        d = details(f["eli"])
        p, fn = fetch_u(f["eli"], d)
        lines += [f"## {f['id']}: {d.get('title', '')[:120]}", "",
                  f"- ELI {f['eli']}, status: {d.get('status')}, plik U: `{fn}`, changeDate: {d.get('changeDate')}"]
        if not p:
            lines += ["- **brak tekstu U**", ""]
            ok_all = False
            continue
        t = pdf_text(p)
        tl = letters(t)
        for q in f["quotes"]:
            if q in t:
                st = "exact"
            elif letters(q) in tl:
                st = "letters"
            else:
                st = "**BRAK**"
                ok_all = False
            lines.append(f"- cytat {st}: „{q}”")
        for q in f["absent"]:
            st = "nie występuje (zgodnie z opisem)" if letters(q) not in tl else "**WYSTĘPUJE**"
            if "WYST" in st:
                ok_all = False
            lines.append(f"- „{q}”: {st}")
        lines.append("")
        for a in f["arts"]:
            body = article(t, a)
            lines += [f"<details><summary>Art. {a}</summary>", "", body or "(nie znaleziono)", "", "</details>", ""]
    lines.insert(5, f"**Wynik: {'wszystkie cytaty znalezione' if ok_all else 'SĄ BRAKI, patrz niżej'}.**\n")
    REPORT.write_text("\n".join(lines))
    print(REPORT, "OK" if ok_all else "MISSING")


if __name__ == "__main__":
    main()
