"""D7: transitional rules that keep old regulations alive ("zachowują moc") and what happened next.

For every statute S published since 2001 whose original PDF is cached (data/cache/pdf_orig, fetched by
tools/fetch_orig_list.py), find sentences like

    "Dotychczasowe przepisy wykonawcze wydane na podstawie art. 41 ust. 6 ustawy zmienianej w art. 2 zachowują moc
     do dnia wejścia w życie nowych przepisów wykonawczych wydanych na podstawie art. 41 ust. 6 ustawy zmienianej
     w art. 2, w brzmieniu nadanym niniejszą ustawą, jednak nie dłużej niż przez 36 miesięcy od dnia wejścia
     w życie niniejszej ustawy."

and resolve: the statute whose regulations are kept (via "W ustawie z dnia ..." / "Traci moc ustawa z dnia ..."),
the cited units, the units the NEW regulations must be issued on, and the outer deadline (d1_transitional.deadline).

Then, from ELI metadata (in-force list + data/cache/eli_extra), classify each rule:
  gap        deadline passed, a new-basis unit is live in the current text, and no live regulation cites it
             (the D5 #2/#4/#5/#7 pattern)
  zombie     deadline passed, the new basis is live, live regulations cite it but all were signed before S
             (the old ones: ISAP still shows them in force although the rule ended them, or the new one is
             indexed elsewhere)
  indefinite no outer deadline, nothing signed on the new basis since S, and S is older than 3 years (D5 #12)
  ok / pending / basis_gone / unresolved  (pending = deadline in the future; basis_gone = new unit repealed)

Every non-ok row is a candidate to read; ISAP metadata errors (wrong basis) are common (see results/d5_findings.md).

  python tools/d7_preserved.py      -> data/flags/d7.jsonl, results/d7_worklist.md
"""
import collections, datetime, glob, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402
from d1_transitional import SENT_RE, deadline, pl_date, statute_key, amended_articles  # noqa: E402
from d5_unimplemented import is_live  # noqa: E402
from d5_titlematch import stems  # noqa: E402

TODAY = datetime.date.today()
TXT = ROOT / "data/cache/pdftext_orig"


def text_of(eli):
    f = ROOT / "data/cache/pdf_orig" / (eli.replace("/", "-") + "-O.pdf")
    if not f.exists():
        return None
    c = TXT / (f.stem + ".txt")
    if c.exists():
        return c.read_text()
    import pymupdf
    try:
        t = "\n".join(p.get_text() for p in pymupdf.open(str(f)))
    except Exception:
        return None
    t = re.sub(r"Dziennik Ustaw\s*–\s*\d+\s*–\s*Poz\.\s*\d+", " ", t)
    t = re.sub(r"-\n(?=[a-ząćęłńóśźż])", "", t)
    t = re.sub(r"\s+", " ", t)
    c.parent.mkdir(parents=True, exist_ok=True)
    c.write_text(t)
    return t


def meta(eli):
    for b in ("eli/act", "eli_extra"):
        p = ROOT / "data/cache" / b / (eli + ".json")
        if p.exists():
            return json.loads(p.read_text())
    return None


def rule_amended(S, sd, art_no):
    """Amending acts of S that touch S's art. art_no (e.g. a later act extending the transitional deadline:
    DU/2026/900 art. 5 moved DU/2023/1681 art. 47 from 36 to 60 months). Fetches their originals if needed."""
    import pdf_fetch as pf
    mdate = re.search(r"z dnia (\d{1,2} \w+ \d{4}) r\.", sd.get("title", ""))
    if not mdate or not art_no:
        return []
    refs = [x.get("id") for x in (sd.get("references") or {}).get("Akty zmieniające", [])]
    hits = []
    for A in refs:
        if not A:
            continue
        if text_of(A) is None:
            pf.fetch_pdf(A, original=True)
        t = text_of(A) or ""
        for m in re.finditer(r"W\s+ustawie\s+z\s+dnia\s+" + re.escape(mdate.group(1)), t):
            win = t[m.end():m.end() + 1500]
            cut = re.search(r"Art\.\s*\d+[a-z]*\.\s+(?:W\s+ustawie|Ustawa\s+wchodzi)", win)
            win = win[:cut.start()] if cut else win
            if re.search(r"(?<![0-9a-z])art\.\s*" + re.escape(art_no) + r"(?![0-9a-z])", win):
                hits.append(A)
                break
    return hits


