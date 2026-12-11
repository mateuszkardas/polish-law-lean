"""D2/D3 'target missing' flags that Qwen judged dangling: is the target really absent from the target act's text?

The unit index can miss units (layout, ISAP brackets, tables), so before a human reads a 'missing' flag this checks
the raw text of the target act (data/cache/pdftext/<ELI>-U.txt, else -O.txt) for the article heading and, inside the
article, for the cited ust./§/pkt marker. Output data/flags/d3_missing_check.jsonl with:
  raw_has_art, raw_has_sub   (None when not applicable)
  verdict: parser_miss (target found in raw text) / art_absent / sub_absent / no_text

  python tools/d3_missing_check.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TXT = ROOT / "data/cache/pdftext"


def text(eli):
    stem = eli.replace("/", "-")
    for typ in ("U", "O"):
        p = TXT / f"{stem}-{typ}.txt"
        if p.exists():
            return p.read_text()
    import pymupdf
    for p in sorted((ROOT / "data/cache/pdf").glob(stem + "-*.pdf")):
        try:
            t = "\n".join(pg.get_text() for pg in pymupdf.open(str(p)))
        except Exception:
            continue
        (TXT / (p.stem + ".txt")).write_text(t)
        return t
    return None


def art_span(t, art):
    """Text of 'Art. N.' up to the next article heading (any number)."""
    a = re.escape(art.replace("^", ""))
    sup = art.split("^")
    pat = (r"Art\.\s*" + re.escape(sup[0]) + (r"\s*" + re.escape(sup[1]) if len(sup) > 1 else "") + r"\s*\.")
    ms = list(re.finditer(pat, t))
    if not ms:
        return None
    spans = []
    for m in ms:
        nxt = re.search(r"\n\s*Art\.\s*\d", t[m.end():])
        spans.append(t[m.start(): m.end() + (nxt.start() if nxt else 6000)])
    return "\n".join(spans)


def _key(a):
    m = re.match(r"(\d+)([a-z]*)", a)
    return (int(m.group(1)), m.group(2)) if m else (0, a)


def in_repealed_range(t, art):
    """'Art. 292–296. (uchylone)' style headings that cover art."""
    if "^" in art:
        return False
    k = _key(art)
    for m in re.finditer(r"Art\.\s*(\d+[a-z]*)\s*[–-]\s*(\d+[a-z]*)\.?\s*\((?:uchylon|pominięt|skreślon)", t):
        if _key(m.group(1)) <= k <= _key(m.group(2)):
            return True
    return False


def sub_present(span, unit):
    parts = unit.split("/")[1:]
    ok = True
    for p in parts:
        kind, num = p.split(":")
        n = re.escape(num.replace("^", ""))
        if kind == "ust":
            ok &= bool(re.search(r"(?:^|\n|\.\s)\s*" + n + r"\.\s", span))
        elif kind == "par":
            ok &= bool(re.search(r"§\s*" + n + r"\.", span))
        elif kind == "pkt":
            ok &= bool(re.search(r"(?:^|\n|\s)" + n + r"\)", span))
        elif kind == "lit":
            ok &= bool(re.search(r"(?:^|\n|\s)" + n + r"\)", span))
    return ok


def main():
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d2_triage.jsonl")]
    out = open(ROOT / "data/flags/d3_missing_check.jsonl", "w")
    n = {}
    for x in rows:
        st = x["states"] if isinstance(x["states"], list) else [x["states"]]
        if x["verdict"] != "dangling" or all(s == "repealed" for s in st):
            continue
        t = text(x["target_act"])
        res = []
        for tg in (x["targets"] if isinstance(x["targets"], list) else [x["targets"]]):
            if t is None:
                res.append("no_text")
                continue
            art = tg.split("/")[0].split(":")[1]
            span = art_span(t, art)
            if span is None:
                res.append("range_repealed" if in_repealed_range(t, art) else
                           ("art_absent_sup" if "^" in art else "art_absent"))
            elif "/" in tg and not sub_present(span, tg):
                res.append("sub_absent")
            else:
                res.append("parser_miss")
        v = "parser_miss" if "parser_miss" in res else (res[0] if res else "no_text")
        n[v] = n.get(v, 0) + 1
        out.write(json.dumps({**{k: x[k] for k in ("act", "unit", "cite", "target_act", "targets", "states", "kind")},
                              "check": res, "verdict": v, "qwen_reason": (x.get("reason") or "")[:300]},
                             ensure_ascii=False) + "\n")
    print(n)


if __name__ == "__main__":
    main()
