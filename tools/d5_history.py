"""D5 step 4: history of each triaged candidate's executive acts, live or not.

For every D5 candidate kept by the Jev triage (standing / periodic / conditional), collects all executive acts of the
statute (ELI "Akty wykonawcze"), using data/cache/eli/act (in force) and data/cache/eli_extra (the rest, fetched by
tools/eli_extra_fetch.py). Classifies:

  lapsed  a regulation that is no longer in force named this unit (or its ancestor/descendant) as its basis,
          and no live one does: the regulation existed, lapsed and was not reissued;
  noart   a live regulation cites the statute without an article (or unparsable) and its title matches the
          delegation: probably an ELI indexing gap, not a defect;
  never   none of the above.

Writes data/flags/d5_history.jsonl. Output is a work list: every row still has to be read (CLAUDE.md).
"""
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from plcite import parse_cite  # noqa: E402
from d5_titlematch import stems  # noqa: E402

from d5_unimplemented import LIVE, is_live  # noqa: E402
KINDS = {"standing", "periodic", "conditional"}


def load(eli):
    for base in ("data/cache/eli/act", "data/cache/eli_extra"):
        p = ROOT / base / (eli + ".json")
        if p.exists():
            return json.load(open(p))
    return None


def related(a, addr):
    return a == addr or addr.startswith(a + "/") or a.startswith(addr + "/")


def main():
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d5_triage.jsonl")]
    rows = [r for r in rows if r.get("kind") in KINDS]
    out = open(ROOT / "data/flags/d5_history.jsonl", "w")
    counts = {}
    for r in rows:
        act = load(r["act"])
        execs = act.get("references", {}).get("Akty wykonawcze", []) if act else []
        obj = stems(r["text"].split("rozporządzenia", 1)[-1][:350])
        lapsed, noart, missing = [], [], 0
        for x in execs:
            d = load(x["id"])
            if d is None:
                missing += 1
                continue
            live = is_live(d)
            bases = [b for b in d.get("references", {}).get("Podstawa prawna z art.", []) if b["id"] == r["act"]]
            addrs = [a for b in bases for a in parse_cite(b.get("art") or "") if a.startswith(("art:", "par:"))]
            t = stems(d["title"].split(" w sprawie ", 1)[-1])
            score = round(len(obj & t) / len(t), 2) if obj and t else 0.0
            info = {"eli": d["ELI"], "status": d.get("status"), "repeal": d.get("repealDate"),
                    "title": d["title"][:200], "score": score}
            if any(related(a, r["unit"]) for a in addrs):
                if not live:
                    lapsed.append(info)
            elif live and not addrs and score >= 0.25:
                noart.append(info)
        cls = "lapsed" if lapsed else "noart" if noart else "never"
        counts[cls] = counts.get(cls, 0) + 1
        r.update({"history": cls, "lapsed": lapsed, "noart": sorted(noart, key=lambda i: -i["score"])[:5],
                  "exec_missing": missing})
        out.write(json.dumps(r, ensure_ascii=False) + "\n")
    out.close()
    print(counts)


if __name__ == "__main__":
    main()
