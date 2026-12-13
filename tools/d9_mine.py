"""D9: statutory defects that courts point out in their judgments (SAOS corpus).

Stages (each cached and resumable; run one at a time):
  harvest  SAOS full-text search for legislative-defect phrases -> data/d9/ids.json
  fetch    download every judgment (0.5 s apart)               -> data/cache/saos/j/<id>.json
  cut      passages around the trigger phrases                  -> data/d9/passages.jsonl
  snap     SubQ Snap triage of each judgment's passages         -> results/d9_snap.jsonl
  extract  SubQ Savant reads the top passages in packs, returns the provision and the defect -> results/d9_claims.jsonl
Snap and Savant only point; a claim becomes a finding only after the judgment and the current provision are read.

Run: uv run --no-project python tools/d9_mine.py <stage> [args]
"""
import os, json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import saos

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "d9"
RES = ROOT / "results"
TAG = os.environ.get("D9_TAG", "")  # e.g. "_nsa": separate passages/snap/claims files per source

# SAOS stems Polish words, so one form per phrase is enough (checked 2026-12-12: same totals for all cases).
PHRASES = ["błąd legislacyjny", "omyłka ustawodawcy", "omyłka prawodawcy", "niedopatrzenie ustawodawcy",
           "niekonsekwencja ustawodawcy", "wadliwa redakcja", "luka w prawie", "luka prawna", "błąd ustawodawcy",
           "niespójność przepisów", "sprzeczność przepisów", "nieprecyzyjne sformułowanie",
           "niefortunne sformułowanie", "ustawodawca zapomniał", "przeoczenie ustawodawcy", "błędne odesłanie",
           "wadliwe odesłanie", "błąd redakcyjny", "niechlujstwo legislacyjne", "racjonalnego ustawodawcy",
           "niekonsekwencja terminologiczna", "wadliwość legislacyjna", "usterka legislacyjna",
           "nieprawidłowe odesłanie", "ustawodawca pominął", "ustawodawca przeoczył", "lapsus",
           "niezręczność legislacyjna", "błąd w odesłaniu", "nieaktualne odesłanie", "luka konstrukcyjna"]

# second harvest (2026-12-12 evening): phrases closest to our D6 profile (stale references, unadjusted provisions)
PHRASES2 = ["ustawodawca nie dostosował", "nie dokonał odpowiedniej zmiany", "odesłanie do nieistniejącego",
            "nieistniejący przepis", "odsyła do uchylonego", "pominięcie ustawodawcy", "ewidentny błąd",
            "niedoskonałość legislacyjna", "niedoskonałość przepisów", "wadliwie sformułowany", "niejasność przepisów",
            "kolizja przepisów", "antynomia", "odesłanie kaskadowe"]

# third set: courts signalling defects to the legislature (TK and SN "postanowienia sygnalizacyjne")
PHRASES3 = ["postanowienie sygnalizacyjne", "sygnalizacja", "uchybienia i luki w prawie",
            "potrzebę podjęcia inicjatywy ustawodawczej", "inicjatywy ustawodawczej", "zasygnalizować"]

# fourth set (12.12 night): dead or unadjusted provisions and missing implementing regulations (D5 angle)
PHRASES4 = ["martwy przepis", "przepis martwy", "oczywista omyłka", "niedostosowanie przepisów",
            "niedostosowania treści", "nie wydano rozporządzenia", "nie zostało wydane rozporządzenie",
            "brak rozporządzenia wykonawczego", "brak przepisów wykonawczych", "nie wydał rozporządzenia",
            "upoważnienia ustawowego nie zrealizował", "przepis pusty", "przepis bezprzedmiotowy",
            "ustawodawca nie zmienił", "pozostałość po poprzedniej regulacji", "relikt"]

