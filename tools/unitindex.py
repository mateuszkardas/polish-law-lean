"""Merged view of which units exist in which act, from two sources:

  pdf  data/units_pdf.jsonl  ISAP unified text ('U' PDF, current to ~days) or published text ('O')
  lex  data/units.jsonl      Lexifina corpus (HTML consolidated texts, mostly <= 2024; codes from PDF)

lookup(eli, addr) -> state:
  "live"          present and not repealed in the freshest source that has the act
  "repealed"      present and reads "(uchylony)" etc. (or in a Lexifina repealed range missing from the PDF)
  "repealed_gap"  absent from the text, but sits where a repealed chapter was printed ('Rozdział N (uchylony)');
                  the unit may never have existed, so this is "repealed or never existed" (fix 12.12.2026 after a
                  public bug report: a query for a made-up unit was classified as repealed)
  "missing"       act text known, unit absent from every source
  "absent_newer"  present in Lexifina only, absent from the newer PDF (dropped / renumbered / parser miss)
  "no_text"       we have no text for the act
"""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def art_key(a):
    """Sort key for article labels: 70 < 70a < 70z < 70zm < 71, 33 < 33^1 < 34."""
    import re
    m = re.match(r"(\d+)([a-z]*)(?:\^(\d+)([a-z]*))?", a)
    return (int(m.group(1)), len(m.group(2)) > 0, m.group(2), int(m.group(3) or 0), m.group(4)) if m else (10**9, False, a, 0, "")


class UnitIndex:
    def __init__(self, use_pdf=True, use_lex=True):
        self.pdf = defaultdict(dict)
        self.lex = defaultdict(dict)
        self.pdf_src = {}
        if use_pdf and (ROOT / "data/units_pdf.jsonl").exists():
            for l in open(ROOT / "data/units_pdf.jsonl"):
                u = json.loads(l)
                d = self.pdf[u["eli"]]
                d[u["addr"]] = d.get(u["addr"], False) or u["repealed"]
                self.pdf_src[u["eli"]] = u.get("src")
        if use_lex:
            for l in open(ROOT / "data/units.jsonl"):
                u = json.loads(l)
                if u["addr"] == "preambula":
                    continue
                d = self.lex[u["eli"]]
                d[u["addr"]] = d.get(u["addr"], False) or u["repealed"]

    def has_text(self, eli):
        return eli in self.pdf or eli in self.lex

    def source(self, eli):
        return "pdf" if eli in self.pdf else ("lex" if eli in self.lex else None)

    def _in_repealed_gap(self, eli, addr):
        """Article absent from the PDF but sitting where ISAP printed 'Rozdział N (uchylony)': repealed with its chapter."""
        if "/" in addr or not addr.startswith("art:"):
            return False
        p = self.pdf[eli]
        gaps = {k[4:] for k in p if k.startswith("gap:")}
        if not gaps:
            return False
        arts = sorted({k.split("/")[0][4:] for k in p if k.startswith("art:")}, key=art_key)
        x = art_key(addr[4:])
        prev = [a for a in arts if art_key(a) < x]
        return bool(prev) and prev[-1] in gaps

    def _one(self, eli, addr):
        p, x = self.pdf.get(eli), self.lex.get(eli)
        if p is not None:
            if addr in p:
                return "repealed" if p[addr] else "live"
            if x is not None and addr in x:
                return "repealed" if x[addr] else "absent_newer"
            if self._in_repealed_gap(eli, addr):
                return "repealed_gap"
            return "missing"
        if x is not None:
            if addr in x:
                return "repealed" if x[addr] else "live"
            return "missing"
        return "no_text"

    def lookup(self, eli, addr):
        """Walk from the article down; return (state, deepest address checked)."""
        parts = addr.split("/")
        for i in range(1, len(parts) + 1):
            a = "/".join(parts[:i])
            st = self._one(eli, a)
            if st == "missing" and i > 1:
                alt = a.replace("/ust:", "/par:") if "/ust:" in a else a.replace("/par:", "/ust:")
                st2 = self._one(eli, alt)
                if st2 != "missing":
                    st, a = st2, alt
            if st != "live":
                return st, a
        return "live", addr