def preamble_cites(reg, unit):
    """Does regulation reg's own preamble ("Na podstawie art. ...") cite unit (art:N/ust:M)? ISAP often lacks or
    garbles the basis (drogi publiczne 13l ust. 2 -> DU/2021/1029 has none indexed)."""
    import pdf_fetch as pf
    if text_of(reg) is None:
        pf.fetch_pdf(reg, original=True)
    t = text_of(reg) or ""
    m = re.search(r"Na\s+podstawie\s+(.{0,600}?)(?:zarządza\s+się|postanawia\s+się|ogłasza\s+się)", t[:6000])
    if not m:
        return False
    art = unit.split("/")[0].split(":")[1]
    ust = unit.split("/")[1].split(":")[1] if "/ust:" in unit else None
    pat = r"art\.\s*" + re.escape(art) + r"(?![0-9a-z])" + (r"\s+ust\.\s*(?:[0-9a-z]+\s*(?:i|,|–|-)\s*)*" + re.escape(ust) + r"(?![0-9a-z])" if ust else "")
    return bool(re.search(pat, norm_cite(m.group(1))))


def norm_cite(s):
    # ELI writes 'art. 129 h ust. 5'; join a lone letter to its number (not the conjunctions i/w/z)
    return re.sub(r"(\d) ([a-hj-vx-y])(?=[ ,;.]|$)", r"\1\2", s or "")


def related(a, b):
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


