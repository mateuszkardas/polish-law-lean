"""Lexifina poland-law checkout -> data/acts.jsonl + data/units.jsonl.

A unit is an addressable provision: art / § (top level of an act) and inside it § or ust., pkt, lit.
Unit address (string, stable, used everywhere incl. Lean):
    "art:22^1/par:1/pkt:4"     (kodeks: § inside an article)
    "art:21/ust:2"             (statute: numbered ustęp)
    "par:3/ust:1/pkt:2/lit:a"  (regulation: top-level §)
Labels are normalised: superscripts -> ^n ("22¹" -> "22^1"), letters kept ("39a"), lowercase.
`repealed` = the unit's whole own text is "(uchylony|uchylona|uchylone|skreślony...)".

Usage: python tools/ingest_corpus.py [--root vendor/poland-law]
"""
import argparse, csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_SUP_FROM = "⁰¹²³⁴⁵⁶⁷⁸⁹ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻ"
_SUP_TO = "0123456789abcdefghijklmnoprstuvwxyz"
SUP = str.maketrans(_SUP_FROM, _SUP_TO)
SUPCHARS = _SUP_FROM
REPEALED_RE = re.compile(r"^\(?\s*(uchylon[yaei]|skreślon[yaei]|wygasł[yaei]?|utracił[aoy]? moc)\s*\)?[\s;.,]*$", re.I)


def norm_label(s: str) -> str:
    s = s.strip().rstrip(".)").strip()
    out, i = "", 0
    while i < len(s):
        ch = s[i]
        if ch in SUPCHARS:
            j = i
            while j < len(s) and s[j] in SUPCHARS:
                j += 1
            out += "^" + s[i:j].translate(SUP)
            i = j
        else:
            out += ch
            i += 1
    return out.lower().replace(" ", "")


LBL = rf"[0-9]+[a-z]*(?:[{SUPCHARS}]+[a-z]*)?"
HEAD_ART = re.compile(rf"^#\s*Art\.\s*({LBL})\s*\.?", re.I)
HEAD_PAR = re.compile(rf"^#\s*§\s*({LBL})\s*\.?")
L_PAR = re.compile(rf"^§\s*({LBL})\.\s*(.*)$")
L_UST = re.compile(rf"^({LBL})\.\s+(.*)$")
L_PKT = re.compile(rf"^- ({LBL})\)\s*(.*)$")
L_LIT = re.compile(rf"^\s{{2,3}}- ([a-z]{{1,2}}(?:[{SUPCHARS}]+)?)\)\s*(.*)$")


RANGE_HEAD = re.compile(rf"^#\s*(Art\.|§)\s*({LBL})\s*[-–]\s*({LBL})\s*\.?\s*$", re.I)
CONTAINING = re.compile(r"^##\s*\(zawieraj\S*\s+(.*?)\s*[-–]\s*(uchylon\S*|pominięt\S*|skreślon\S*)\s*\)\s*$", re.I)


def expand_range(a: str, b: str):
    """'67^5','67^17' -> 67^5..67^17 ; '19','21' -> 19,20,21 ; '392','393^20' -> 392,393,393^1..393^20."""
    def split(x):
        m = re.fullmatch(r"(\d+)([a-z]*)(?:\^(\d+)([a-z]*))?", x)
        return m.groups() if m else None
    pa, pb = split(a), split(b)
    if not pa or not pb or pa[1] or pb[1] or pa[3] or pb[3]:
        return [a, b]
    ba, bb = int(pa[0]), int(pb[0])
    sa, sb = (int(pa[2]) if pa[2] else None), (int(pb[2]) if pb[2] else None)
    out = []
    if ba == bb and sa is not None and sb is not None:
        return [f"{ba}^{k}" for k in range(sa, sb + 1)]
    if bb - ba > 400:
        return [a, b]
    for n in range(ba, bb + 1):
        out.append(str(n) if not (n == ba and sa) else f"{n}^{sa}")
    if sb:
        out += [f"{bb}^{k}" for k in range(1, sb + 1)]
    return out


def containing_units(line: str):
    """'## (zawierający art. 19-21 - uchylony)' -> ['art:19','art:20','art:21']"""
    m = CONTAINING.match(line)
    if not m:
        return []
    out = []
    for part in re.split(r"\s*(?:,|\bi\b|\boraz\b)\s*", m.group(1)):
        part = re.sub(r"^(art\.|§)\s*", "", part.strip(), flags=re.I)
        kind = "par" if "§" in m.group(1) and "art" not in m.group(1).lower() else "art"
        r = re.fullmatch(rf"({LBL})\s*[-–]\s*({LBL})", part)
        if r:
            out += [f"{kind}:{x}" for x in expand_range(norm_label(r.group(1)), norm_label(r.group(2)))]
        elif re.fullmatch(LBL, part):
            out.append(f"{kind}:{norm_label(part)}")
    return out


