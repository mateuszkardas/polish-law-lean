"""Parse Polish provision citations into unit addresses (same format as ingest_corpus.py).

    parse_cite("art. 22b ust. 21 pkt 1, 2 i 4-6")
      -> ["art:22b/ust:21/pkt:1", "art:22b/ust:21/pkt:2", "art:22b/ust:21/pkt:4", ...5, ...6]
    parse_cite("art. 35 par. 3")    -> ["art:35/par:3"]
    parse_cite("art. 22¹ § 1")      -> ["art:22^1/par:1"]
    parse_cite("art. 22^1a")        -> ["art:22^1a"]

Only the structure is parsed; act names after the citation are the caller's business.
Ranges are expanded when both ends are plain integers or single letters (max 60 items).
"""
import re
from itertools import product

_SUP_FROM = "⁰¹²³⁴⁵⁶⁷⁸⁹ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻ"
_SUP_TO = "0123456789abcdefghijklmnoprstuvwxyz"
SUP = str.maketrans(_SUP_FROM, _SUP_TO)

LEVELS = ["art", "par", "ust", "pkt", "lit", "tiret"]
_KW = [("art", r"art\.?"), ("par", r"(?:§|par\.)"), ("ust", r"ust\.?"), ("pkt", r"pkt\.?"), ("lit", r"lit\.?"), ("tiret", r"tiret")]
NUM = rf"\d+(?!\d)[a-z]{{0,6}}(?:\(\d+[a-z]{{0,2}}\)|\^\d+[a-z]{{0,2}}|\[\d+[a-z]{{0,2}}\]|[{_SUP_FROM}]+)?"
LET = rf"[a-z]{{1,2}}(?:[{_SUP_FROM}]+|\^\d+)?"
TOK = re.compile(
    r"(?P<ws>\s*)(?:"
    + "|".join(rf"(?P<kw_{k}>{kw})(?![a-ząćęłńóśźż])" for k, kw in _KW)
    + r"|(?P<dash>[-–‒—])|(?P<sep>,|\bi\b|\boraz\b|\blub\b|\balbo\b|\ba\s+także\b)"
    + rf"|(?P<num>{NUM})(?![a-ząćęłńóśźż\d^\[(])"
    + r"|(?P<ord>(?:pierwsz|drugi|trzeci|czwart|piąt|szóst|siódm|ósm|dziewiąt|dziesiąt)[a-ząćęłńóśźż]*)"
    + rf"|(?P<let>(?-i:{LET}))(?![a-ząćęłńóśźż]))",
    re.I,
)


def norm_label(s: str) -> str:
    s = s.strip().rstrip(".)").strip() if not re.search(r"\(\d", s) else s.strip()
    s = re.sub(r"\((\d+[a-z]{0,2})\)", r"^\1", s)
    out, i = "", 0
    while i < len(s):
        ch = s[i]
        if ch in _SUP_FROM:
            j = i
            while j < len(s) and s[j] in _SUP_FROM:
                j += 1
            out += "^" + s[i:j].translate(SUP)
            i = j
        elif ch == "[":
            j = s.index("]", i)
            out += "^" + s[i + 1:j]
            i = j + 1
        else:
            out += ch
            i += 1
    return out.lower().replace(" ", "")


PL_LETTERS = "abcdefghijklmnoprstuwyz"   # Polish drafting skips q, v, x


def _range(a: str, b: str, expand: bool = True):
    if not expand:
        return [a, b]
    if a.isdigit() and b.isdigit() and 0 <= int(b) - int(a) <= 60:
        return [str(i) for i in range(int(a), int(b) + 1)]
    if len(a) == 1 and len(b) == 1 and a in PL_LETTERS and b in PL_LETTERS and a <= b:
        return list(PL_LETTERS[PL_LETTERS.index(a):PL_LETTERS.index(b) + 1])
    return [a, b]


_SPLIT_SUFFIX = re.compile(r"(art\.\s*\d+)\s+(?!(?:i|w|z|o|u)\b)([a-z]{1,3})(?=\s+(?:ust\.|pkt|§|par\.|lit\.))")


def tokenize(s: str):
    pos, out = 0, []
    while pos < len(s):
        m = TOK.match(s, pos)
        if not m or m.end() == pos:
            break
        kind = m.lastgroup
        val = m.group(kind)
        if kind == "dash" and m.group("ws") and s[m.end():m.end() + 1].isspace():
            kind = "sdash"
        if kind == "let" and len(val) == 2 and val.lower() in ("do", "na", "od", "po", "we", "ze", "za", "to", "co", "ta", "ty", "go", "mu", "je", "ją", "ma"):
            break
        if kind == "let" and val.lower() in ("z", "w", "o", "a", "u") and not (val == "a" and re.match(r"\s+(?:art|ust|pkt|lit|tiret)\b", s[m.end():])) and re.match(r"\s+(?!(?:i|oraz|lub|albo|ustawy|ustawą|niniejszej|kodeksu|Kodeksu)\b)[A-Za-ząćęłńóśźżĄĆĘŁŃÓŚŹŻ]{2,}", s[m.end():]):
            break
        if kind == "let" and re.match(r"-[A-Z]", s[m.end():]):
            break           # 'e-DD', 'e-PIT': a word, not a lit letter
        if kind == "num" and out and out[-1][0] == "num":
            break           # 'pkt 1 4) (uchylony)': two numbers without a separator
        out.append((kind, val))
        pos = m.end()
    return out, s[pos:]


