"""Snap on the 876 production D1c pairs (data/flags/d1c_jev.jsonl, Jev run of 10.12). No labels: agreement only."""
import json, sys
from common import SNAP, run_many, save, ROOT
sys.path.insert(0, str(ROOT / "tools"))
import d1_semantic as D1  # noqa

rows = [json.loads(l) for l in open(ROOT / "data/flags/d1c_jev.jsonl")]
states = [{"provision": r["provision"], "regulation_title": r["reg_title"]} for r in rows]
res, wall = run_many(SNAP, states, D1.Q, note="snapjev d1 prod876 snap")
save("d1_prod_snap.json", {"wall": wall, "rows": [{"reg": r["reg"], "basis": r["basis"], "addr": r["addr"],
      "p_jev": r["p_auth"], "p": (x["answers"].get("auth") or {}).get("noul"), "latency": x["latency"],
      "in_tok": x["in_tok"], "error": x["error"]} for r, x in zip(rows, res)]})
