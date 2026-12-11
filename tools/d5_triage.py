"""D5 triage with Jev (TypeSafe): what kind of authorisation is each unimplemented delegation?

Input data/flags/d5_ranked.jsonl (obligatory, not spent, tier A, title score < 0.34 by default: --all for every row).
One choice question per item. Jev only sorts; every candidate reported in results/ is read by hand.
Output data/flags/d5_triage.jsonl. Spend recorded via tools/budget.py.

  python tools/d5_triage.py [--all]
"""
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # vendored tools/jevlib.py
import keys, budget  # noqa: E402
os.environ.setdefault("TYPESAFE_AI_API_KEY", keys.get("TYPESAFE_AI_API_KEY"))
import jevlib  # noqa: E402
from jevlib import batch, choice, prob, value  # noqa: E402

Q = {
    "kind": choice(
        "`provision` is a provision of the Polish statute `act_title` (in force since `act_in_force`). It authorises an "
        "authority to issue a regulation (rozporządzenie). Which describes the authorisation best?",
        {
            "standing": "a standing duty: the regulation is meant to exist permanently while the statute is in force",
            "periodic": "the regulation must be issued again periodically (every year, for each period, each auction etc.)",
            "conditional": "the regulation is issued only if some event or condition occurs (an EU act, an emergency, a request, "
                           "a decision of another body, exceeding a threshold)",
            "one_off": "a one-off or time-limited regulation, or one serving a transition, a past programme or a process that "
                       "is clearly finished",
            "none": "the provision does not authorise issuing a regulation",
        }),
}


def main():
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d5_ranked.jsonl")]
    if "--all" not in sys.argv:
        rows = [r for r in rows if not r["optional"] and not r["spent"] and r["tier"] == "A" and r["best_score"] < 0.34]
    est = sum(len(r["text"]) + len(r["act_title"]) + 400 for r in rows) / 3.5 / 1e6 * jevlib.PRICE_PER_M_INPUT * 1.5
    budget.guard("typesafe", est_usd=est)
    before = jevlib._usage["input_tokens"]
    res = batch(rows, Q, state=lambda r: {"act_title": r["act_title"], "act_in_force": r["act_in_force"],
                                          "provision": r["text"]})
    cost = (jevlib._usage["input_tokens"] - before) / 1e6 * jevlib.PRICE_PER_M_INPUT
    budget.record("typesafe", cost, model="jev-latest", note=f"d5_triage {len(rows)} items")
    with open(ROOT / "data/flags/d5_triage.jsonl", "w") as out:
        for r in res:
            it = dict(r["item"])
            if r.get("error"):
                it["kind"], it["p_standing"] = "error", None
            else:
                it["kind"] = value(r["answers"], "kind")
                it["p_standing"] = round(prob(r["answers"], "kind", "standing"), 3)
            out.write(json.dumps(it, ensure_ascii=False) + "\n")
    print(jevlib.usage_report(), file=sys.stderr)


if __name__ == "__main__":
    main()