def parse_cite(s: str, with_rest: bool = False, expand: bool = True):
    """Return addresses for one citation string starting with 'art.'/'§'/'ust.'... ;
    with_rest=True also returns the unparsed tail (e.g. ' ustawy z dnia ...')."""
    # ISAP metadata sometimes splits the letter suffix: 'art. 147 m pkt 5' means art. 147m (M6 D1-triage)
    s = _SPLIT_SUFFIX.sub(r"\1\2", s)
    toks, rest = tokenize(s.strip())
    stack = []          # [(level, [labels])]
    paths = []
    pending_dash = False

    def flush():
        if stack:
            paths.append(list(stack))

    for kind, val in toks:
        if kind.startswith("kw_"):
            lvl = kind[3:]
            li = LEVELS.index(lvl)
            if stack and LEVELS.index(stack[-1][0]) >= li:
                flush()
            elif stack and len(stack[-1][1]) > 1 and not pending_dash:
                # 'pkt 2, 6 i 12 lit. a': the deeper level belongs to the last item only
                top, labs = stack[-1]
                paths.append(stack[:-1] + [(top, labs[:-1])])
                stack[-1] = (top, labs[-1:])
            stack[:] = [x for x in stack if LEVELS.index(x[0]) < li]
            stack.append((lvl, []))
        elif kind == "ord":
            if not stack or stack[-1][0] != "tiret":
                break
        elif kind in ("num", "let"):
            if not stack:
                break
            if kind == "let" and stack[-1][0] not in ("lit", "tiret"):
                break
            lab = norm_label(val)
            labels = stack[-1][1]
            if pending_dash and labels:
                labels[-1:] = _range(labels[-1], lab, expand)
                pending_dash = False
            else:
                labels.append(lab)
        elif kind == "dash":
            pending_dash = True
        elif kind == "sdash":
            # spaced dash: a range only between two single letters ('lit. a – w'), otherwise end of citation
            if stack and stack[-1][0] in ("lit", "tiret"):
                pending_dash = True
            else:
                break
        elif kind == "sep":
            pending_dash = False
    flush()
    addrs = []
    for p in paths:
        if any(not v for k, v in p if k != "tiret"):
            continue        # 'lit. a pkt (i) rozporządzenia': a level without a number is not our address
        p = [(k, v) for k, v in p if k != "tiret"]
        if not p:
            continue
        for combo in product(*[[(k, x) for x in vals] for k, vals in p]):
            addrs.append("/".join(f"{k}:{x}" for k, x in combo))
    addrs = addrs[:300]
    return (addrs, rest) if with_rest else addrs


if __name__ == "__main__":
    for t in ["art. 22b ust. 21 pkt 1, 2 i 4-6", "art. 35 par. 3", "art. 22¹ § 1", "art. 22^1a", "art. 197 pkt 1-5",
              "art. 14lc ust. 4", "art. 111", "art. 44 ust. 10 pkt 2 lit. a-c", "§ 3 ust. 1", "art. 5 i 7",
              "art. 45 ust. 1 pkt 1 i ust. 2", "art. 29 ust. 1 pkt 1 i ust. 1a pkt 2 i 3", "art. 98(1) par. 4", "art. 131(1a) par. 4",
              "art. 70 ust. 1 i ust. 2 pkt 1-4", "art. 77(3) pat. 1", "art. 7 ust. 2 ustawy z dnia 5 maja", "art. 12 i art. 14 ust. 3",
              "ust. 1 pkt 2, 6, 8, 12 lit. a i c oraz pkt 14, są", "art. 80, 99 i 109 ust. 4, które", "lit. a i c, a także w ust. 1a",
              "art. 40 ust. 1 pkt 1 lit. c tiret pierwsze i pkt 2 lit. b tiret pierwsze oraz ust. 2 pkt 3 lit. a", "art. 46a pkt 2 lit. e, w Systemie",
              "art. 2 ust. 1 pkt 31 lit. b lub d, e-DD", "art. 27 ust. 2a pkt 1 4) (uchylony)", "art. 189d‒189f ustawy"]:
        print(t, "->", parse_cite(t, with_rest=True))