def main():
    # statute index: signing date -> [(ELI, title)]
    by_date = collections.defaultdict(list)
    sources = []
    for f in glob.glob(str(ROOT / "data/cache/eli/list/DU/*.json")):
        d = json.load(open(f))
        for it in (d.get("items", d) if isinstance(d, dict) else d):
            if it.get("type") != "Ustawa":
                continue
            k = statute_key(it.get("title"))
            if k[0]:
                by_date[k[0]].append((it["ELI"], it.get("title", "")))
            if int(it["ELI"].split("/")[1]) >= 2001:
                sources.append(it["ELI"])

    def resolve(key):
        """(date, first words) -> statute ELI"""
        cands = by_date.get(key[0], [])
        if len(cands) == 1:
            return cands[0][0]
        for eli, title in cands:
            if statute_key(title)[1][:2] == key[1][:2]:
                return eli
        return None

    # regulations by (basis statute, unit): live ones with their signing date
    regs = collections.defaultdict(list)
    regs_by_act = collections.defaultdict(list)   # statute -> live regulations (any unit): (ELI, signed, title stems)
    for f in glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json")) + glob.glob(str(ROOT / "data/cache/eli_extra/DU/*/*.json")):
        d = json.load(open(f))
        if d.get("type") != "Rozporządzenie" or not is_live(d):
            continue
        for bid in {b["id"] for b in d.get("references", {}).get("Podstawa prawna", [])
                    + d.get("references", {}).get("Podstawa prawna z art.", [])}:
            regs_by_act[bid].append((d["ELI"], d.get("announcementDate") or "", stems(d.get("title", ""))))
        for b in d.get("references", {}).get("Podstawa prawna z art.", []):
            for a in parse_cite(norm_cite(b.get("art"))):
                regs[b["id"]].append((a, d["ELI"], d.get("announcementDate") or ""))

    # live units of current statute texts
    units = collections.defaultdict(dict)
    utext = collections.defaultdict(dict)
    for l in open(ROOT / "data/units_pdf.jsonl"):
        u = json.loads(l)
        units[u["eli"]][u["addr"]] = (u["repealed"], u.get("mark"))
        utext[u["eli"]][u["addr"]] = u["text"] or ""

    def deleg_text(eli, addr):
        """text of the unit and its sub-units if any of them delegates a regulation, else ''"""
        parts = [t for a, t in utext.get(eli, {}).items() if a == addr or a.startswith(addr + "/")]
        joined = " ".join(parts)
        return joined if re.search(r"w\s+drodze\s+rozporządze", joined) else ""

    def unit_state(eli, addr):
        us = units.get(eli)
        if not us:
            return "no_text"
        if addr in us:
            rep, mark = us[addr]
            return "repealed" if rep else ("future" if mark == "future" else "live")
        art = addr.split("/")[0]
        if art in us:
            return "repealed" if us[art][0] else "missing_sub"
        return "missing"

    out = open(ROOT / "data/flags/d7.jsonl", "w")
    n = collections.Counter()
    for si, S in enumerate(sorted(set(sources))):
        t = text_of(S)
        if not t:
            n["no_pdf"] += 1
            continue
        sd = meta(S) or {}
        s_sign = sd.get("announcementDate") or ""
        entry = datetime.date.fromisoformat(sd["entryIntoForce"]) if sd.get("entryIntoForce") else None
        arts = amended_articles(t)
        repealing = {m.group(1): pl_date(m.group(2)) for m in
                     re.finditer(r"Art\.\s*(\d+[a-z]?)\.\s*Trac[ią]\s+moc\s+ustawa\s+z\s+dnia\s+(\d{1,2}\s+\w+\s+\d{4}\s*r\.)", t)}
        n["sources"] += 1
        for m in SENT_RE.finditer(t):
            sent = m.group(0).strip()
            if not re.search(r"zachowuj[ąe]\s+moc", sent):
                continue
            n["rules"] += 1
            which = (m.group("which") or "").strip()
            target = None
            if mw := re.search(r"w\s+art\.\s*(\d+[a-z]?)", which):
                k = arts.get(mw.group(1))
                if k:
                    target = resolve(k)
                elif mw.group(1) in repealing:
                    target = resolve((repealing[mw.group(1)], ()))
            elif which.startswith("z dnia"):
                target = resolve((pl_date(which), tuple(re.findall(r"[a-ząćęłńóśźż]{3,}", which.lower())[2:5])))
            elif not which and (mu := re.match(r"\s*(?:uchylanej|uchylonej)\s+w\s+art\.\s*(\d+[a-z]?)", m.group("tail"))):
                if mu.group(1) in repealing:
                    target = resolve((repealing[mu.group(1)], ()))
            elif not which and len(arts) == 1:
                target = resolve(next(iter(arts.values())))
            if not target:
                n["unresolved"] += 1
                continue
            cited = [a for a in parse_cite(m.group("cite")) if a.startswith(("art:", "par:"))]
            tail = m.group("tail")
            kind, last = deadline(tail, entry)
            # units the NEW regulations must be issued on
            new_target, new_units = target, cited
            mn = re.search(r"przepisów\s+wykonawczych\s+wydanych\s+na\s+podstawie\s+(art\.[^;]*?)\s+(ustawy|niniejszej\s+ustawy)", tail)
            if mn:
                nu = [a for a in parse_cite(mn.group(1)) if a.startswith(("art:", "par:"))]
                if nu:
                    new_units = nu
                    if mn.group(2).startswith("niniejszej"):
                        new_target = S
            if not new_units:
                n["unresolved"] += 1
                continue
            tm = meta(new_target) if new_target != S else sd
            target_live = bool(tm) and is_live(tm)
            for u in new_units:   # one row per new-basis unit: a rule often lists several, renewed one by one
                state = unit_state(new_target, u)
                hits = [(r, sign) for (a, r, sign) in regs.get(new_target, []) if related(a, u)]
                new_regs = sorted({r for r, sign in hits if sign >= s_sign})
                old_regs = sorted({r for r, sign in hits if sign < s_sign})
                passed = last is not None and last < TODAY
                dtext = deleg_text(new_target, u) if state == "live" else ""
                best = (0.0, "")
                if dtext:
                    want = stems(re.split(r"w\s+drodze\s+rozporządzenia[,:]?", dtext, 1)[-1][:600])
                    for r, sign, ts in regs_by_act.get(new_target, []):
                        if sign >= s_sign and want and ts:
                            sc = len(want & ts) / len(ts)
                            best = max(best, (round(sc, 2), r))
                if not target_live:
                    cls = "target_dead"
                elif state in ("repealed", "missing", "missing_sub"):
                    cls = "basis_gone"
                elif state != "live":
                    cls = "unresolved"
                elif not dtext:
                    cls = "not_delegation"
                elif re.search(r"\bmoże\b|^\s*(?:Jeżeli|W\s+przypadku|W\s+razie)\b",
                               re.split(r"w\s+drodze\s+rozporządze", dtext, 1)[0]):
                    cls = "optional"   # "może określić" or conditional: no duty to issue
                elif new_regs:
                    cls = "ok"
                elif kind == "indefinite":
                    cls = "indefinite" if entry and (TODAY - entry).days > 3 * 365 else "pending"
                elif not passed:
                    cls = "pending"
                elif old_regs:
                    cls = "zombie"
                else:
                    cls = "gap"
                if cls in ("gap", "zombie") and dtext:
                    want = stems(re.split(r"w\s+drodze\s+rozporządzenia[,:]?", dtext, 1)[-1][:600])
                    top = sorted(((len(want & ts) / len(ts), r) for r, sign, ts in regs_by_act.get(new_target, [])
                                  if sign >= s_sign and want and ts), reverse=True)[:3]
                    if any(sc >= 0.3 and preamble_cites(r, u) for sc, r in top):
                        cls = "ok_preamble"   # implemented; ISAP basis missing or wrong
                amended_by, rule_art = [], None
                if cls in ("gap", "zombie", "indefinite"):
                    zpos = m.start() + max(0, m.group(0).find("zachowuj"))   # SENT_RE may start a sentence early
                    ra = re.findall(r"Art\.\s*(\d+[a-z]*)\.\s", t[:zpos])
                    rule_art = ra[-1] if ra else None
                    amended_by = rule_amended(S, sd, rule_art)
                    if amended_by:
                        cls += "?amended"   # the rule itself was later changed (deadline extended?): read before claiming
                n[cls] += 1
                out.write(json.dumps({"src": S, "src_title": sd.get("title", "")[:200],
                                      "src_entry": str(entry) if entry else None, "target": target, "cited": cited,
                                      "new_target": new_target, "unit": u, "unit_state": state, "kind": kind,
                                      "last_day": str(last) if last else None, "class": cls, "new_regs": new_regs[:8],
                                      "old_regs": old_regs[:8], "best_title": best,
                                      "rule_art": rule_art, "rule_amended_by": amended_by,
                                      "deleg": dtext[:500], "quote": sent[:1200]}, ensure_ascii=False) + "\n")
        if si % 500 == 0:
            print(si, dict(n), flush=True)
    out.close()
    print(dict(n))
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d7.jsonl")]
    # a later transitional rule for the same unit, in force before the earlier deadline, re-preserves the old
    # regulations (OZE art. 152: DU/2021/1873 until 2024-10-30, then DU/2023/1762 from 2023): the earlier is moot
    by_unit = collections.defaultdict(list)
    for r in rows:
        by_unit[(r["new_target"], r["unit"])].append(r)
    for grp in by_unit.values():
        for r in grp:
            if r["class"] in ("gap", "zombie", "indefinite") and r.get("last_day") and r.get("src_entry"):
                later = [o for o in grp if o is not r and (o.get("src_entry") or "") > r["src_entry"]
                         and (o.get("src_entry") or "9999") <= r["last_day"]]
                if later:
                    r["class"] += "?superseded"
                    r["superseded_by"] = sorted(o["src"] for o in later)
    with open(ROOT / "data/flags/d7.jsonl", "w") as fo:
        for r in rows:
            fo.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(collections.Counter(r["class"] for r in rows))
    with open(ROOT / "results/d7_worklist.md", "w") as f:
        f.write("# D7: przepisy wykonawcze utrzymane w mocy przepisem przejściowym (kandydaci)\n\n"
                "Generowane przez `tools/d7_preserved.py`. To kandydaci do przeczytania, nie ustalenia.\n\n")
        for cls in ("gap", "zombie", "indefinite", "gap?amended", "zombie?amended", "indefinite?amended",
                    "gap?superseded", "zombie?superseded"):
            sel = [r for r in rows if r["class"] == cls]
            f.write(f"## {cls} ({len(sel)})\n\n")
            for r in sorted(sel, key=lambda r: (r["target"], r["src"])):
                f.write(f"- **{r['new_target']} {r['unit']}** ← {r['src']} (w życie {r['src_entry']}, "
                        f"{r['kind']} {r['last_day']}); stare: {', '.join(r['old_regs']) or '—'}; "
                        f"tytuł po: {r['best_title']}; art. {r.get('rule_art')} zmieniany: {', '.join(r.get('rule_amended_by') or []) or '—'}\n  > upoważnienie: {r['deleg'][:300]}\n"
                        f"  > {r['quote'][:400]}\n")
            f.write("\n")


if __name__ == "__main__":
    main()
