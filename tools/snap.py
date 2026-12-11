"""SubQ Snap 1.3 (decision model) client with the budget guard.

POST https://api.subq.ai/v1/systemone, model subq-snap-1.3, context 384k tokens, 1-256 questions per request,
question types noul / choice / score (docs.subq.ai/endpoints/decisions-api, read 2026-12-11).
Pricing: listed as "Free" on docs.subq.ai models page (promotion until 13.12.2026 per Artificial Analysis);
every call is still recorded in the ledger with usd=0 and its input tokens, so usage is visible.
The key is read with tools/keys.py and never printed.
"""
import json, sys, time, urllib.error, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import budget, keys

URL = "https://api.subq.ai/v1/systemone"
MODEL = "subq-snap-1.3"
PRICE_IN = 0.0  # $/1M input tokens while free; set a real price here when the promotion ends


def noul(q, yes=None, no=None):
    d = {"type": "noul", "instructions": q}
    if yes or no:
        d["criteria"] = {"true": yes or "", "false": no or ""}
    return d


def choice(q, options):
    return {"type": "choice", "instructions": q, "criteria": options}


def score(q, levels):
    return {"type": "score", "instructions": q, "criteria": levels}


def decide(state, questions, note="", retries=4, timeout=600):
    """state: str/dict/list; questions: {name: question}. Returns the answers dict."""
    assert 1 <= len(questions) <= 256
    est = len(json.dumps(state, ensure_ascii=False)) / 2.5 * PRICE_IN / 1e6
    budget.guard("subq", est_usd=est)
    body = json.dumps({"model": MODEL, "state": state, "questions": questions}, ensure_ascii=False).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": "Bearer " + keys.get("SUBQ_AI_API_KEY"), "Content-Type": "application/json"})
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(5 * 2 ** attempt)
                continue
            raise RuntimeError(f"snap HTTP {e.code}: {msg}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt < retries:
                time.sleep(5 * 2 ** attempt)
                continue
            raise
    u = d.get("usage", {})
    budget.record("subq", u.get("input_tokens", 0) * PRICE_IN / 1e6, model=MODEL, note=note,
                  prompt_tokens=u.get("input_tokens"), completion_tokens=u.get("output_tokens"))
    return d["answers"]


if __name__ == "__main__":
    a = decide("Art. 1. Ustawa wchodzi w życie z dniem ogłoszenia.",
               {"eif": noul("Does `state` contain an entry-into-force provision?")}, note="snap smoke")
    print(a)
