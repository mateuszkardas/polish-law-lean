"""D1: in-force regulations whose statutory basis ("Podstawa prawna z art.") is gone.

Inputs: ELI year lists + details (data/cache/eli), data/acts.jsonl + data/units.jsonl (Lexifina current text).
Output: data/flags/d1.jsonl, one row per (regulation, basis citation) with a verdict:

  basis_act_dead      the statute named as basis is itself not in force per ELI status
  basis_unit_repealed the cited provision exists in the current text but reads "(uchylony)"
  basis_art_missing   the cited article is absent from the current text
  basis_sub_missing   the article exists, a cited ust./pkt/lit. inside it does not
  ok                  all cited units exist and are live
  unverifiable        basis act not in corpus (no current text) or citation unparseable

Every non-ok row is a CANDIDATE. Known innocent explanations (checked later, by code/LLM/human):
transitional provisions keeping regulations in force ("zachowują moc"), current text older than the
regulation (Lexifina 'tj_state'), ISAP metadata typos in the citation, parser misses.
"""
import json, glob, collections, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plcite import parse_cite
from unitindex import UnitIndex

ROOT = Path(__file__).resolve().parent.parent
DEAD = {"uchylony", "uznany za uchylony", "wygaśnięcie aktu", "nieobowiązujący - uchylona podstawa prawna",
        "uchylony wykazem", "nieobowiązujący - przyczyna nieustalona"}
LIVE_REG = {"obowiązujący", "akt posiada tekst jednolity"}


def load_status():
    st = {}
    for f in glob.glob(str(ROOT / "data/cache/eli/list/DU/*.json")):
        for it in json.load(open(f))["items"]:
            st[it["ELI"]] = it
    return st


def load_corpus():
    acts = {}
    for l in open(ROOT / "data/acts.jsonl"):
        a = json.loads(l)
        acts[a["eli"]] = a
    units = collections.defaultdict(dict)  # eli -> addr -> repealed
    for l in open(ROOT / "data/units.jsonl"):
        u = json.loads(l)
        d = units[u["eli"]]
        d[u["addr"]] = d.get(u["addr"], False) or u["repealed"]
    return acts, units


def check_addr(addr: str, umap: dict):
    """-> (verdict, detail). Walks the address from the article down."""
    parts = addr.split("/")
    art = parts[0]
    if art not in umap:
        return "basis_art_missing", art
    for i in range(1, len(parts) + 1):
        a = "/".join(parts[:i])
        if a not in umap:
            # a cited 'par' may be written as 'ust' and vice versa; try the swap before failing
            alt = a.replace("/ust:", "/par:") if "/ust:" in a else a.replace("/par:", "/ust:")
            if alt in umap:
                a = alt
            else:
                return "basis_sub_missing", a
        if umap[a]:
            return "basis_unit_repealed", a
    return "ok", addr


def main():
    status = load_status()
    acts, _ = load_corpus()
    idx = UnitIndex()
    out = ROOT / "data/flags"
    out.mkdir(parents=True, exist_ok=True)
    cnt = collections.Counter()
    n_regs = 0
    with (out / "d1.jsonl").open("w") as fo:
        for f in sorted(glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json"))):
            reg = json.load(open(f))
            if reg.get("type") != "Rozporządzenie" or reg.get("status") not in LIVE_REG:
                continue
            n_regs += 1
            refs = reg.get("references") or {}
            for b in refs.get("Podstawa prawna z art.", []) or [{"id": x["id"], "art": None} for x in refs.get("Podstawa prawna", [])]:
                tid, cite = b["id"], b.get("art")
                tst = status.get(tid, {})
                row = {"reg": reg["ELI"], "reg_title": reg["title"], "reg_promulgation": reg.get("promulgation"),
                       "basis": tid, "basis_title": tst.get("title"), "basis_status": tst.get("status"),
                       "cite": cite}
                if tst.get("status") in DEAD:
                    row["verdict"], row["detail"] = "basis_act_dead", tst.get("status")
                elif not idx.has_text(tid):
                    row["verdict"], row["detail"] = "unverifiable", "no text for basis act"
                else:
                    a = acts.get(tid, {})
                    row["basis_tj_state"] = a.get("tj_state")
                    row["text_source"] = idx.source(tid)
                    addrs = parse_cite(cite) if cite else []
                    if not addrs:
                        row["verdict"], row["detail"] = "unverifiable", "citation not parsed"
                    else:
                        res = [idx.lookup(tid, x) for x in addrs]
                        bad = [r for r in res if r[0] != "live"]
                        row["n_cited"], row["n_bad"] = len(res), len(bad)
                        if not bad:
                            row["verdict"], row["detail"] = "ok", addrs[0]
                        else:
                            st, at = bad[0]
                            row["verdict"] = {"repealed": "basis_unit_repealed", "missing": "basis_unit_missing",
                                              "absent_newer": "basis_unit_dropped", "repealed_gap": "basis_unit_gap"}.get(st, st)
                            row["detail"] = at
                cnt[row["verdict"]] += 1
                fo.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"regulations in force checked: {n_regs}")
    for k, v in cnt.most_common():
        print(f"  {k:22s} {v}")


if __name__ == "__main__":
    main()
