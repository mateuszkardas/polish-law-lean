"""D8: when did the citation of the expired EU act enter the statute?

For each (statute, EU act) row of the D8 flags: the EU number as written ("966/2012", "2003/87/WE") is searched in the
statute as published (pdf_orig / pdf -O) and then in its amending acts in date order (cached PDFs only, no download).
First hit = the act that brought the citation in. 'after_eov' = it came in after the EU act had expired: the
drafter cited dead EU law. A hit in an amending act can belong to another statute amended by the same act, so this
is a pointer for reading, not proof.

  .venv/bin/python tools/d8_history.py    -> data/flags/d8_history.json
"""
import glob, json, re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d{1,4}\s*/\s*\d{1,4}(?:\s*/\s*[A-Za-z]+)?")
_text = {}


def pdf_text(stem):
    fs = sorted(glob.glob(str(ROOT / f"data/cache/pdf_orig/{stem}-O.pdf"))) or \
        sorted(glob.glob(str(ROOT / f"data/cache/pdf/{stem}-O.pdf")))
    if not fs:
        return None
    if fs[0] not in _text:
        t = " ".join(p.get_text() for p in pymupdf.open(fs[0]))
        t = re.sub(r"(\w)-\s+(\w)", r"\1\2", t)
        _text[fs[0]] = re.sub(r"\s+", " ", t)
    return _text[fs[0]]


def main():
    flags = [json.loads(l) for l in open(ROOT / "data/flags/d8.jsonl")]
    meta = {}
    import csv
    for r in csv.DictReader(open(ROOT / "data/flags/statutes_meta.csv")):
        meta[r["eli"]] = r
    pairs = {}
    for f in flags:
        m = NUM.search(f["cite"])
        if m:
            pairs.setdefault((f["eli"], f["celex"]), (m.group(0), f["eov"]))
    out = {}
    for (eli, cx), (num, eov) in sorted(pairs.items()):
        pat = re.compile(r"\s*/\s*".join(re.escape(x.strip()) for x in num.split("/")))
        pub, y, pos = eli.split("/")
        hit, src, date = None, None, None
        t = pdf_text(f"{pub}-{y}-{pos}")
        if t is not None and pat.search(t):
            hit, src, date = "original", eli, meta.get(eli, {}).get("data_aktu")
        else:
            try:
                d = json.load(open(ROOT / f"data/cache/eli/act/{eli}.json"))
            except OSError:
                d = {"references": {}}
            for r in sorted(d.get("references", {}).get("Akty zmieniające", []), key=lambda r: r.get("date") or ""):
                at = pdf_text(r["id"].replace("/", "-"))
                if at and pat.search(at):
                    hit, src, date = "amendment", r["id"], r.get("date")
                    break
        out[f"{eli}|{cx}"] = {"num": num, "eov": eov, "found_in": hit, "act": src, "date": date,
                             "after_eov": bool(date and date > eov),
                             "orig_pdf": t is not None}
    (ROOT / "data/flags/d8_history.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
    n_after = sum(1 for v in out.values() if v["after_eov"])
    print(len(out), "pairs;", sum(1 for v in out.values() if v["found_in"]), "located;", n_after, "entered after the EU act expired")


if __name__ == "__main__":
    main()
