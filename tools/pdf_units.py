"""ISAP PDF (unified text 'U' or published 'O') -> units, same format as data/units.jsonl.

Layout facts (checked on Prawo budowlane / Kodeks pracy 'U' PDFs, 2026-12):
- body text 12 pt; footnotes 9-10 pt (dropped); page header '©Kancelaria Sejmu', 's. N/M', date (dropped)
- label superscripts are separate spans, size 8, flag bit 0 set, text like '[1]' or '[3a]':
  'Art. 18' '[3a]' '.'  ->  Art. 18^3a
- justified lines can be split into several "lines" with the same baseline -> regrouped by baseline
- '1)' / 'a)' labels are their own span at the same baseline as the text

  python tools/pdf_units.py data/cache/pdf/DU-1974-141-U.pdf   # prints units
  python tools/pdf_units.py --all                              # all PDFs -> data/units_pdf.jsonl
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pymupdf  # noqa: E402

REPEALED_RE = re.compile(r"^\(?\s*(uchylon[yaei]|skreślon[yaei]|wygasł[yaei]?|utracił[aoy]? moc)\s*\)?[\s;.,]*$", re.I)
L = r"\d+[a-z]{0,6}(?:\^\d*[a-z]{0,3})?"
R_ART = re.compile(rf"^Art\.\s*({L})(?:\s*[-–]\s*({L}))?\.\s*(.*)$")
R_PAR = re.compile(rf"^§\s*({L})(?:\s*[-–]\s*({L}))?\.\s*(.*)$")
R_UST = re.compile(rf"^({L})\.\s+(.*)$")
R_PKT = re.compile(rf"^({L})\)\s*(.*)$")
R_LIT = re.compile(r"^([a-z]{1,3}(?:\^\d*[a-z]{0,3})?)\)\s*(.*)$")
R_QUOTED_UNIT = re.compile(r"(?:brzmieniu|brzmienie|się|w brzmieniu)\s*:?\s*„|„\s*(?:Art\.|§|\d+[a-z]{0,4}(?:\^\d+[a-z]*)?[.)]|[a-z]{1,2}\)|Rozdział|DZIAŁ|Dział|Oddział|Załącznik|$)|„\s*$")
R_HEADER = re.compile(r"^(©Kancelaria Sejmu|s\.\s*\d+/\d+|\d{4}-\d\d-\d\d)\s*$")
TRANS_RE = re.compile(r"(?i:przepisy)\s+(?:(?i:przejściowe|dostosowujące|epizodyczne|wprowadzające)|(?i:końcowe))")
def _trans_kind(line):
    """'T' for a transitional/adjusting/episodic heading, 'K' for 'Przepisy końcowe' alone, '' otherwise"""
    m = TRANS_RE.search(line)
    if not m:
        return ""
    return "T" if re.search(r"(?i:przejściow|dostosowując|epizodyczn|wprowadzając)", line) else "K"
R_HEADING = re.compile(r"^(DZIAŁ|Dział|ROZDZIAŁ|Rozdział|Oddział|ODDZIAŁ|TYTUŁ|Tytuł|KSIĘGA|Księga)\b")
R_ANNEX = re.compile(r"^(Załącznik|ZAŁĄCZNIK|Załączniki|ZAŁĄCZNIKI)\b")
SENT_END = re.compile(r"([.;:,)>\]]|\b(oraz|lub|albo|i|a także))\s*$")


def logical_lines(path: str):
    """Yield body lines (text with ^label superscripts), in reading order."""
    doc = pymupdf.open(path)
    for page in doc:
        h = page.rect.height
        rows, sups = {}, []
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    t = sp["text"]
                    if not t.strip() and not t:
                        continue
                    if sp["flags"] & 1 and sp["size"] < 10:
                        sups.append(sp)
                        continue
                    rows.setdefault(round(sp["origin"][1]), []).append(sp)
        for sp in sups:
            # superscript: attach to the nearest baseline row (≈ +4 pt lower), not a rounded guess
            ty = sp["origin"][1] + 4.0
            near = min(rows, key=lambda y: abs(y - ty), default=None)
            y = near if near is not None and abs(near - ty) <= 3.0 else round(ty)
            rows.setdefault(y, []).append(sp)
        for y in sorted(rows):
            sps = sorted(rows[y], key=lambda s: s["origin"][0])
            if max(s["size"] for s in sps) < 11:          # footnotes, small print
                continue
            if y < 0.074 * h:
                continue
            # margin notes ('Dodany § 3 ... wejdzie w życie z dn. ...', ~10 pt) share rows with 12 pt body text
            sps = [sp for sp in sps if sp["size"] >= 11 or (sp["flags"] & 1 and sp["size"] < 10)]
            if not sps:
                continue
            out, x0 = "", sps[0]["bbox"][0]
            for i, sp in enumerate(sps):
                t = sp["text"]
                if sp["flags"] & 1 and sp["size"] < 10:
                    m = re.fullmatch(r"\s*\[?(\d*[a-z]{0,3})\]?\s*", t)
                    nxt = sps[i + 1]["text"] if i + 1 < len(sps) else ""
                    if m and m.group(1) and re.search(r"\d\s*$", out) and not t.strip().endswith(")") and (not re.match(r"\)", nxt or "") or re.fullmatch(r"\s*\d+[a-z]{0,4}\s*", out)):
                        out = out.rstrip() + "^" + m.group(1) + (" " if t.endswith(" ") else "")
                    elif t.endswith(" ") and not out.endswith(" "):
                        out += " "
                    continue  # footnote markers like '1)' are dropped
                out += t if not out or out.endswith(" ") or t.startswith(" ") else (" " + t if sp["origin"][0] - sps[i-1]["bbox"][2] > 1.5 else t)
            out = re.sub(r"\s+", " ", out).strip()
            if out and not R_HEADER.match(out):
                yield out, x0


PL_LETTERS = "abcdefghijklmnoprstuwyz"


def _is_successor(cur_addr, line):
    """True if line starts with the label that would follow the current pkt/lit (a -> b, 3 -> 4 / 3a)."""
    if not cur_addr:
        return False
    last = cur_addr.rsplit("/", 1)[-1]
    kind, _, lab = last.partition(":")
    m = re.match(r"([0-9a-z^]+)\)\s", line + " ")
    if not m:
        return False
    nxt = m.group(1)
    if kind == "lit" and len(lab) == 1 and lab in PL_LETTERS[:-1]:
        return nxt == PL_LETTERS[PL_LETTERS.index(lab) + 1]
    if kind == "pkt" and (mm := re.fullmatch(r"(\d+)([a-z]?)", lab)):
        n = int(mm.group(1))
        return nxt in (str(n + 1), f"{n}{chr(ord(mm.group(2)) + 1) if mm.group(2) else 'a'}")
    return False


MARKS = {}   # path -> {addr: "future" | "old"}: unit begins inside ISAP <...> (not yet in force) / [...] (to change)


def units(path: str):
    """Return {addr: (text, repealed)}; ISAP wording marks of each unit go to MARKS[path]."""
    art = None
    lvl1 = None   # art:X/par:Y or art:X/ust:Y
    pkt = None
    cur_addr, cur_text = None, []
    started = False
    in_heading = False
    prev_line = ""
    collected = []
    in_quote, depth = False, 0
    last_art = None     # label of the last article seen (for 'Rozdział N (uchylony)' gaps)
    trans = {"top": "", "ch": "", "lvl": "ch"}   # inside a 'Przepisy przejściowe/końcowe' DZIAŁ or Rozdział
    mark, close_pending = None, False   # open ISAP marker block: "future" <...> / "old" [...]
    unit_mark = MARKS.setdefault(path, {})
    unit_mark.clear()

    def emit():
        if cur_addr:
            t = " ".join(cur_text).strip()
            collected.append((cur_addr, t, bool(REPEALED_RE.match(t))))

    def start(addr, text):
        nonlocal cur_addr, cur_text
        emit()
        cur_addr, cur_text = addr, [text] if text else []
        if mark and addr not in unit_mark:
            unit_mark[addr] = mark

    def handle_sub(rest):
        """after 'Art. N.' the same line may begin '§ 1.' or '1.' (possibly inside ISAP '[...]' / '<...>' markers)"""
        nonlocal lvl1, pkt
        rest = rest.lstrip("<>[] ")
        if m := R_PAR.match(rest):
            lvl1 = f"{art}/par:{m.group(1)}"; pkt = None
            start(lvl1, m.group(3)); return True
        if m := R_UST.match(rest):
            lvl1 = f"{art}/ust:{m.group(1)}"; pkt = None
            start(lvl1, m.group(2)); return True
        return False

    for raw, x0 in logical_lines(path):
        sr = raw.strip()
        if close_pending:
            mark, close_pending = None, False
        lead = re.sub(r"^(?:Art\.|§)\s*[0-9a-z^]+\.\s*", "", sr)   # 'Art. 64a. [1. ...': marker after the label
        if mark is None and lead and lead[0] in "<[":
            mark = "future" if lead[0] == "<" else "old"
        if mark and sr.rstrip(" ;.,:").endswith(">" if mark == "future" else "]"):
            close_pending = True
        # ISAP marks provisions not yet in force with <...>; keep the text, drop the markers for matching
        line = raw.lstrip("<>[] ").strip()
        if started and R_ANNEX.match(line):
            break
        # quoted amendment text ('otrzymuje brzmienie: „Art. 5. ...”;') belongs to the amending unit, not to this act
        if in_quote:
            if cur_addr:
                cur_text.append(line)
            depth += line.count("„") - line.count("”") - line.count("“")
            if depth <= 0:
                in_quote, depth = False, 0
            prev_line = line
            continue
        d = line.count("„") - line.count("”") - line.count("“")
        if d > 0 and started and R_QUOTED_UNIT.search(line):
            # quoted amendment text: '... otrzymuje brzmienie: „Art. 5. ...' / '„2) ...' until the closing mark
            in_quote, depth = True, d
            if cur_addr:
                cur_text.append(line)
            prev_line = line
            continue
        boundary = (not prev_line) or bool(SENT_END.search(prev_line)) or in_heading \
            or bool(re.fullmatch(r"(\d+[a-z]{0,4}(\^\d*[a-z]{0,3})?|[a-z]{1,3})\)", line)) \
            or _is_successor(cur_addr, line)   # 'b)' right after lit a, even when the text forgot its ';'
        if m := R_ART.match(line):
            started = True
            in_heading = False
            if m.group(2):   # range 'Art. 19–21. (uchylone)'
                emit(); cur_addr = None
                a, b = m.group(1), m.group(2)
                if a.isdigit() and b.isdigit() and 0 <= int(b) - int(a) <= 400:
                    for n in range(int(a), int(b) + 1):
                        collected.append((f"art:{n}", m.group(3), bool(REPEALED_RE.match(m.group(3)))))
                else:
                    for x in (a, b):
                        collected.append((f"art:{x}", m.group(3), bool(REPEALED_RE.match(m.group(3)))))
                art = None
                last_art = b
                prev_line = line
                continue
            art = f"art:{m.group(1)}"; lvl1 = None; pkt = None
            last_art = m.group(1)
            if trans["top"] or trans["ch"]:
                kind = "T" if "T" in (trans["top"], trans["ch"]) else "K"
                collected.append((f"trans:{m.group(1)}", kind, False))
            start(art, "")
            rest = m.group(3)
            if not handle_sub(rest):
                cur_text.append(rest)
                if REPEALED_RE.match(rest):
                    pass
            prev_line = line
            continue
        if not started:
            continue
        if R_HEADING.match(line) and boundary:
            emit(); cur_addr, cur_text = None, []
            in_heading = True
            lv = "top" if re.match(r"(DZIAŁ|Dział|TYTUŁ|Tytuł|KSIĘGA|Księga)\b", line) else "ch" if re.match(r"(ROZDZIAŁ|Rozdział)\b", line) else None
            if lv:
                trans["lvl"] = lv
                trans[lv] = _trans_kind(line)
                if lv == "top":
                    trans["ch"] = ""
            elif _trans_kind(line):
                trans[trans["lvl"]] = _trans_kind(line)
            if last_art and re.search(r"\((?:uchylon|skreślon)[yaei]\)\s*$", line):
                collected.append((f"gap:{last_art}", line, True))
            prev_line = line
            continue
        if in_heading:
            # 'Rozdział 4' + '(uchylony)': the whole chapter is gone and ISAP no longer lists its article numbers;
            # mark a repealed gap after the last article seen
            if last_art and REPEALED_RE.match(line):
                collected.append((f"gap:{last_art}", line, True))
            if _trans_kind(line):
                trans[trans["lvl"]] = max(trans[trans["lvl"]], _trans_kind(line))
            prev_line = line
            continue
        if art and boundary:
            if m := R_PAR.match(line):
                lvl1 = f"{art}/par:{m.group(1)}"; pkt = None
                start(lvl1, m.group(3)); prev_line = line; continue
            if (m := R_UST.match(line)) and not R_PKT.match(line):
                lvl1 = f"{art}/ust:{m.group(1)}"; pkt = None
                start(lvl1, m.group(2)); prev_line = line; continue
            if m := R_PKT.match(line):
                pkt = f"{lvl1 or art}/pkt:{m.group(1)}"
                start(pkt, m.group(2)); prev_line = line; continue
            if (m := R_LIT.match(line)) and (pkt or lvl1):
                start(f"{pkt or lvl1}/lit:{m.group(1)}", m.group(2)); prev_line = line; continue
        if cur_addr:
            cur_text.append(line)
        prev_line = line
    emit()
    # parent units get the concatenated text of their first own line only; existence is what matters
    seen = {}
    for addr, t, rep in collected:
        if addr not in seen:
            seen[addr] = (t, rep)
        else:
            # duplicate address (quoted amendment text etc.): keep first, but OR the repealed flag only if both say so
            seen[addr] = (seen[addr][0], seen[addr][1] and rep)
    return seen


def eli_of(pdf: Path) -> str:
    pub, y, pos, _ = pdf.stem.split("-")
    return f"{pub}/{y}/{pos}"


def _parse_one(pdf_path: str):
    pdf = Path(pdf_path)
    cache = ROOT / "data/cache/pdfunits" / (pdf.stem + ".jsonl")
    if cache.exists() and cache.stat().st_mtime >= pdf.stat().st_mtime and cache.stat().st_mtime >= Path(__file__).stat().st_mtime:
        return pdf.name, "cached"
    try:
        u = units(str(pdf))
    except Exception as e:
        return pdf.name, f"FAIL {e}"
    cache.parent.mkdir(parents=True, exist_ok=True)
    tmp = cache.with_suffix(".tmp")
    with tmp.open("w") as fo:
        for addr, (t, rep) in u.items():
            fo.write(json.dumps({"eli": eli_of(pdf), "addr": addr, "text": t, "repealed": rep, "src": pdf.name,
                                 "mark": MARKS.get(str(pdf), {}).get(addr)}, ensure_ascii=False) + "\n")
    tmp.rename(cache)
    return pdf.name, f"ok {len(u)}"


def main():
    if sys.argv[1] == "--all":
        from multiprocessing import Pool
        pdfs = sorted(str(p) for p in (ROOT / "data/cache/pdf").glob("*.pdf"))
        with Pool(12) as pool:
            for name, res in pool.imap_unordered(_parse_one, pdfs, chunksize=4):
                if not res.startswith(("cached", "ok")):
                    print(name, res, file=sys.stderr)
        out = ROOT / "data" / "units_pdf.jsonl"
        n = 0
        with out.open("w") as fo:
            for c in sorted((ROOT / "data/cache/pdfunits").glob("*.jsonl")):
                for line in open(c):
                    fo.write(line); n += 1
        print("pdfs", len(pdfs), "units", n)
    else:
        for addr, (t, rep) in units(sys.argv[1]).items():
            print(("R " if rep else "  ") + addr, "|", t[:90])


if __name__ == "__main__":
    main()