TRIG = re.compile("|".join([
    r"martw\w*\s+przepis\w*|przepis\w*\s+martw\w*", r"oczywist\w*\s+omył\w*\s+(?:ustawodawc|prawodawc|legislacyjn)\w*", r"niedostosowani\w*",
    r"nie\s+(?:wydano|został\w*\s+wydan\w*|wydał\w*)\s+(?:rozporządze|przepis\w*\s+wykonawcz)\w*",
    r"brak\w*\s+(?:rozporządzenia\s+wykonawcz|przepisów\s+wykonawcz)\w*", r"upoważnieni\w*\s+ustawow\w*\s+nie\s+zrealizow\w*",
    r"przepis\w*\s+(?:pust|bezprzedmiotow)\w*", r"ustawodawc\w*\s+nie\s+zmienił\w*", r"pozostałoś\w*\s+po\s+poprzedni\w*", r"\breliktem\b|\brelikt\w*\s+(?:dawn|poprzedni)\w*",
    r"sygnalizac\w*", r"zasygnalizow\w*", r"uchybie\w*\s+i\s+luk\w*", r"inicjatyw\w*\s+ustawodawcz\w*",
    r"nie\s+dostosowa\w*", r"nie\s+dokona\w*\s+odpowiedni\w*\s+zmian\w*",
    r"nieistniejąc\w*\s+przepis\w*|przepis\w*\s+nieistniejąc\w*", r"odsyła\w*\s+do\s+uchylon\w*",
    r"pominięci\w*\s+ustawodawc\w*", r"ewidentn\w*\s+b(?:łąd|łęd\w*)", r"niedoskonałoś\w*\s+(?:legislacyjn|przepis)\w*",
    r"wadliwie\s+sformułowan\w*", r"niejasnoś\w*\s+przepis\w*", r"kolizj\w*\s+przepis\w*", r"antynomi\w*",
    r"odesłani\w*\s+kaskadow\w*",
    r"b(?:łąd|łęd\w*)\s+(?:legislacyjn|redakcyjn|ustawodawc|prawodawc|w\s+odesłani)\w*",
    r"(?:omył\w*|niedopatrzeni\w*|niekonsekwencj\w*|przeoczeni\w*|niechlujstw\w*|usterk\w*|niezręcznoś\w*|wadliwoś\w*)"
    r"\s+(?:ustawodawc|legislacyjn|prawodawc|terminologiczn)\w*",
    r"wadliw\w*\s+(?:redakcj|odesłani)\w*", r"luk\w*\s+(?:w\s+prawie|prawn|konstrukcyjn)\w*",
    r"(?:niespójnoś|sprzecznoś)\w*\s+(?:przepis|regulacj|norm)\w*",
    r"(?:nieprecyzyjn|niefortunn)\w*\s+(?:sformułowa|redakcj)\w*",
    r"ustawodawc\w*\s+(?:zapomniał|przeoczył|pominął)\w*", r"racjonaln\w*\s+ustawodawc\w*",
    r"(?:błędn|wadliw|nieprawidłow|nieaktualn)\w*\s+odesłani\w*", r"\blapsus\w*"]), re.I)


def harvest(set="1"):
    f = DATA / "ids.json"
    ids = json.loads(f.read_text()) if f.exists() else {}
    for p in {"1": PHRASES, "2": PHRASES2, "3": PHRASES3, "4": PHRASES4}[set]:
        items = saos.search(all=f'"{p}"', max_items=20000)
        for it in items:
            ph = ids.setdefault(str(it["id"]), {"date": it["date"], "court": it["court"], "case": it["case"],
                                                "phrases": []})["phrases"]
            if p not in ph:
                ph.append(p)
        print(f"{len(items):6d} {p}  (unique so far {len(ids)})", flush=True)
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "ids.json").write_text(json.dumps(ids, ensure_ascii=False))


def fetch():
    ids = json.loads((DATA / "ids.json").read_text())
    todo = [i for i in ids if not (saos.CACHE / "j" / f"{i}.json").exists()]
    print(f"{len(ids)} ids, {len(todo)} to fetch", flush=True)
    for k, i in enumerate(todo):
        try:
            saos.get(int(i))
        except Exception as e:
            print("ERR", i, e, flush=True)
        if k % 200 == 0:
            print(time.strftime("%H:%M:%S"), k, flush=True)


