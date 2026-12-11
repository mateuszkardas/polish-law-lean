"""D5: statutory authorisations to issue a regulation with no regulation in force issued under them.

Delegation units: live units of in-force base statutes (data/units_pdf.jsonl) whose text says that an organ
"określi / ustali / wyda / wprowadzi … w drodze rozporządzenia". Obligatory unless the verb is governed by
"może / mogą" (fakultatywne). Implemented: some in-force regulation lists the unit (or its ancestor / descendant)
in ELI "Podstawa prawna z art." (data/cache/eli/act/DU/*/*.json, all regulations cached).

Not a verdict: a delegation may be fresh (regulation still being drafted), served by a regulation that ELI
indexes with a different article, or spent. Every candidate that goes into results/ is read by hand.

Output: data/flags/d5.jsonl, summary on stdout.

  python tools/d5_unimplemented.py
"""
import collections, glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite  # noqa: E402
from d2_refs import AMEND_OP, AMEND_LEADIN, SPENT  # noqa: E402

LIVE = {"obowiązujący", "akt posiada tekst jednolity"}
AMENDING_REG = re.compile(r" zmieniające |w sprawie zmiany ")


def is_live(d):
    """In force for D5. "akt objęty tekstem jednolitym" is almost always an amending regulation merged into a
    consolidated text (ISAP keeps it IN_FORCE); it counts only when it is not amending (DU/2007/707).
    "akt jednorazowy" in force counts too."""
    st = d.get("status")
    if st == "akt jednorazowy" and d.get("inForce", "IN_FORCE") == "IN_FORCE":
        return True  # e.g. yearly RM regulations, exam-board pay (DU/2026/1635): the delegation was used
    return st in LIVE or (st == "akt objęty tekstem jednolitym" and not AMENDING_REG.search(d.get("title", "")))
VERB = r"(?:określi|określą|ustali|ustalą|wyda|wydadzą|wprowadzi|wprowadzą|nada|nadadzą|ustanowi|ustanowią)"
DELEG = re.compile(rf"(?:(może|mogą)\s+(?:\w+\s+){{0,3}})?\b(?:{VERB}|określić|ustalić|wydać|wprowadzić|nadać|ustanowić)\b[^.;]{{0,200}}?w drodze rozporządze[nń]")
AMENDING = re.compile(r"^(?:Ustawa|ustawa) z dnia .{0,40}o zmianie|^o zmianie", re.I)


def norm(addr):
    # ELI uses 'par. 1' for '§ 1' in some entries; parse_cite already maps § -> par
    return addr


def main():
    meta = {}
    regs_by_basis = collections.defaultdict(set)   # (statute ELI, unit addr) -> regulation ELIs
    n = collections.Counter()
    # eli_extra = executive acts outside the in-force list fetch (eli_extra_fetch.py); a few are live
    # with a status the list fetch skipped (DU/2007/707: base act marked "akt objęty tekstem jednolitym")
    for f in (glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json"))
              + glob.glob(str(ROOT / "data/cache/eli_extra/DU/*/*.json"))):
        d = json.load(open(f))
        eli = d.get("ELI") or "DU/" + "/".join(Path(f).with_suffix("").parts[-2:])
        meta[eli] = d
        if d.get("type") != "Rozporządzenie" or not is_live(d):
            continue
        for b in d.get("references", {}).get("Podstawa prawna z art.", []):
            addrs = [a for a in parse_cite(b.get("art") or "") if a.startswith(("art:", "par:"))]
            if not addrs:
                n["basis-unparsed"] += 1
            for a in addrs:
                regs_by_basis[(b["id"], a)].add(eli)

    def implemented(act, addr):
        hits = set()
        for (bact, a), rs in regs_by_basis.items():
            if bact != act:
                continue
            if a == addr or addr.startswith(a + "/") or a.startswith(addr + "/"):
                hits |= rs
        return hits

    by_act = collections.defaultdict(list)
    for l in open(ROOT / "data/units_pdf.jsonl"):
        u = json.loads(l)
        if u["repealed"] or not u["text"] or not u["addr"].startswith("art:"):
            continue
        by_act[u["eli"]].append(u)
    out = open(ROOT / "data/flags/d5.jsonl", "w")
    for act, units in by_act.items():
        d = meta.get(act, {})
        if d.get("type") != "Ustawa" or not is_live(d) or AMENDING.search(d.get("title", "")):
            continue
        n["statutes"] += 1
        # provisions of this act that amend other acts quote the other act's text: not delegations of this act
        amending_arts = {u["addr"].split("/")[0] for u in units if AMEND_LEADIN.search(u["text"] or "")}
        # temporary articles: some paragraph of the article opens with 'Do czasu …' / 'Do dnia 1 stycznia 2024 r. …'
        # (e.g. ZSEE art. 124, PASC art. 144); a delegation inside such an article is likely spent
        temp_arts = {u["addr"].split("/")[0] for u in units
                     if re.match(r"\s*Do (czasu|dnia \d{1,2} \w+ \d{4} r\.)", u["text"] or "")}
        kids = collections.defaultdict(list)
        for u in units:
            parent = u["addr"].rsplit("/", 1)[0]
            if "/" in u["addr"]:
                kids[parent].append(u["text"] or "")
        for u in units:
            text = re.sub(r"\s+", " ", u["text"])
            if text.rstrip().endswith(":"):
                # 'określi, w drodze rozporządzenia:' - the subject is in the points below
                text = text + " " + " ".join(re.sub(r"\s+", " ", k) for k in kids.get(u["addr"], []))
            if u["addr"].split("/")[0] in amending_arts or AMEND_OP.search(text) or "„" in text:
                continue
            spent = (bool(SPENT.search(text)) or bool(re.search(r"po raz pierwszy|w terminie do dnia \d", text))
                     or u["addr"].split("/")[0] in temp_arts)
            m = DELEG.search(text)
            if not m:
                continue
            optional = bool(m.group(1)) or bool(re.search(r"\bmoże\b[^.;]{0,60}w drodze rozporządze", text))
            if u.get("mark") == "future":   # ISAP <...>: wording not yet in force (e.g. stowarzyszenia art. 9a, 2028)
                n["future-wording"] += 1
                continue
            n["deleg-optional" if optional else "deleg-obligatory"] += 1
            regs = implemented(act, u["addr"])
            if regs:
                n["implemented"] += 1
                continue
            art = u["addr"].split("/")[0]
            same_art = sorted({r for (bact, a), rs in regs_by_basis.items() if bact == act and a.split("/")[0] == art for r in rs})
            tier = "B" if same_art else "A"   # B: a regulation cites another unit of the same article (renumbering?)
            n[f"unimplemented-{'optional' if optional else 'obligatory'}-{tier}"] += 1
            out.write(json.dumps({"act": act, "act_title": d.get("title", ""), "act_in_force": d.get("entryIntoForce"),
                                  "unit": u["addr"], "optional": optional, "spent": spent, "tier": tier, "same_article_regs": same_art[:10], "mark": u.get("mark"),
                                  "text": text[:600]},
                                 ensure_ascii=False) + "\n")
    out.close()
    print(dict(n))


if __name__ == "__main__":
    main()
