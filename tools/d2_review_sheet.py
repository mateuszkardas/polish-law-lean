"""Review sheet of triaged D2/D3 candidates (Qwen verdict dangling/unsure/low-confidence) -> data/flags/d2_review.md.
Grouped by (target act, target article) so one stale reference cited from many places is read once."""
import json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
R = [json.loads(l) for l in open(ROOT / "data/flags/d2_triage.jsonl")]
F = {}
for l in open(ROOT / "data/flags/d2.jsonl"):
    r = json.loads(l); F.setdefault((r["act"], r["unit"], r["cite"]), r)
ttl = {}
for f in (ROOT / "data/cache/eli/list/DU").glob("*.json"):
    for it in json.load(open(f))["items"]:
        ttl[it["ELI"]] = it["title"]
keep = [r for r in R if (r["act"], r["unit"], r["cite"]) in F and (r["verdict"] in ("dangling", "unsure", "error") or (r["confidence"] or 0) < 0.85)]
groups = collections.defaultdict(list)
for r in keep:
    groups[(r["target_act"], r["targets"][0].split("/")[0], tuple(r["states"]))].append(r)
order = sorted(groups, key=lambda k: (-max((g["confidence"] or 0) * (g["verdict"] == "dangling") for g in groups[k]), k))
with open(ROOT / "data/flags/d2_review.md", "w") as fo:
    fo.write(f"# D2/D3 review sheet ({len(keep)} citations, {len(groups)} target articles)\n\n")
    for k in order:
        ta, art, st = k
        fo.write(f"## {ta} {art} [{', '.join(st)}] — {ttl.get(ta, '')[:100]}\n\n")
        for r in groups[k]:
            f = F[(r["act"], r["unit"], r["cite"])]
            c = f["context"]; i = c.find(r["cite"][:12])
            fo.write(f"- [ ] {r['verdict']} {r['confidence']} · {r['act']} `{r['unit']}` → {', '.join(r['targets'][:4])}\n"
                     f"  > …{c[max(0, i - 150):i + 150]}…\n  > Qwen: {r['reason']}\n")
        fo.write("\n")
print(len(keep), len(groups))
