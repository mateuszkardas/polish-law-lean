"""M1: ISAP metadata ("Podstawa prawna z art.") vs the regulation's own preamble ("Na podstawie ...").

For each regulation given (default: every in-force regulation whose D1 row is suspicious: basis unit
missing, unparsable citation, or low Jev P(auth) in data/flags/d1c_jev.jsonl), read page 1 of its PDF,
extract the preamble, split it per statute ("art. ... ustawy z dnia D M Y r."), parse both sides with
plcite and compare the address sets for the same statute (matched by the statute's date).

Output: data/flags/m1.jsonl with verdict
  match          same provisions
  isap_differs   ISAP cites something the preamble does not (and/or misses something it does)
  no_preamble    could not read the preamble (scan, odd layout)

  python tools/m1_preamble.py [--all] [--fetch]
"""
import json, re, sys, glob
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402
from d1_transitional import pl_date, statute_key  # noqa: E402

LIVE = {"obowiązujący", "akt posiada tekst jednolity"}


def preamble(eli, fetch):
    pub, y, pos = eli.split("/")
    fs = sorted((ROOT / "data/cache/pdf").glob(f"{pub}-{y}-{pos}-*.pdf"))
    if not fs and fetch:
        import pdf_fetch
        pdf_fetch.fetch_pdf(eli)
        fs = sorted((ROOT / "data/cache/pdf").glob(f"{pub}-{y}-{pos}-*.pdf"))
    if not fs:
        return None
    import pymupdf
    try:
        doc = pymupdf.open(str(fs[0]))
    except Exception:                          # truncated/corrupt cached PDF
        print('bad pdf', fs[0], file=sys.stderr)
        return None
    t = " ".join(doc[i].get_text() for i in range(min(2, doc.page_count)))
    t = re.sub(r"-\s*\n\s*(?=[a-ząćęłńóśźż])", "", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(\d)\s*\[(\d+[a-z]*)\]", r"\1^\2", t)          # 'art. 77 [3]' -> 77^3
    m = re.search(r"Na podstawie (.*?)(?:zarządza się|postanawia się|zarządza, co następuje|ustala się|określa się, co następuje)", t)
    return m.group(1) if m else None


BAD_DATES = []


def split_preamble(p):
    """-> list of (statute date, citation string)"""
    out = []
    for m in re.finditer(r"((?:art\.|§)\s.*?)\s+(?:ustawy|Kodeksu \w+|ustawy –)\s*z\s+dnia\s+(\d{1,2}\s+\w+\s+\d{4}\s*r\.)", p):
        cite = m.group(1)
        cite = re.split(r"\)\s*(?:oraz|i|,)\s*(?=art\.)", cite)[-1]   # drop the tail of the previous statute's '(Dz. U. ...)'
        try:
            d = pl_date(m.group(2))
        except ValueError:                       # impossible date in the preamble, e.g. '31 listopada'
            BAD_DATES.append(m.group(2))
            d = None
        out.append((d, cite.strip(" ,;")))
    return out


def main():
    fetch = "--fetch" in sys.argv
    regs = {}
    for l in open(ROOT / "data/flags/d1.jsonl"):
        r = json.loads(l)
        regs.setdefault(r["reg"], []).append(r)
    suspicious = set()
    if "--all" in sys.argv:
        suspicious = set(regs)
    else:
        for reg, rows in regs.items():
            for r in rows:
                if r["verdict"] in ("basis_unit_missing", "basis_unit_dropped") or (r["verdict"] == "unverifiable" and r.get("detail") == "citation not parsed"):
                    suspicious.add(reg)
        p = ROOT / "data/flags/d1c_jev.jsonl"
        if p.exists():
            for l in open(p):
                j = json.loads(l)
                if j.get("p_auth") is not None and j["p_auth"] < 0.3:
                    suspicious.add(j["reg"])
    out = open(ROOT / "data/flags/m1.jsonl", "w")
    stats = {}
    for reg in sorted(suspicious):
        pre = preamble(reg, fetch)
        rows = regs[reg]
        rec = {"reg": reg, "reg_title": rows[0]["reg_title"], "isap": [(r["basis"], r["cite"]) for r in rows], "preamble": pre}
        if not pre:
            rec["verdict"] = "no_preamble"
        else:
            nb = len(BAD_DATES)
            parts = split_preamble(pre)
            if len(BAD_DATES) > nb:
                rec["bad_date"] = BAD_DATES[nb:]
            diffs = []
            for r in rows:
                if not r.get("cite"):
                    continue
                bdate = statute_key(r.get("basis_title") or "")[0]
                pcites = [c for d, c in parts if d == bdate]
                if not pcites:
                    diffs.append({"basis": r["basis"], "isap": r["cite"], "preamble": None, "why": "statute not found in preamble"})
                    continue
                pa = set(a for c in pcites for a in parse_cite(c))
                ia = set(parse_cite(r["cite"]))
                # ISAP may be LESS specific than the preamble (cites 'art. 11b' for 'art. 11b ust. 4'): not an error
                covered = lambda a: a in pa or any(x.startswith(a + "/") for x in pa) or any(a.startswith(x + "/") for x in pa)
                if not ia or not all(covered(a) for a in ia):
                    diffs.append({"basis": r["basis"], "isap": r["cite"], "preamble": " | ".join(pcites), "isap_only": sorted(ia - pa)[:10]})
            rec["diffs"] = diffs
            rec["verdict"] = "isap_differs" if diffs else "match"
        stats[rec["verdict"]] = stats.get(rec["verdict"], 0) + 1
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("M1:", stats)


if __name__ == "__main__":
    main()
