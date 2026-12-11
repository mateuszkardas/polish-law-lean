"""Fetch ELI details of the executive acts of every statute that D7 flagged (gap/zombie/indefinite), so the next
D7 run sees their regulations. D7 only indexes cached regulations; statutes outside the D5 candidate list
(e.g. ustawa o pomocy społecznej) had none cached, which produced false gaps (art. 67 ust. 4 -> DU/2020/1562).

  python tools/d7_prefetch.py      (then rerun tools/d7_preserved.py)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_fetch as pf  # noqa: E402

targets = set()
for l in open(ROOT / "data/flags/d7.jsonl"):
    r = json.loads(l)
    if r["class"].split("?")[0] in ("gap", "zombie", "indefinite"):
        targets.add(r["new_target"])
n = 0
for t in sorted(targets):
    d = pf.details(t)
    for x in (d or {}).get("references", {}).get("Akty wykonawcze", []):
        e = x.get("id", "")
        if not e.startswith("DU/"):
            continue
        if any((ROOT / "data/cache" / b / (e + ".json")).exists() for b in ("eli/act", "eli_extra")):
            continue
        pf.details(e)
        n += 1
print(len(targets), "targets,", n, "executive acts fetched")
