"""D2/D3: references in statute texts that point at repealed or non-existent provisions.

Source texts: data/units_pdf.jsonl (fresh ISAP unified texts) preferred, else data/units.jsonl (Lexifina).
Every citation "art. X ust. Y pkt Z" inside a live unit is resolved to (target act, address):
  - relative: "ust. 2" / "pkt 3" / "§ 2" / "lit. b" -> completed from the citing unit's own address
  - "niniejszej ustawy" / no act designation -> same act (D3, internal)
  - "ustawy z dnia D M Y r. o ..." -> statute by date + title words (D2, external)
  - code names ("Kodeksu cywilnego", "k.p.a.", "Konstytucji") -> fixed ELI ids
  - EU acts, treaties, conventions, "ustawy, o której mowa w ..." (anaphora) -> skipped (counted)
Target state from tools/unitindex.py. Output data/flags/d2.jsonl: one row per bad reference
(state repealed / missing / absent_newer), plus counters printed.
Also data/flags/refgraph.jsonl: every explicit internal reference with its target state (input of d1b_hollow.py).

  python tools/d2_refs.py [--acts DU/1974/141 ...]
"""
import json, re, sys, glob, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402
from unitindex import UnitIndex  # noqa: E402
from d1_transitional import pl_date  # noqa: E402

CODES = {  # name fragment (genitive, as cited) -> ELI of the act
    r"Konstytucji(?: Rzeczypospolitej Polskiej)?": "DU/1997/483",
    r"Kodeksu cywilnego|k\.c\.": "DU/1964/93",
    r"Kodeksu postępowania cywilnego|k\.p\.c\.": "DU/1964/296",
    r"Kodeksu pracy|k\.p\.": "DU/1974/141",
    r"Kodeksu karnego wykonawczego|k\.k\.w\.": "DU/1997/557",
    r"Kodeksu karnego skarbowego|k\.k\.s\.": "DU/1999/930",
    r"Kodeksu karnego|k\.k\.": "DU/1997/553",
    r"Kodeksu postępowania karnego|k\.p\.k\.": "DU/1997/555",
    r"Kodeksu postępowania administracyjnego|k\.p\.a\.": "DU/1960/168",
    r"Kodeksu rodzinnego i opiekuńczego|k\.r\.o\.": "DU/1964/59",
    r"Kodeksu spółek handlowych|k\.s\.h\.": "DU/2000/1037",
    r"Kodeksu wykroczeń|k\.w\.": "DU/1971/114",
    r"Kodeksu postępowania w sprawach o wykroczenia": "DU/2001/1148",
    r"Kodeksu wyborczego": "DU/2011/112",
    r"Ordynacji podatkowej": "DU/1997/926",
    r"Kodeksu morskiego": "DU/2001/1545",
    r"Kodeksu rolnego": None,
}
SKIP_AFTER = re.compile(r"^\s*(?:i\s+\d+\s+)?(?:[a-ząćęłńóśźż]+\s+(?:kodeksu|rozporządzenia|dyrektywy|aktu|konwencji|umowy|traktatu)|unijn\w*|wspólnotow\w*|rozporządzenia|dyrektywy|decyzji|Traktatu|traktatu|Konwencji|konwencji|umowy|Umowy|Statutu|statutu|Protokołu|protokołu|Karty|regulaminu|Regulaminu|załącznika|aktu|Porozumienia|porozumienia|ustawy,\s+o\s+której|ustaw,|ustawy\s+wymienionej|ustawy\s+zmienianej|tej\s+ustawy|przepisów|uchwały|rozporządzeń|wytycznych|zarządzenia|obwieszczenia|kodeksu\b|Kodeksu\s+(?:celnego|dobrej|graniczn))")
CITE_START = re.compile(r"(?<![\w.])(?:[Aa]rt\.|§|ust\.|pkt|lit\.)\s*\d|(?<![\w.])lit\.\s*[a-z]\b")
LIVE = {"obowiązujący", "akt posiada tekst jednolity"}
AMENDING = re.compile(r"\bo zmianie\b|przepisy wprowadzające|o wprowadzeniu|\bzmieniająca\b")
AMEND_LEADIN = re.compile(r"(?:W|w) (?:ustawie|ustawy|rozporządzeniu|Kodeksie|kodeksie|ustawach)\b.{0,400}?(?:wprowadza się następując\w+ zmian|wprowadza się zmian|otrzymuje brzmienie|dodaje się|uchyla się|skreśla się)", re.S)
AMEND_OP = re.compile(r"otrzymuj\w+ brzmienie|dodaje się|uchyla się|skreśla się|w brzmieniu:|po wyrazach|wyrazy „|wyraz „")
OLD_ACT = re.compile(r"ustawy uchylanej|ustawy zmienianej|uchylonej ustawy|ustawy, o której mowa w art|Dotychczasow|dotychczasow")
ORDER = ["art", "par", "ust", "pkt", "lit", "tiret"]
SENT_SPLIT = re.compile(r";|\.\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ])")
FOREIGN_IN_SENT = re.compile(r"ustaw\w* z dnia|powołanej ustawy|tego przepisu|tej ustawy|ustawy uchylanej|Kodeks|kodeks|Ordynacj|tej ustawy|rozporządzeni|dyrektyw|Konstytucj|ustawy o |ustawie o |przepisów o ")
SPENT = re.compile(r"wchodz\w* w życie|tracą moc z dniem|traci moc z dniem|wchodzi w życie")
ISAP_MARKS = re.compile(r"[\[\]<>]")     # ISAP editorial markers: [current wording] <future wording>