def cut(width=2600, limit=4):
    ids = json.loads((DATA / "ids.json").read_text())
    n = 0
    with (DATA / f"passages{TAG}.jsonl").open("w") as fh:
        for i, meta in ids.items():
            cf = saos.CACHE / "j" / f"{i}.json"
            if not cf.exists():
                continue
            j = json.loads(cf.read_text())
            t = saos.text(j)
            spans = []
            for m in TRIG.finditer(t):
                s, e = max(0, m.start() - width * 2 // 3), min(len(t), m.end() + width // 3)
                if spans and s <= spans[-1][1]:
                    spans[-1][1] = max(spans[-1][1], e)
                else:
                    spans.append([s, e])
            # prefer spans with the specific triggers over the boilerplate "racjonalny ustawodawca"
            def strength(sp):
                seg = t[sp[0]:sp[1]]
                return sum(1 for m in TRIG.finditer(seg) if not m.group(0).lower().startswith("racjonaln"))
            spans = sorted(spans, key=strength, reverse=True)[:limit]
            spans.sort()
            if not spans:
                continue
            fh.write(json.dumps({"id": i, "label": saos.label(j), "court": j.get("courtType"),
                                 "date": j.get("judgmentDate"), "phrases": meta["phrases"],
                                 "passages": [t[a:b] for a, b in spans]}, ensure_ascii=False) + "\n")
            n += 1
    print(n, "judgments with passages")


def snap_stage(workers=6, shard="0/1"):
    import snap
    out = RES / f"d9_snap{TAG}.jsonl"
    done = {json.loads(l)["id"] for l in out.read_text().rstrip("\n").split("\n")} if out.exists() else set()
    rows = [json.loads(l) for l in (DATA / f"passages{TAG}.jsonl").read_text().rstrip("\n").split("\n")]
    k_, n_ = map(int, shard.split("/"))  # parallel processes: the API limits throughput per connection pool
    rows = [r for j, r in enumerate(rows) if r["id"] not in done and j % n_ == k_]
    print(len(rows), "to triage", flush=True)
    Q = {
        "defect": snap.noul(
            "Does the court in `passages` say or accept that a specific provision of a Polish statute is defective "
            "as written: an obvious legislative error, a wrong or outdated cross-reference, two provisions that "
            "contradict each other, a gap the legislature evidently overlooked, inconsistent terms for the same "
            "thing, or a reference to a repealed act or abolished body? Answer no when the court only interprets "
            "an unclear provision, recites general rules of interpretation, or reports a party's argument that "
            "the court rejects."),
        "named": snap.noul("Do `passages` name the statute and the article (or articles) that contain the "
                           "defect the court talks about?"),
        "kind": snap.choice("What kind of statutory defect does the court in `passages` describe?", {
            "reference": "a wrong, outdated or impossible cross-reference to another provision or act",
            "contradiction": "two provisions that contradict each other or give different numbers, deadlines or terms",
            "gap": "a situation the statute plainly forgot to regulate (a gap) or an omitted category",
            "wording": "a typo, wrong word, inconsistent terminology or ungrammatical wording",
            "constitutional": "a provision the court finds unconstitutional or contrary to EU law",
            "none": "no statutory defect described"}),
        "eu": snap.noul("Is the defect in `passages` mainly about Polish law conflicting with EU law or the "
                        "Constitution, rather than an internal drafting error of the statute?"),
    }

    def one(r):
        st = {"court": r["label"], "passages": r["passages"]}
        for k in range(4):
            try:
                a = snap.decide(st, Q, note=f"d9 snap {r['id']}")
                return {"id": r["id"], "label": r["label"], "defect": round(a["defect"]["noul"], 4),
                        "named": round(a["named"]["noul"], 4), "kind": a["kind"]["choice"],
                        "kind_p": a["kind"].get("probabilities"), "eu": round(a["eu"]["noul"], 4)}
            except Exception as e:
                err = str(e)
                time.sleep(10 * (k + 1))
        return {"id": r["id"], "error": err}

    with ThreadPoolExecutor(workers) as ex, out.open("a") as fh:
        for k, res in enumerate(ex.map(one, rows)):
            fh.write(json.dumps(res, ensure_ascii=False) + "\n")
            fh.flush()
            if k % 100 == 0:
                print(time.strftime("%H:%M:%S"), k, flush=True)


EXTRACT_PROMPT = """Jesteś legislatorem. Poniżej są fragmenty uzasadnień polskich orzeczeń sądowych (bazy SAOS i NSA). Każdy fragment zaczyna się od nagłówka === ID ... ===.

Zadanie: wypisz WADY LEGISLACYJNE konkretnych przepisów polskich ustaw, które sąd w danym fragmencie stwierdza albo przyjmuje: oczywisty błąd ustawodawcy, błędne lub nieaktualne odesłanie, sprzeczność dwóch przepisów, lukę, którą ustawodawca ewidentnie przeoczył, niespójną terminologię, odesłanie do uchylonego aktu lub zniesionego organu, literówkę zmieniającą sens.

Nie wypisuj: zwykłej wykładni przepisu niejasnego bez stwierdzenia wady, ogólnych formułek o racjonalnym ustawodawcy, zarzutów stron, które sąd odrzuca, wad rozporządzeń (chyba że wada leży w ustawie), niezgodności z Konstytucją lub prawem UE, jeśli nie chodzi o błąd redakcyjny (je oznacz typem "konstytucja_ue").

Dla każdej wady podaj: id orzeczenia, pełną nazwę ustawy tak jak w tekście (z datą, jeśli jest), jednostkę (art., ust., pkt, §), opis wady w 1–2 zdaniach, DOSŁOWNY krótki cytat z fragmentu, w którym sąd o wadzie mówi, jak sąd sobie z nią poradził (np. wykładnia celowościowa, pominięcie odesłania), oraz czy sąd stwierdza wadę sam ("sad"), za doktryną lub innym sądem ("cytuje"), czy tylko ją sygnalizuje ("watpliwosc"). Typ: odeslanie|sprzecznosc|luka|terminologia|literowka|konstytucja_ue|inne. Pewność 0–1, że to rzeczywista wada tekstu ustawy.

Odpowiedz wyłącznie tablicą JSON (może być pusta):
[{{"id": "...", "act": "...", "units": "art. ...", "type": "...", "defect": "...", "quote": "...", "resolution": "...", "stance": "sad|cytuje|watpliwosc", "confidence": 0.0}}]

FRAGMENTY:
{blocks}
"""


def extract(min_score=0.25, pack_chars=300000, workers=3, limit=None):
    import subq
    snaps = {}
    for l in (RES / f"d9_snap{TAG}.jsonl").read_text().rstrip("\n").split("\n"):
        r = json.loads(l)
        if "error" not in r:
            snaps[r["id"]] = r
    out = RES / f"d9_claims{TAG}.jsonl"
    done = set()
    if out.exists():
        for l in out.read_text().rstrip("\n").split("\n"):
            done.update(json.loads(l).get("ids", []))
    rows = {}
    for l in (DATA / f"passages{TAG}.jsonl").read_text().rstrip("\n").split("\n"):
        r = json.loads(l)
        s = snaps.get(r["id"])
        if s and r["id"] not in done:
            sc = s["defect"] * (0.5 + 0.5 * s["named"])
            if sc >= min_score:
                rows[r["id"]] = (sc, r)
    order = sorted(rows.values(), key=lambda x: -x[0])
    if limit:
        order = order[:int(limit)]
    packs, cur, size = [], [], 0
    for sc, r in order:
        b = f"=== ID {r['id']} | {r['label']} ===\n" + "\n[...]\n".join(r["passages"])
        if cur and size + len(b) > pack_chars:
            packs.append(cur)
            cur, size = [], 0
        cur.append((r["id"], b))
        size += len(b)
    if cur:
        packs.append(cur)
    print(f"{len(order)} judgments in {len(packs)} packs", flush=True)

    def one(pk):
        ids = [i for i, _ in pk]
        msg = EXTRACT_PROMPT.format(blocks="\n\n".join(b for _, b in pk))
        try:
            r = subq.chat([{"role": "user", "content": msg}], effort="high", max_tokens=48000,
                          note=f"d9 extract {len(ids)}", retries=2)
            txt = r["content"].strip()
            m = re.search(r"\[.*\]", txt, re.S)
            claims = json.loads(m.group(0)) if m else []
            return {"ids": ids, "claims": claims, "usd": r["usd"], "finish": r["finish"]}
        except Exception as e:
            return {"ids_failed": ids, "error": str(e)[:300]}

    with ThreadPoolExecutor(workers) as ex, out.open("a") as fh:
        for k, res in enumerate(ex.map(one, packs)):
            fh.write(json.dumps(res, ensure_ascii=False) + "\n")
            fh.flush()
            print(time.strftime("%H:%M:%S"), k, len(res.get("claims", [])), res.get("usd"), res.get("error", ""),
                  flush=True)


if __name__ == "__main__":
    st = sys.argv[1]
    kw = dict(a.split("=", 1) for a in sys.argv[2:])
    kw = {k: (float(v) if k == "min_score" else int(v) if k in ("pack_chars", "workers") else v)
          for k, v in kw.items()}
    {"harvest": harvest, "fetch": fetch, "cut": cut, "snap": snap_stage, "extract": extract}[st](**kw)
