"""How often do courts themselves say the legislature made a mistake? Cleaned counts for the D9 story.

Raw phrase counts over-count: courts quote a party's complaint ("skarżący podnosi błąd legislacyjny") or deny it
("nie sposób dopatrzyć się błędu legislacyjnego"). For every judgment whose cut passages (data/d9/passages*.jsonl)
contain one of the strict phrases below, Snap reads the windows around the matches and decides whether the court
itself states or accepts a legislative error.

Run:  .venv/bin/python tools/d9_phrase_stats.py snap [workers=6] [shard=0/1]
      .venv/bin/python tools/d9_phrase_stats.py report
Output: results/d9_phrase_snap.jsonl, report printed (and written to results/d9_phrase_stats.md).
"""
import json, re, sys, time, collections
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
DATA, RES = ROOT / "data" / "d9", ROOT / "results"
OUT = RES / "d9_phrase_snap.jsonl"
SOURCES = {"saos": "passages.jsonl", "nsa": "passages_nsa.jsonl", "kio": "passages_kio.jsonl",
           "court": "passages_court.jsonl"}
PHRASES = {
    "blad_legislacyjny": r"błęd\w* legislacyjn\w*|błąd legislacyjn\w*",
    "zapomnial_przeoczyl": r"ustawodawc\w* (?:zapomniał|przeoczył|pominął)\w*|(?:przeoczeni|niedopatrzeni)\w* ustawodawc\w*",
    "niekonsekwencja": r"niekonsekwencj\w* (?:ustawodawc|prawodawc|terminologiczn|legislacyjn)\w*",
    "wadliwa_legislacja": r"(?:wadliw|niechlujn|nieudoln)\w* (?:legislacj|redakcj|technik\w* legislac)\w*",
}
ANY = re.compile("|".join(f"(?:{p})" for p in PHRASES.values()), re.I)


def windows(text, w=450, maxn=3):
    spans = []
    for m in ANY.finditer(text):
        a, b = max(0, m.start() - w), min(len(text), m.end() + w)
        if spans and a <= spans[-1][1]:
            spans[-1][1] = b
        else:
            spans.append([a, b])
    return [text[a:b] for a, b in spans[:maxn]]


def candidates():
    for src, fn in SOURCES.items():
        p = DATA / fn
        if not p.exists():
            continue
        for l in p.read_text().rstrip("\n").split("\n"):
            r = json.loads(l)
            t = "\n[...]\n".join(r["passages"])
            low = t.lower()
            hits = [k for k, pat in PHRASES.items() if re.search(pat, low)]
            if hits:
                yield src, r, hits, windows(t)


def snap_stage(workers=6, shard="0/1"):
    import snap
    done = {json.loads(l)["id"] for l in OUT.read_text().rstrip("\n").split("\n")} if OUT.exists() else set()
    k_, n_ = map(int, shard.split("/"))
    rows = [c for j, c in enumerate(candidates()) if c[1]["id"] not in done and j % n_ == k_]
    print(len(rows), "to judge", flush=True)
    Q = {
        "court_says": snap.noul(
            "In `excerpts` from a Polish court judgment, does the court itself (in its own reasoning, possibly "
            "agreeing with doctrine or an earlier judgment) state or accept that the legislature made an error, "
            "oversight or inconsistency in a statute? Answer no if the phrase only reports what a party or the "
            "authority argued and the court does not adopt it, or if the court denies that there is an error."),
        "who": snap.choice("Whose statement is the phrase about a legislative error in `excerpts`?", {
            "court": "the court's own reasoning (including doctrine or case law the court adopts)",
            "party": "a party, the complainant or the authority, reported by the court",
            "denied": "the court says there is no legislative error",
            "other": "something else or unclear"}),
    }

    def one(c):
        src, r, hits, ws = c
        st = {"court": r["label"], "excerpts": ws}
        err = ""
        for k in range(4):
            try:
                a = snap.decide(st, Q, note=f"d9 phrase {r['id']}")
                return {"id": r["id"], "src": src, "label": r["label"], "date": r.get("date"), "hits": hits,
                        "court_says": round(a["court_says"]["noul"], 4), "who": a["who"]["choice"]}
            except Exception as e:
                err = str(e)[:200]
                time.sleep(10 * (k + 1))
        return {"id": r["id"], "error": err}

    with ThreadPoolExecutor(workers) as ex, OUT.open("a") as fh:
        for k, res in enumerate(ex.map(one, rows)):
            fh.write(json.dumps(res, ensure_ascii=False) + "\n")
            fh.flush()
            if k % 200 == 0:
                print(time.strftime("%H:%M:%S"), k, flush=True)


def docket(label):
    m = re.search(r",\s*(.+)$", label or "")
    return (m.group(1) if m else label).strip()