def statute_index():
    """(date, first word) -> list of (ELI, title) for statutes."""
    idx = collections.defaultdict(list)
    for f in glob.glob(str(ROOT / "data/cache/eli/list/DU/*.json")):
        for it in json.load(open(f))["items"]:
            if it.get("type") not in ("Ustawa", "Dekret", "Ustawa konstytucyjna"):
                continue
            d = pl_date(it["title"])
            if d:
                idx[d].append((it["ELI"], it["title"].lower(), it.get("status")))
    return idx


def resolve_external(rest, sidx):
    """rest = text right after the citation. -> (eli|None, reason)"""
    r = rest.lstrip(" ,")
    r = re.sub(r"^\(?[ivxl]+\)\s*", "", r)
    r = re.sub(r"^(?:(?:akapit\w*|zdani\w+|część\w*|tiret|ppkt|ppkt\.)\s+\w+[,\s]*)+", "", r)
    if re.match(r"(?:dodatku|sekcji|tabeli|kolumny|poz\.|pozycji)\b", r):
        return None, "skip-foreign"
        # 'art. 4 ust. 2 lit. a pkt (i) rozporządzenia 168/2013'
    if r.startswith("niniejszej ustawy") or r.startswith("niniejszego kodeksu") or r.startswith("niniejszej"):
        return "SELF", "explicit-self"
    for pat, eli in CODES.items():
        if re.match(r"(?:ustawy\s+[–-]\s*)?(?:" + pat + r")", r):
            return (eli, "code") if eli else (None, "code-unknown")
    m = re.match(r"ustawy\s+z\s+dnia\s+(\d{1,2}\s+\w+\s+\d{4})\s*r\.\s*(?:[–-]\s*)?(.{0,120})", r)
    if m:
        d = pl_date(m.group(1) + " r.")
        cands = SIDX.get(d, [])
        cited = re.findall(r"[a-ząćęłńóśźż]+", m.group(2).lower().split("(")[0])[:12]
        best = None
        for eli, title, st in cands:
            tail = re.sub(r"^ustawa\s+z\s+dnia\s+\d{1,2}\s+\w+\s+\d{4}\s*r\.\s*[-–]?\s*", "", title)
            tw = re.findall(r"[a-ząćęłńóśźż]+", tail)
            pref = 0                      # words matching in order from the start of the title
            while pref < min(len(tw), len(cited)) and tw[pref] == cited[pref]:
                pref += 1
            bag = sum(1 for w in set(cited[:6]) if len(w) >= 3 and w in tw)
            full = pref == len(tw)        # cited text contains the whole title
            key = (full, pref, bag, -len(tw))
            if best is None or key > best[0]:
                best = (key, eli)
        if best and (best[0][1] >= 2 or (best[0][0] and best[0][1] >= 1) or (len(cands) == 1 and best[0][2] >= 1)):
            return best[1], "dated-statute"
        return None, "dated-statute-unresolved"
    if SKIP_AFTER.match(r):
        return None, "skip-foreign"
    if re.match(r"[A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]+\s+[a-ząćęłńóśźżA-Z]", r) and not r.startswith(("W ", "Na ", "Do ", "Przepis", "Jeżeli", "Minister", "Rada ", "Prezes")):
        return None, "skip-named-act"      # '... pkt 1–5 Prawa zamówień publicznych', '... Karty Nauczyciela'
    if re.match(r"(?:ustawy|ustawą|ustawie)\b", r):
        return None, "skip-ambiguous-ustawa"
    return "SELF", "implicit-self"


