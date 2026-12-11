"""D5 step 5: for each 'lapsed' row of d5_history.jsonl, show why the regulation lapsed and whether a successor exists.

Per row: the delegation, each lapsed regulation (status, repeal date, the act ELI names in 'Uchylenia wynikające z'),
and live regulations with a similar title under ANY basis (a successor may cite another article or statute).
Writes results/d5_lapsed_worklist.md: a reading list, not findings.
"""
import glob, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys; sys.path.insert(0, str(ROOT / "tools"))
from d5_titlematch import stems  # noqa: E402
from d5_history import load, is_live  # noqa: E402

SKIP_STATUS = ("akt jednorazowy",)


def main():
    live = []
    for f in glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json")):
        d = json.load(open(f))
        if d.get("type") == "Rozporządzenie" and is_live(d):
            live.append((d["ELI"], d["title"], stems(d["title"].split(" w sprawie ", 1)[-1]),
                         [(b["id"], b.get("art")) for b in d.get("references", {}).get("Podstawa prawna z art.", [])]))
    out = ["# D5: upoważnienia, których rozporządzenie wygasło (lista do czytania)", "",
           "Generowane przez `tools/d5_lapsed_report.py`. To NIE są znaleziska, tylko lista do ręcznej weryfikacji.", ""]
    for l in open(ROOT / "data/flags/d5_history.jsonl"):
        r = json.loads(l)
        if r["history"] != "lapsed":
            continue
        out += [f"## {r['act']} {r['unit']}: {r['act_title'][:90]}", "", f"> {r['text'][:400]}", ""]
        for i in r["lapsed"]:
            d = load(i["eli"]) or {}
            why = [x["id"] for x in d.get("references", {}).get("Uchylenia wynikające z", [])]
            out.append(f"- lapsed {i['eli']} [{i['status']}] repeal {i['repeal']} by {why or '?'}: {i['title'][:160]}")
            if i["status"] in SKIP_STATUS:
                continue
            t = stems(i["title"].split(" w sprawie ", 1)[-1])
            cands = []
            for eli, title, s, bases in live:
                if t and s:
                    sc = len(t & s) / max(len(t), len(s))
                    if sc >= 0.5:
                        cands.append((sc, eli, title, bases))
            for sc, eli, title, bases in sorted(cands, reverse=True)[:3]:
                out.append(f"  - successor? {sc:.2f} {eli}: {title[:150]} | basis {bases[:3]}")
        out.append("")
    (ROOT / "results/d5_lapsed_worklist.md").write_text("\n".join(out))


if __name__ == "__main__":
    main()