def parse_unit_file(path: Path, top_kind: str):
    """Yield (address, text, repealed) for one art-/par- file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for l in lines:
        for addr in containing_units(l):
            yield addr, l.strip("# "), True
    hi = next((i for i, l in enumerate(lines) if l.startswith("# ") and (HEAD_ART if top_kind == "art" else HEAD_PAR).match(l)), None)
    if hi is None:
        return
    head = lines[hi]
    rest = [l for l in lines[hi + 1:] if l.strip() and not l.startswith("#")]
    if rm := RANGE_HEAD.match(head):
        t = "\n".join(rest)
        for x in expand_range(norm_label(rm.group(2)), norm_label(rm.group(3))):
            yield f"{top_kind}:{x}", t, bool(REPEALED_RE.match(t.strip()))
        return
    m = (HEAD_ART if top_kind == "art" else HEAD_PAR).match(head)
    top = f"{top_kind}:{norm_label(m.group(1))}"
    lines = [head] + rest
    body = [l for l in lines[1:] if l.strip()]
    top_text = "\n".join(body)
    yield top, top_text, bool(REPEALED_RE.match(top_text.strip()))
    lvl1 = None  # par:/ust: address inside
    pkt = None
    sub1 = "par" if top_kind == "art" else "ust"
    for l in body:
        if (m := L_LIT.match(l)) and pkt:
            addr = f"{pkt}/lit:{norm_label(m.group(1))}"
            yield addr, m.group(2), bool(REPEALED_RE.match(m.group(2)))
            continue
        if m := L_PKT.match(l):
            pkt = f"{lvl1 or top}/pkt:{norm_label(m.group(1))}"
            yield pkt, m.group(2), bool(REPEALED_RE.match(m.group(2)))
            continue
        m = L_PAR.match(l) if top_kind == "art" else None
        kind = "par"
        if not m:
            m = L_UST.match(l)
            kind = "ust"
        if m:
            lvl1 = f"{top}/{kind}:{norm_label(m.group(1))}"
            pkt = None
            yield lvl1, m.group(2), bool(REPEALED_RE.match(m.group(2)))


def read_readme(d: Path) -> dict:
    r = (d / "README.md")
    info = {}
    if r.exists():
        t = r.read_text(encoding="utf-8").splitlines()
        info["title"] = t[0].lstrip("# ").strip() if t else ""
        for l in t:
            if m := re.match(r"^(Dz\.U\..*?|M\.P\..*?) · <https?://[^/]+/(?:api|eli)/acts/([A-Z]+/\d+/\d+)>", l):
                info["address"], info["eli"] = m.group(1), m.group(2)
            if m := re.match(r"^Tekst jednolity: (.*?) \((\d{4}-\d\d-\d\d)\), stan na (\d{4}-\d\d-\d\d)", l):
                info["tj"], info["tj_date"], info["tj_state"] = m.groups()
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(ROOT / "vendor" / "poland-law"))
    args = ap.parse_args()
    root = Path(args.root)
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    n_acts = n_units = n_rep = 0
    with (out / "acts.jsonl").open("w") as fa, (out / "units.jsonl").open("w") as fu:
        for d in sorted(p.parent for p in root.glob("*/*/*/README.md")):
            arts = sorted(d.glob("art-*.md"))
            pars = sorted(d.glob("par-*.md"))
            if not arts and not pars:
                continue
            info = read_readme(d)
            eli = info.get("eli") or "DU/" + "/".join(d.parts[-2:])
            act = {"eli": eli, "kind": d.parts[-3], "folder": str(d.relative_to(root)), **info,
                   "n_art": len(arts), "n_par": len(pars)}
            fa.write(json.dumps(act, ensure_ascii=False) + "\n")
            n_acts += 1
            pre = d / "preambula.md"
            if pre.exists():
                fu.write(json.dumps({"eli": eli, "addr": "preambula", "text": pre.read_text(encoding="utf-8").strip(), "repealed": False}, ensure_ascii=False) + "\n")
            for f, k in [(f, "art") for f in arts] + [(f, "par") for f in pars]:
                for addr, text, rep in parse_unit_file(f, k):
                    fu.write(json.dumps({"eli": eli, "addr": addr, "text": text, "repealed": rep, "file": f.name}, ensure_ascii=False) + "\n")
                    n_units += 1
                    n_rep += rep
    print(f"acts {n_acts}  units {n_units}  repealed {n_rep}")


if __name__ == "__main__":
    main()