BOILER = re.compile(r"niedorzeczn|prymat|odst(?:ępstw|ąpieni)\w* od (?:reguły|wykładni|zasady)|rażąco niesprawiedliw", re.I)
PAY = re.compile(r"wynagr\w* sędzi|sędziowski\w* wynagr|kwot\w* bazow\w*.{0,200}sędzi", re.I | re.S)


def flags():
    """Per judgment: boilerplate-only (the phrase occurs only inside the textbook formula on when to depart from
    literal interpretation) and judges' pay series (2021-2022 salary-freeze suits, a constitutional dispute)."""
    out = {}
    for src, r, hits, ws in candidates():
        t = "\n".join(r["passages"])
        ms = list(ANY.finditer(t))
        boiler = all(BOILER.search(t[max(0, m.start() - 300):m.start()]) for m in ms)
        out[r["id"]] = {"boiler": boiler, "pay": bool(PAY.search(t))}
    return out


def report():
    rows = [json.loads(l) for l in OUT.read_text().rstrip("\n").split("\n")]
    rows = [r for r in rows if "error" not in r]
    fl = flags()
    for r in rows:
        r.update(fl.get(r["id"], {"boiler": False, "pay": False}))
    lines = ["# D9: ile razy sąd sam pisze o błędzie ustawodawcy (oczyszczone liczby)", "",
             "Źródło: wycięte fragmenty orzeczeń (data/d9/passages*.jsonl), nie pełne teksty, więc to dolna granica w zbiorze.",
             "Snap rozstrzyga, czy zdanie jest głosem sądu (`court_says` ≥ 0,5 i `who` = court), cytatem strony czy zaprzeczeniem.",
             "Liczone orzeczenia, deduplikacja po sygnaturze w obrębie źródła.", ""]
    for src in SOURCES:
        rs = [r for r in rows if r["src"] == src]
        if not rs:
            continue
        own0 = [r for r in rs if r["court_says"] >= 0.5 and r["who"] == "court"]
        nb, npay = sum(r["boiler"] for r in own0), sum(r["pay"] and not r["boiler"] for r in own0)
        own = [r for r in own0 if not r["boiler"] and not r["pay"]]
        who = collections.Counter(r["who"] for r in rs)
        lines.append(f"## {src}: {len(rs)} orzeczeń z frazą, sąd sam stwierdza błąd: {len(own)} "
                     f"(sygnatur: {len({docket(r['label']) for r in own})}; odjęte: formułka o wykładni {nb}, "
                     f"seria spraw o wynagrodzenia sędziów {npay})")
        lines.append(f"- kto mówi: {dict(who)}")
        for ph in PHRASES:
            a = sum(ph in r["hits"] for r in rs)
            b = sum(ph in r["hits"] for r in own)
            lines.append(f"- {ph}: z frazą {a}, głos sądu {b}")
        yr = collections.Counter((r.get("date") or "")[:4] for r in own)
        lines.append("- głos sądu wg roku: " + ", ".join(f"{y}: {n}" for y, n in sorted(yr.items()) if y))
        lines.append("")
    lines += ["## Uwagi", "",
              "- Kontrola ręczna 13.12: z 6 losowych pozytywów NSA/WSA 5 trafnych (1 to formułka o wykładni, której filtr nie złapał);",
              "  z 4 losowych negatywów z „błędem legislacyjnym” wszystkie trafnie odrzucone (cytat strony, zaprzeczenie, wzmianka o usuniętym błędzie).",
              "- Surowa fraza „błąd legislacyjny” w NSA/WSA: 1409 orzeczeń, z czego głos sądu tylko ok. 180. Reszta to strony, organy i zaprzeczenia.",
              "- Seria SAOS 2024–2025 (ok. 150 orzeczeń sądów pracy) to sprawy sędziów o wynagrodzenia (ustawy okołobudżetowe 2021–2022):",
              "  spór konstytucyjny, nie błąd redakcyjny; odjęta. Temat politycznie wrażliwy, poza narracją.",
              "- „Głos sądu” nie znaczy „wada nadal istnieje”: ponad 1/3 wad opisanych przez NSA/WSA ustawodawca już usunął (d9_findings.md, partia 5).",
              "- NSA/WSA tylko do początku 2025 r. (zbiór JuDDGES); SAOS bez sądów administracyjnych."]
    txt = "\n".join(lines)
    (RES / "d9_phrase_stats.md").write_text(txt + "\n")
    print(txt)


if __name__ == "__main__":
    st = sys.argv[1]
    kw = dict(a.split("=", 1) for a in sys.argv[2:])
    kw = {k: (int(v) if k == "workers" else v) for k, v in kw.items()}
    {"snap": snap_stage, "report": report}[st](**kw)
