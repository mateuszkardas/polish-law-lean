"""D9 on administrative courts: passages from the JuDDGES/pl-nsa-enriched dump (CBOSA, NSA + WSA, CC BY 4.0).

The dump replaces fetching CBOSA (its robots.txt disallows search). Download (gitignored):
  uvx --from huggingface_hub hf download JuDDGES/pl-nsa-enriched --repo-type dataset \
      --include "data/train-*" --local-dir data/juddges/pl-nsa-enriched
Then:
  python tools/d9_nsa.py cut                  -> data/d9/passages_nsa.jsonl (newest judgments first)
  D9_TAG=_nsa python tools/d9_mine.py snap    -> results/d9_snap_nsa.jsonl
  D9_TAG=_nsa python tools/d9_mine.py extract -> results/d9_claims_nsa.jsonl
  python tools/d9_verify.py claims=results/d9_claims_nsa.jsonl out=results/d9_verify_nsa.jsonl
The dump is read as data only (pyarrow), never executed.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from d9_mine import TRIG, DATA  # noqa: E402

SRC = ROOT / "data" / "juddges" / "pl-nsa-enriched" / "data"
COLS = ["judgment_id", "docket_number", "judgment_type", "judgment_date", "thesis", "reasons_for_judgment"]


def spans_of(t, width, limit):
    spans = []
    for m in TRIG.finditer(t):
        s, e = max(0, m.start() - width * 2 // 3), min(len(t), m.end() + width // 3)
        if spans and s <= spans[-1][1]:
            spans[-1][1] = max(spans[-1][1], e)
        else:
            spans.append([s, e])

    def strength(sp):
        return sum(1 for m in TRIG.finditer(t[sp[0]:sp[1]]) if not m.group(0).lower().startswith("racjonaln"))
    scored = [(strength(sp), sp) for sp in spans]
    scored = [x for x in scored if x[0] > 0]  # boilerplate "racjonalny ustawodawca" alone is not enough
    scored.sort(key=lambda x: -x[0])
    keep = sorted(sp for _, sp in scored[:limit])
    return [t[a:b] for a, b in keep], sum(x[0] for x in scored)


def one_file(args):
    path, width, limit = args
    import pyarrow.parquet as pq
    out = []
    pf = pq.ParquetFile(path)
    for rg in range(pf.num_row_groups):
        for r in pf.read_row_group(rg, columns=COLS).to_pylist():
            t = (r["thesis"] or "") + "\n\n" + (r["reasons_for_judgment"] or "")
            if len(t) < 200:
                continue
            ps, strength = spans_of(t, width, limit)
            if not ps:
                continue
            d = r["judgment_date"].date().isoformat() if r["judgment_date"] else ""
            out.append({"id": "nsa" + r["judgment_id"].replace("/doc/", ":"),
                        "label": f'{r["judgment_type"]} z {d}, {r["docket_number"]}',
                        "court": "ADMINISTRATIVE", "date": d, "strength": strength, "passages": ps})
    return out


KIO = ROOT / "data" / "juddges" / "uzp-kio" / "data"  # PiotrSty/uzp-orzeczenia-pl (KIO rulings, official documents)
MONTHS = {m: i + 1 for i, m in enumerate(["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca",
                                          "sierpnia", "września", "października", "listopada", "grudnia"])}


def one_file_kio(args):
    import re
    import pyarrow.parquet as pq
    path, width, limit = args
    out = []
    for r in pq.read_table(path, columns=["id", "text"]).to_pylist():
        t = r["text"] or ""
        ps, strength = spans_of(t, width, limit)
        if not ps:
            continue
        sy = re.search(r"Sygn\.\s*akt:?\s*([^\n]+)", t)
        dm = re.search(r"(\d{1,2})\s+(" + "|".join(MONTHS) + r")\s+(\d{4})", t[:600])
        d = f"{dm.group(3)}-{MONTHS[dm.group(2)]:02d}-{int(dm.group(1)):02d}" if dm else ""
        out.append({"id": "kio:" + r["id"].rsplit("_", 1)[-1],
                    "label": f'Orzeczenie KIO z {d}, {sy.group(1).strip()[:60] if sy else r["id"]}',
                    "court": "KIO", "date": d, "strength": strength, "passages": ps})
    return out


COURT = ROOT / "data" / "juddges" / "pl-court-enriched" / "data"  # JuDDGES/pl-court-raw-enriched (Portal Orzeczeń)


def one_file_court(args):
    import pyarrow.parquet as pq
    path, width, limit = args
    seen = set(json.loads((DATA / "saos_seen.json").read_text()))  # judgments already mined through SAOS
    out = []
    pf = pq.ParquetFile(path)
    for rg in range(pf.num_row_groups):
        for r in pf.read_row_group(rg, columns=["_id", "signature", "date", "court_name", "text"]).to_pylist():
            d = r["date"].date().isoformat() if hasattr(r["date"], "date") else str(r["date"] or "")[:10]
            sig = (r["signature"] or "").strip()
            if f"{sig}|{d}" in seen:
                continue
            ps, strength = spans_of(r["text"] or "", width, limit)
            if not ps:
                continue
            out.append({"id": "pos:" + str(r["_id"]), "label": f'{r["court_name"]}, {d}, {sig}',
                        "court": "COMMON", "date": d, "strength": strength, "passages": ps})
    return out


def cut(width=2400, limit=3, workers=24, src="nsa"):
    base, pat, fn = {"nsa": (SRC, "train-*.parquet", one_file), "kio": (KIO, "train-*.parquet", one_file_kio),
                     "court": (COURT, "*.parquet", one_file_court)}[src]
    files = sorted(base.glob(pat))
    print(len(files), "files", flush=True)
    rows = []
    with ProcessPoolExecutor(int(workers)) as ex:
        for k, res in enumerate(ex.map(fn, [(f, int(width), int(limit)) for f in files])):
            rows += res
            if k % 10 == 0:
                print(k, len(rows), flush=True)
    rows.sort(key=lambda r: r["date"], reverse=True)
    with (DATA / f"passages_{src}.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(len(rows), "judgments with passages", flush=True)


if __name__ == "__main__":
    kw = dict(a.split("=", 1) for a in sys.argv[2:])
    {"cut": cut}[sys.argv[1]](**kw)
