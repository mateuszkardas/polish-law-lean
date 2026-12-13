"""D9 pilot: for every D6 finding, look for court judgments (SAOS) that cite the same article of the same act,
then ask SubQ Snap whether the court discusses the very inconsistency the finding describes.

Steps (each cached, rerunnable):
  1. parse D6 headings -> act phrases + article
  2. SAOS search: phrase "art. N" AND act phrase; fetch up to MAX_FETCH judgments
  3. keep judgments where "art. N" stands within ~250 chars of the act phrase; cut passages around it
  4. Snap: does the court discuss the defect? -> results/d9_pilot.jsonl
Snap only points; every hit is read by hand before anything goes to results/d9_findings.md.

Run: uv run --no-project python tools/d9_pilot.py [--no-snap] [--only 146,147]
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import saos

ROOT = Path(__file__).resolve().parent.parent
SRC = sys.argv[sys.argv.index("--src") + 1] if "--src" in sys.argv else "d6"
OUT = ROOT / "results" / ("d9_pilot.jsonl" if SRC == "d6" else f"d9_pilot_{SRC}.jsonl")
HEAD = {"d6": r"^### D6 #(\d+)\. (?:\([^)]*\) )?(.+)$", "d8": r"^### D8 #(\d+)\. (?:\([^)]*\) )?(.+)$",
        "d3": r"^### (\d+)\. (?:\([^)]*\) )?(.+)$", "d5": r"^### (\d+)\. (?:\([^)]*\) )?(.+)$"}
MAX_FETCH = 60

ALIASES = {
    "KPA": ["k.p.a.", "Kodeksu postępowania administracyjnego"], "KC": ["k.c.", "Kodeksu cywilnego"],
    "KK": ["k.k.", "Kodeksu karnego"], "KPK": ["k.p.k."], "KPC": ["k.p.c."], "KPSW": ["k.p.s.w."],
    "KKS": ["k.k.s.", "Kodeksu karnego skarbowego"], "Kodeks wyborczy": ["Kodeksu wyborczego", "Kodeks wyborczy"],
    "PoRD": ["Prawo o ruchu drogowym", "p.r.d."], "Ustawa o VAT": ["o podatku od towarów i usług"],
    "Ustawa o OZE": ["o odnawialnych źródłach energii"],
    "Ustawa o świadczeniach (NFZ)": ["o świadczeniach opieki zdrowotnej finansowanych ze środków publicznych"],
    "Ustawa o PIS": ["o Państwowej Inspekcji Sanitarnej"], "Ustawa o KAS": ["o Krajowej Administracji Skarbowej"],
    "Ustawa o SKW oraz SWW": ["o Służbie Kontrwywiadu Wojskowego"],
    "Ustawa deweloperska (ochrona praw nabywcy, DFG), załącznik (wzór prospektu), przypis 7": None,
    "Specustawa jądrowa": ["obiektów energetyki jądrowej"],
    "Prawo o ustroju sądów powszechnych": ["Prawo o ustroju sądów powszechnych", "u.s.p."],
    "Prawo energetyczne": ["Prawo energetyczne", "p.e."],
    "Kodeks pracy": ["Kodeksu pracy", "k.p."], "Prawo o ruchu drogowym": ["Prawo o ruchu drogowym", "p.r.d."],
    "Prawo bankowe": ["Prawa bankowego", "Prawo bankowe"], "Prawo lotnicze": ["Prawa lotniczego", "Prawo lotnicze"],
    "Prawo wodne": ["Prawa wodnego", "Prawo wodne"], "Kodeks cywilny": ["Kodeksu cywilnego", "k.c."],
    "Kodeks karny": ["Kodeksu karnego", "k.k."], "Ordynacja podatkowa": ["Ordynacji podatkowej", "o.p."],
    "CIT": ["o podatku dochodowym od osób prawnych"], "PIT": ["o podatku dochodowym od osób fizycznych"],
}


def parse_findings():
    rows = []
    md = (ROOT / "results" / f"{SRC}_findings.md").read_text()
    for m in re.finditer(HEAD[SRC], md, re.M):
        n, h = int(m.group(1)), m.group(2)
        a = re.search(r"\bart\.\s*(\d+[a-z]*(?:\d+[a-z]*)?)", h)
        if not a:
            continue
        act = h[:a.start()].strip(" ,:")
        act = re.sub(r"\s*\((?:DU|MP)/[^)]*\)", "", act).strip()
        if act in ALIASES:
            phr = ALIASES[act]
        elif act.startswith("Ustawa o "):
            phr = [act[len("Ustawa "):]]
        elif act.startswith(("Prawo ", "Ustawa - ")):
            phr = [act]
        else:
            phr = None
        if not phr:
            continue
        rows.append({"n": n, "head": h[:600], "act": act, "phrases": phr, "art": a.group(1)})
    return rows


def passages(t, art, phrases, width=1400, limit=3):
    out = []
    art_re = re.compile(r"art\.\s*" + re.escape(art) + r"(?![0-9a-z])", re.I)
    low = t.lower()
    for m in art_re.finditer(t):
        near = low[m.start(): m.start() + 260]
        if any(p.lower() in near for p in phrases):
            s = max(0, m.start() - width // 2)
            if out and s < out[-1][1]:
                continue
            out.append((s, min(len(t), m.start() + width)))
            if len(out) >= limit:
                break
    return [t[a:b] for a, b in out]


def collect(f):
    hits = {}
    for p in f["phrases"]:
        for it in saos.search(all=f'"art. {f["art"]}" "{p}"', max_items=MAX_FETCH):
            hits.setdefault(it["id"], it)
    res = []
    for jid, it in list(hits.items())[:MAX_FETCH]:
        j = saos.get(jid)
        ps = passages(saos.text(j), f["art"], f["phrases"])
        if ps:
            res.append({"id": jid, "label": saos.label(j), "passages": ps})
    return len(hits), res


def main():
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    use_snap = "--no-snap" not in sys.argv
    if use_snap:
        import snap
    done = set()
    if OUT.exists():
        done = {json.loads(l)["n"] for l in OUT.read_text().splitlines() if l.strip()}
    for f in parse_findings():
        if (only and f["n"] not in only) or f["n"] in done:
            continue
        nhits, res = collect(f)
        for r in res:
            if use_snap:
                a = snap.decide({"defect": f["head"], "provision": f"art. {f['art']} ({f['act']})",
                                 "court_passages": r["passages"]}, {
                    "discusses": snap.noul(
                        "Does the court in `court_passages` discuss the specific problem described in `defect` "
                        "(the same provisions and the same inconsistency, wrong reference, gap or contradiction), "
                        "for example by noting it, criticising the wording, or having to resolve it?"),
                    "applies": snap.noul("Does the court in `court_passages` apply or interpret the provision "
                                         "named in `provision` (not merely list it)?")}, note=f"d9 pilot #{f['n']}")
                r["p_discusses"] = round(a["discusses"]["noul"], 3)
                r["p_applies"] = round(a["applies"]["noul"], 3)
        rec = {"n": f["n"], "act": f["act"], "art": f["art"], "saos_hits": nhits, "matched": len(res),
               "judgments": res}
        with OUT.open("a") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        best = max([r.get("p_discusses", 0) for r in res], default=0)
        print(f"#{f['n']} {f['act'][:50]} art. {f['art']}: saos {nhits}, matched {len(res)}, best {best}", flush=True)


if __name__ == "__main__":
    main()
