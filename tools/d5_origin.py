"""D5 helper: when did each 'never issued' delegation get its current article?

For every row of data/flags/d5_history.jsonl with history == 'never' it walks the statute's amending acts
(ELI "Akty zmieniające", newest first, at most --cap), fetches their originals (pdf_fetch, type O) and greps the
part addressed to the statute ("W ustawie z dnia <date of statute> ...") for the article number. Every mention is
recorded with the amendment's entry-into-force date; 'added' marks "dodaje się art. X" / "dodaje się art. ... X".

ELI tells nothing about which article an amendment changed, so this is the cheapest way to date a delegation
without reading the whole history by hand. Mentions are pointers: read the amendment before using a date.

  python tools/d5_origin.py [--cap 80]      -> data/flags/d5_origin.jsonl, results/d5_origin.md
"""
import argparse, json, re, sys
from pathlib import Path

import pymupdf as fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_fetch as pf  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MONTHS = "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split()


def text_of(eli):
    f = pf.ORIG / (eli.replace("/", "-") + "-O.pdf")
    if not f.exists():
        return None
    try:
        t = " ".join(p.get_text() for p in fitz.open(f))
    except Exception:
        return None
    return re.sub(r"-\s+(?=\w)", "", re.sub(r"\s+", " ", t))


def statute_date(title):
    m = re.search(r"z dnia (\d{1,2}) (\w+) (\d{4}) r\.", title)
    return f"{m.group(1)} {m.group(2)} {m.group(3)}" if m else None


def sections(t, date):
    """Spans of t addressed to the statute: from 'W ustawie z dnia <date>' to the next 'W ustawie z dnia' / 'Art. N.'."""
    out = []
    for m in re.finditer(r"W ustawie z dnia " + re.escape(date), t):
        end = re.search(r"W ustawie z dnia |W ustawie z \d|Art\. \d+[a-z]*\. (?!\d)", t[m.end() + 50:])
        out.append(t[m.start(): m.end() + 50 + (end.start() if end else len(t))])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=int, default=80)
    a = ap.parse_args()
    rows = [r for r in map(json.loads, open(ROOT / "data/flags/d5_history.jsonl")) if r["history"] == "never"]
    out = []
    for i, r in enumerate(rows, 1):
        base = r["act"]
        art = r["unit"].split("/")[0].split(":")[1].replace("^", "")
        d = pf.details(base)
        date = statute_date(d["title"]) if d else None
        am = sorted((d or {}).get("references", {}).get("Akty zmieniające", []),
                    key=lambda x: x.get("date") or "", reverse=True)[: a.cap]
        pat = re.compile(r"\bart\. (?:[0-9a-z]+ ?[–-] ?)?" + re.escape(art) + r"(?![0-9a-z])")  # also "art. 16a–16d"
        add = re.compile(r"dodaje się art\. (?:[0-9a-z]+[–-])?" + re.escape(art) + r"(?![0-9a-z])"
                         + r"|po art\. [0-9a-z]+ dodaje się art\. [0-9a-z–-]*" + re.escape(art) + r"(?![0-9a-z])")
        hits, nopdf = [], 0
        for x in am:
            st = pf.fetch_pdf(x["id"], original=True)
            t = text_of(x["id"])
            if t is None:
                nopdf += 1
                continue
            for s in sections(t, date) if date else []:
                for m in pat.finditer(s):
                    ctx = s[max(0, m.start() - 160): m.end() + 200]
                    hits.append({"amend": x["id"], "date": x.get("date"), "added": bool(add.search(ctx)), "ctx": ctx})
        out.append({"act": base, "unit": r["unit"], "kind": r["kind"], "act_in_force": r["act_in_force"],
                    "n_amend": len(am), "nopdf": nopdf, "hits": hits})
        last = hits[0]["date"] if hits else None
        first_add = min((h["date"] for h in hits if h["added"]), default=None)
        print(f"{i}/{len(rows)} {base} {r['unit']} amend={len(am)} hits={len(hits)} added={first_add} last={last}",
              flush=True)
    with open(ROOT / "data/flags/d5_origin.jsonl", "w") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    with open(ROOT / "results/d5_origin.md", "w") as f:
        f.write("# D5: daty wprowadzenia artykułów z upoważnieniami bez rozporządzenia\n\n"
                "Generowane przez `tools/d5_origin.py`. Wzmianki o artykule w nowelizacjach (najnowsze najpierw).\n"
                "Data = wejście w życie nowelizacji według ELI. To wskazówki, nie ustalenia.\n\n")
        for o in out:
            adds = sorted({h["date"] for h in o["hits"] if h["added"]})
            f.write(f"## {o['act']} {o['unit']} [{o['kind']}]\n\n- ustawa w życie: {o['act_in_force']}; "
                    f"nowelizacji przejrzanych: {o['n_amend']} (bez PDF: {o['nopdf']})\n"
                    f"- dodanie artykułu: {', '.join(adds) or 'nie znaleziono'}\n")
            for h in o["hits"][:6]:
                f.write(f"- {h['date']} {h['amend']}{' (dodanie)' if h['added'] else ''}: …{h['ctx'][:300]}…\n")
            f.write("\n")
    print("done", len(out))


if __name__ == "__main__":
    main()
