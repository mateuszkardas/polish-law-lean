"""Show D9 claims for an act (and optional unit substring) with the court passages that support them.

Run: uv run --no-project python tools/d9_show.py DU/2011/715 ["art. 5"] [--full]
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import saos

ROOT = Path(__file__).resolve().parent.parent
eli = sys.argv[1]
unit = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else None
full = "--full" in sys.argv
for f in ("d9_verify.jsonl", "d9_verify_b.jsonl", "d9_verify_c.jsonl", "d9_verify_d.jsonl"):
    p = ROOT / "results" / f
    if not p.exists():
        continue
    for l in p.read_text().splitlines():
        r = json.loads(l)
        if r["eli"] != eli:
            continue
        for c, v in zip(r["claims"], r.get("verdicts", [])):
            if unit and unit not in (c.get("units") or ""):
                continue
            print(f"## {c['units']} [{c.get('type')}] {v.get('status')} | sądy: {len(c['ids'])}")
            print("WADA:", c["defect"])
            print("TERAZ:", v.get("units_now"), "|", v.get("quote_now", "")[:400])
            for jid in c["ids"][:4]:
                j = saos.get(int(jid))
                t = saos.text(j)
                print(f"--- {saos.label(j)} (SAOS {jid})")
                for q in c["quotes"]:
                    k = t.find(q[:60])
                    if k >= 0:
                        print("   ", t[max(0, k - (1200 if full else 400)): k + (1500 if full else 600)].replace("\n", " "))
                        break
            print()