def complete(addr_cited, citing):
    """relative citation -> absolute address inside the citing act."""
    first = addr_cited.split("/")[0].split(":")[0]
    if first == "art" or citing.startswith("par:") and first == "par":
        return addr_cited
    parts = citing.split("/")
    # keep the citing prefix down to (but excluding) the level being cited
    order = ["art", "par", "ust", "pkt", "lit"]
    lvl = order.index(first)
    keep = [p for p in parts if order.index(p.split(":")[0]) < lvl]
    if not keep:
        return addr_cited
    return "/".join(keep + [addr_cited])


def main():
    global SIDX
    SIDX = statute_index()
    idx = UnitIndex()
    only = set(sys.argv[sys.argv.index("--acts") + 1:]) if "--acts" in sys.argv else None
    # citing texts: freshest source per act
    texts = collections.defaultdict(dict)
    for f in ["data/units.jsonl", "data/units_pdf.jsonl"]:
        p = ROOT / f
        if not p.exists():
            continue
        src = "pdf" if "pdf" in f else "lex"
        seen_acts = set()
        for l in open(p):
            u = json.loads(l)
            if only and u["eli"] not in only:
                continue
            if src == "pdf" and u["eli"] not in seen_acts:
                texts[u["eli"]] = {}      # pdf replaces lex for this act
                seen_acts.add(u["eli"])
            texts[u["eli"]][u["addr"]] = (u["text"], u["repealed"], src)
    cnt = collections.Counter()
    out = open(ROOT / "data/flags/d2.jsonl", "w")
    graph = open(ROOT / "data/flags/refgraph.jsonl", "w")   # every resolved internal reference, any state (D1b)
    meta = {}
    for f in glob.glob(str(ROOT / "data/cache/eli/list/DU/*.json")):
        for it in json.load(open(f))["items"]:
            meta[it["ELI"]] = (it.get("status"), it["title"].lower())
    for eli, units in texts.items():
        if not eli.startswith("DU/") or not any(a.startswith("art:") for a in units):
            continue        # statutes only (regulations later)
        st_, title = meta.get(eli, (None, ""))
        if not only and (st_ not in LIVE or AMENDING.search(title)):
            cnt["acts-skipped-not-live-or-amending"] += 1
            continue        # in-force base statutes only: amending acts cite the act they amend
        cnt["acts-checked"] += 1
        # '§' inside an act drafted with 'ust.' points at another act named elsewhere in the sentence
        n_par = sum(1 for a in units if "/par:" in a)
        ust_style = n_par < 0.05 * max(1, sum(1 for a in units if "/ust:" in a))
        amending_arts = {a.split("/")[0] for a, (t, _r, _s) in units.items() if AMEND_LEADIN.search(t or "")}
        for addr, (text, rep, src) in units.items():
            if rep or not text or addr == "preambula" or not addr.startswith("art:"):
                continue
            if addr.split("/")[0] in amending_arts or AMEND_OP.search(text):
                cnt["skip-amending-provision"] += 1
                continue                 # 'W ustawie z dnia ... wprowadza się następujące zmiany' / '... otrzymuje brzmienie'

            text = re.sub(r"(\d)\[(\d+[a-z]{0,2})\]", r"\1^\2", text)      # 'art. 104[3]' (Lexifina/ISAP superscript)
            text = re.sub(r"\s+", " ", ISAP_MARKS.sub("", text)).strip()
            consumed = 0
            prev = None          # (end, target act, last absolute address) of the previous citation in this unit
            for m in CITE_START.finditer(text):
                if m.start() < consumed:
                    continue
                if m.start() == 0 and not text.lower().startswith("art"):
                    # unit opens with 'pkt 6, wynosi ...': continues the parent's lead-in ('... art. 89 ust. 1'),
                    # its anchor is not the citing unit
                    cnt["skip-leadin-continuation"] += 1
                    consumed = len(text[:260]) - len(parse_cite(text[:260], with_rest=True)[1])
                    continue
                seg = text[m.start():m.start() + 700]
                addrs, rest = parse_cite(seg, with_rest=True)
                if not addrs:
                    continue
                consumed = m.start() + len(seg) - len(rest)
                explicit = set(parse_cite(seg, expand=False))
                target, why = resolve_external(rest, SIDX)
                cnt[why] += 1
                if target is None:
                    continue
                tgt = eli if target == "SELF" else target
                if target == "SELF" and ust_style and seg.lstrip().startswith(("art", "Art")) and "§" in seg[:len(seg) - len(rest)]:
                    cnt["skip-par-in-ust-act"] += 1
                    continue
                sent = SENT_SPLIT.split(text[:m.start()])[-1]     # same sentence, before this citation
                chained_last = None
                for a in addrs[:40]:
                    ab = complete(a, addr) if target == "SELF" else a
                    if not ab.startswith(("art:", "par:")):
                        continue
                    st, at = idx.lookup(tgt, ab)
                    if a not in explicit and st != "live":
                        cnt["inside-range-not-live"] += 1
                        continue
                    if st != "live" and target == "SELF":
                        # alternative readings before flagging an internal reference
                        if not a.startswith("art:") and prev and prev[0] >= m.start() - len(sent):
                            p_tgt, p_addr = prev[1], prev[2]
                            lvl = a.split(":")[0]
                            keep = [x for x in p_addr.split("/") if ORDER.index(x.split(":")[0]) < ORDER.index(lvl)]
                            st2, _ = idx.lookup(p_tgt, "/".join(keep + [a]))
                            if st2 == "live":
                                cnt["chained-to-previous-cite"] += 1
                                chained_last = (p_tgt, "/".join(keep + [a]))
                                continue
                        after = SENT_SPLIT.split(text[m.start():])[0]
                        if FOREIGN_IN_SENT.search(sent) or FOREIGN_IN_SENT.search(after) or OLD_ACT.search(sent + after):
                            cnt["skip-other-act-in-sentence"] += 1
                            continue
                        if SPENT.search(text):
                            cnt["skip-spent-provision"] += 1
                            continue
                    if target == "SELF" and a in explicit:
                        graph.write(json.dumps({"act": eli, "unit": addr, "target": ab, "state": st}) + "\n")
                    cnt[f"{'D3' if target == 'SELF' else 'D2'}:{st}"] += 1
                    if st in ("repealed", "repealed_gap", "missing", "absent_newer"):
                        out.write(json.dumps({"act": eli, "unit": addr, "src": src, "cite": seg[:len(seg) - len(rest)].strip(),
                                              "context": text[max(0, m.start() - 160):m.start() + 200], "target_act": tgt,
                                              "target": ab, "state": st, "at": at, "kind": "D3" if target == "SELF" else "D2",
                                              "resolved_by": why,
                                              "sec": units.get(f"trans:{addr.split('/')[0][4:]}", ("",))[0]}, ensure_ascii=False) + "\n")
                if addrs:
                    last = addrs[-1] if target != "SELF" else complete(addrs[-1], addr)
                    prev = (consumed, tgt, last) if not chained_last else (consumed,) + chained_last
    out.close()
    graph.close()
    for k, v in sorted(cnt.items()):
        print(f"{k:30s} {v}")


if __name__ == "__main__":
    main()
