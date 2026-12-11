"""Collect D6 wave-5 answers (results/d6_bundles/NNN.json) into one ranked list for reading.

Each indication: eli, type, units, quotes, why, confidence. Quote check (idea taken from Nomystria's S003, which
checks every quote against the statute text): every quote is searched in the act's text after whitespace /
hyphenation normalisation; 'quotes_ok' = share found. An indication whose quotes are not in the text is most
likely a model artefact and goes to the end. Output: results/d6_wave5.jsonl and results/d6_wave5_top.md.

  .venv/bin/python tools/d6_bundle_collect.py [--top 120] [--nomystria /path/to/clone]
"""
import csv, glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TXT = ROOT / "data/cache/d6text"


def norm(s):
    s = re.sub(r"(\w)-\s+(\w)", r"\1\2", s or "")
    s = s.replace("„", '"').replace("”", '"').replace("’", "'").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def parse(content):
    m = re.search(r"\[.*\]", content or "", re.S)
    if not m:
        return []
    try:
        return json.loads(m.group(0))
    except ValueError:
        out = []      # salvage complete objects from a truncated array
        for o in re.finditer(r"\{[^{}]*\}", m.group(0)):
            try:
                out.append(json.loads(o.group(0)))
            except ValueError:
                pass
        return out


SUP = str.maketrans({"¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁰": "0"})


def art_of(s):
    m = re.search(r"art\.?\s*:?\s*(\d+[a-z]*)", (s or "").translate(SUP).replace("^", ""), re.I)
    return m.group(1).lower() if m else None


def known_sets(nomystria):
    """(eli, article) already flagged by our D2/D3 detector or present in Nomystria's lists (any verdict)."""
    ours = set()
    for l in open(ROOT / "data/flags/d2.jsonl"):
        r = json.loads(l)
        ours.add((r["act"], art_of(r["unit"].replace("art:", "art. "))))
    theirs = set()
    if nomystria:
        m = json.load(open(Path(nomystria) / "lean/wyniki/martwe-odeslania.json"))
        for p in m["pewne"] + m["watpliwe"]:
            theirs.add((p["zrodlo"]["akt"], art_of(p["zrodlo"]["adres"])))
    return ours, theirs


def main():
    nom = sys.argv[sys.argv.index("--nomystria") + 1] if "--nomystria" in sys.argv else None
    ours, theirs = known_sets(nom)
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 120
    meta = {r["eli"]: r["tytul"] for r in csv.DictReader(open(ROOT / "data/flags/statutes_meta.csv"))}
    texts, items = {}, []
    for f in sorted(glob.glob(str(ROOT / "results/d6_bundles/[0-9][0-9][0-9].json"))):
        rec = json.load(open(f))
        for it in parse(rec["content"]):
            eli = (it.get("eli") or "").strip()
            if eli not in texts:
                p = TXT / (eli.replace("/", "-") + ".txt")
                texts[eli] = norm(p.read_text()) if p.exists() else None
            t = texts[eli]
            qs = [q for q in it.get("quotes") or [] if q and len(q) > 3]
            found = sum(1 for q in qs if t and norm(q)[:120] in t)
            arts = {(eli, art_of(u)) for u in it.get("units") or []}
            items.append({**it, "eli": eli, "known_ours": bool(arts & ours), "known_nomystria": bool(arts & theirs), "bundle": rec["bundle"], "eli_in_bundle": eli in rec["elis"],
                          "quotes_ok": round(found / len(qs), 2) if qs else 0.0, "n_quotes": len(qs)})
    items.sort(key=lambda x: (-(x["quotes_ok"] >= 0.99), x["known_ours"] or x["known_nomystria"],
                              -float(x.get("confidence") or 0)))
    with open(ROOT / "results/d6_wave5.jsonl", "w") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    lines = ["# D6 fala 5: wskazania Savanta (do czytania)", "",
             f"Paczek: {len(glob.glob(str(ROOT / 'results/d6_bundles/[0-9][0-9][0-9].json')))}, wskazań: {len(items)}, "
             f"z cytatami w tekście: {sum(1 for i in items if i['quotes_ok'] >= 0.99)}. Kolejność: cytaty potwierdzone, "
             "potem pewność modelu. Każda pozycja to kandydat do przeczytania.", "",
             "| # | Ustawa | Typ | Jednostki | Pewność | Cytaty | Znane | Dlaczego |", "|---|---|---|---|---|---|---|---|"]
    for n, it in enumerate(items[:top], 1):
        lines.append(f"| {n} | {it['eli']} {meta.get(it['eli'], '')[:50]} | {it.get('type')} | "
                     f"{'; '.join(it.get('units') or [])[:80]} | {it.get('confidence')} | {it['quotes_ok']} | "
                     f"{'my' if it['known_ours'] else ''}{' N' if it['known_nomystria'] else ''} | "
                     f"{(it.get('why') or '').replace('|', '/')[:300]} |")
    (ROOT / "results/d6_wave5_top.md").write_text("\n".join(lines) + "\n")
    print(len(items), "indications;", sum(1 for i in items if i["quotes_ok"] >= 0.99), "with all quotes found;",
          sum(1 for i in items if not i["eli_in_bundle"]), "with an ELI not in the bundle;",
          sum(1 for i in items if i["known_ours"] or i["known_nomystria"]), "in an article already flagged (ours/Nomystria)")


if __name__ == "__main__":
    main()
