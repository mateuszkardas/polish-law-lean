"""D6 wave 5: second-judge triage of Savant's indications with SubQ Snap 1.3 (whole statute as state).

For every act: state = {act_text, indications[]}; per indication three typed questions:
  real   noul   the claimed defect is real in the current text
  spent  noul   the citing provision is transitional / one-off / entry-into-force / already expired
  kind   choice substantive | minor_slip | not_a_defect | unclear
Snap is a pointer, not evidence: its scores only order the human (Claude) reading.

  python tools/d6_snap_triage.py run [--only-unseen] [--limit N]   -> results/d6_wave5_snap.jsonl (resumable)
  python tools/d6_snap_triage.py rank                               -> ranked unread list on stdout
"""
import json, os, re, sys, glob
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import snap  # noqa: E402

IN = ROOT / "results/d6_wave5.jsonl"
OUT = ROOT / "results/d6_wave5_snap.jsonl"
SEEN = ROOT / "results/d6_wave5_seen.json"
MAX_CHARS = 850_000  # ~384k-token window with margin for Polish text
PER_REQ = 80          # 3 questions each, <= 256


def key(r):
    return r["eli"] + "|" + r["units"][0]


def load_text(eli):
    stem = eli.replace("/", "-")
    f = ROOT / f"data/cache/d6text/{stem}.txt"
    if f.exists():
        t = f.read_text()
    else:
        fs = sorted(glob.glob(str(ROOT / f"data/cache/pdf/{stem}-U.pdf")))
        if not fs:
            return None
        import pymupdf
        t = " ".join(p.get_text() for p in pymupdf.open(fs[0]))
    return re.sub(r"\s+", " ", t)


def questions(i):
    ref = f"indication {i} in `indications`"
    return {
        f"real_{i}": snap.noul(
            f"Read {ref} (its `units`, `quotes` and `why`) and check it against `act_text`. "
            "Is the claimed defect real in the current text: the cited unit is missing, repealed, or its content "
            "clearly does not match what the citing provision needs, or the numbers/terms really conflict?",
            yes="the defect is real as described", no="the citing provision is correct or the claim misreads the text"),
        f"spent_{i}": snap.noul(
            f"Is the citing provision of {ref} (its first unit) a transitional, one-off, first-composition, "
            "entry-into-force or time-limited provision whose effect is already exhausted as of December 2026?"),
        f"kind_{i}": snap.choice(
            f"How should {ref} be classified?",
            {"substantive": "a real defect that changes who must do what, a sanction, a deadline or a right",
             "minor_slip": "a real but harmless drafting slip; the intended unit is obvious",
             "not_a_defect": "the reference or wording is correct; the indication is wrong",
             "unclear": "cannot be decided from the text"}),
    }


def job(eli, rows):
    t = load_text(eli)
    if t is None:
        return [dict(key=key(r), error="no text") for r in rows]
    trunc = len(t) > MAX_CHARS
    out = []
    for s in range(0, len(rows), PER_REQ):
        part = rows[s:s + PER_REQ]
        state = {"act": eli, "act_text": t[:MAX_CHARS],
                 "indications": [dict(i=i, type=r["type"], units=r["units"], quotes=r["quotes"], why=r["why"])
                                 for i, r in enumerate(part)]}
        qs = {}
        for i in range(len(part)):
            qs.update(questions(i))
        try:
            a = snap.decide(state, qs, note=f"d6w5 snap {eli}")
        except Exception as e:  # noqa: BLE001
            out += [dict(key=key(r), error=str(e)[:300]) for r in part]
            continue
        for i, r in enumerate(part):
            k = a[f"kind_{i}"]
            out.append(dict(key=key(r), eli=eli, truncated=trunc, real=a[f"real_{i}"]["noul"],
                            spent=a[f"spent_{i}"]["noul"], kind=k["choice"], kind_p=k["probabilities"]))
    return out


def run(only_unseen, limit):
    rows = [json.loads(l) for l in IN.open()]
    seen = set(json.load(SEEN.open()))
    done = set()
    if OUT.exists():
        done = {json.loads(l)["key"] for l in OUT.open() if '"error"' not in l}
    todo = [r for r in rows if key(r) not in done and (not only_unseen or key(r) not in seen)]
    by = {}
    for r in todo:
        by.setdefault(r["eli"], []).append(r)
    items = list(by.items())[:limit] if limit else list(by.items())
    print(f"{len(todo)} indications in {len(items)} acts to judge", flush=True)
    with ThreadPoolExecutor(2) as ex, OUT.open("a") as f:
        for n, res in enumerate(ex.map(lambda kv: job(*kv), items), 1):
            for x in res:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
            f.flush()
            errs = sum(1 for x in res if "error" in x)
            print(f"{n}/{len(items)} {res[0]['key'].split('|')[0]} {len(res)} rows{' ERR ' + str(errs) if errs else ''}",
                  flush=True)


def rank():
    rows = {key(json.loads(l)): json.loads(l) for l in IN.open()}
    seen = set(json.load(SEEN.open()))
    j = [json.loads(l) for l in OUT.open() if '"error"' not in l]
    j = [x for x in j if x["key"] not in seen]
    j.sort(key=lambda x: -(x["real"] * (1 - x["spent"])))
    for x in j:
        r = rows[x["key"]]
        print(f'{x["real"]*(1-x["spent"]):.2f} real={x["real"]:.2f} spent={x["spent"]:.2f} {x["kind"]:13} '
              f'{r["type"]:9} {x["key"]} {r["units"][1:3]}')


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "run":
        lim = int(a[a.index("--limit") + 1]) if "--limit" in a else 0
        run("--only-unseen" in a, lim)
    elif a and a[0] == "rank":
        rank()
    else:
        print(__doc__)
