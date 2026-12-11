"""Locate the amending act that removed a regulation's basis unit (M6 D1-triage helper).

For a D1 row with verdict basis_unit_repealed (detail like 'art:19/ust:2/pkt:9'), scan the texts of the basis
act's 'Akty zmieniające' (ELI) dated on/after the regulation, cut out the block that amends the basis act and look
for an operation on the cited article: 'uchyla się ...' or '... otrzymuje brzmienie' preceded by 'w art. X'
(or 'art. X' itself). Then look in the same act for a transitional clause naming the article.
Prints candidates for reading; it decides nothing.

usage: d1_repeal_locate.py REG [REG ...]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import pdf_fetch as pf  # noqa: E402
from d1_fault_triage import text_of, title_key  # noqa: E402

OP = re.compile(r"uchyla się|otrzymuje brzmienie|skreśla się", re.I)
TRANS = re.compile(r"zachowuj[eą] moc|stosuje się dotychczasowe przepisy wykonawcze|przepisy wykonawcze wydane na podstawie", re.I)


def block(t, date):
    """The part of an amending act that amends the act dated `date` (whole text if it is a one-act amendment)."""
    m = re.search(rf"Art\. (\d+[a-z]*)\.\s*(?:\d+\.\s*)?W ustawie z dnia {re.escape(date)}", t)
    if not m:
        return t, None
    end = re.search(r"Art\. \d+[a-z]*\.\s*(?:\d+\.\s*)?(?:W ustawie z dnia|Traci moc|Ustawa wchodzi|Przepisy wykonawcze|Dotychczasowe)",
                    t[m.end():])
    return t[m.start(): m.end() + (end.start() if end else 20000)], m.group(1)


def main():
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d1.jsonl")]
    for reg in sys.argv[1:]:
        rd = pf.details(reg)
        since = (rd.get("entryIntoForce") or rd.get("promulgation") or "")[:10]
        for r in (x for x in rows if x["reg"] == reg and x["verdict"] == "basis_unit_repealed"):
            b = pf.details(r["basis"])
            date, _ = title_key(b.get("title", ""))
            art = re.match(r"art:(\w+)", r["detail"]).group(1)
            print(f"===== {reg} since {since} | basis {r['basis']} {r['cite']} ({r['detail']}) | {b.get('title', '')[:80]}")
            cands = sorted((x for x in b.get("references", {}).get("Akty zmieniające", []) if (x.get("date") or "") >= since),
                           key=lambda x: x.get("date") or "")
            for c in cands:
                t = text_of(c["id"])
                blk, n = block(t, date)
                hits = []
                for m in re.finditer(rf"(?:w|W) art\. {art}(?![a-z0-9])|(?<![wW] )art\. {art}(?![a-z0-9])[^.]{{0,40}}(?:otrzymuje brzmienie|uchyla się)|uchyla się art\. [^;]{{0,60}}\b{art}(?![a-z0-9])", blk):
                    seg = blk[m.start(): m.start() + 500]
                    nxt = re.search(r"\b\d+\)\s+(?:w|W) art\. ", seg[10:])
                    seg = seg[: 10 + nxt.start()] if nxt else seg
                    if OP.search(seg):
                        hits.append(re.sub(r"\s+", " ", seg)[:420])
                if not hits:
                    continue
                trans = [re.sub(r"\s+", " ", t[max(0, m.start() - 350): m.end() + 250]) for m in TRANS.finditer(t)
                         if re.search(rf"art\. {art}(?![a-z0-9])", t[max(0, m.start() - 350): m.end() + 250])]
                print(f"  -- {c['id']} {c.get('date')} block=art.{n} | {pf.details(c['id']).get('title', '')[:90]}")
                for h in hits[:3]:
                    print("     OP:", h)
                for s in trans[:2]:
                    print("     TR:", s)


if __name__ == "__main__":
    main()
