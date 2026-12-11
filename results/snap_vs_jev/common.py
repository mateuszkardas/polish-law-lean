"""Shared transport for the Snap vs Jev comparison: same state, same questions, per-call latency/tokens."""
import json, os, random, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

import budget, keys  # noqa
import jevlib  # noqa  (question builders + model name + price)

JEV = dict(url="https://api.typesafe.ai/v1/systemone", model=jevlib.MODEL, key="TYPESAFE_AI_API_KEY",
           price=jevlib.PRICE_PER_M_INPUT, provider="typesafe", rps=15)
SNAP = dict(url="https://api.subq.ai/v1/systemone", model="subq-snap-1.3", key="SUBQ_AI_API_KEY",
            price=0.0, provider="subq", rps=3)
_lock = threading.Lock()
_next = {"typesafe": 0.0, "subq": 0.0}
JEV_SPEND_CAP = 0.30  # total new Jev spend for this study
_jev_spent = [sum(json.loads(l)["usd"] for l in open(ROOT / "data/spend.jsonl")
                  if '"typesafe"' in l and '"note": "snapjev' in l)]


def _throttle(cfg):
    with _lock:
        now = time.monotonic()
        slot = max(now, _next[cfg["provider"]])
        _next[cfg["provider"]] = slot + 1.0 / cfg["rps"]
    if slot > now:
        time.sleep(slot - now)


def call(cfg, state, questions, retries=6, timeout=600):
    body = json.dumps({"model": cfg["model"], "state": state, "questions": questions}, ensure_ascii=False).encode()
    key = keys.get(cfg["key"])
    delay, n429, t0 = 2.0, 0, None
    for attempt in range(retries + 1):
        _throttle(cfg)
        req = urllib.request.Request(cfg["url"], data=body, method="POST",
                                     headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        t0 = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = json.load(r)
            lat = time.monotonic() - t0
            u = d.get("usage", {})
            return {"answers": d["answers"], "in_tok": u.get("input_tokens", 0), "latency": lat,
                    "retries": attempt, "n429": n429, "error": None}
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code == 429:
                n429 += 1
            if e.code in (429, 500, 502, 503, 504, 529) and attempt < retries:
                time.sleep(delay + random.random() * delay)
                delay *= 2
                continue
            return {"answers": {}, "in_tok": 0, "latency": time.monotonic() - t0, "retries": attempt,
                    "n429": n429, "error": f"HTTP {e.code}: {msg}"}
        except Exception as e:  # noqa: BLE001
            if attempt < retries:
                time.sleep(delay + random.random() * delay)
                delay *= 2
                continue
            return {"answers": {}, "in_tok": 0, "latency": time.monotonic() - t0, "retries": attempt,
                    "n429": n429, "error": f"net: {e}"[:300]}


def run_many(cfg, states, questions, note, workers=None, qs_per_item=None):
    """states: list; questions: dict, or None with qs_per_item(i) -> dict. Records spend. Returns list of results."""
    workers = workers or (16 if cfg is JEV else 2)
    est_chars = sum(len(json.dumps(s, ensure_ascii=False)) for s in states)
    if cfg is JEV:
        est = est_chars / 3.0 / 1e6 * cfg["price"] * 1.3
        assert _jev_spent[0] + est < JEV_SPEND_CAP, f"Jev study cap: {_jev_spent[0]:.4f}+{est:.4f}"
        budget.guard("typesafe", est_usd=est)
    else:
        budget.guard("subq", est_usd=0.0)

    def one(i):
        q = questions if questions is not None else qs_per_item(i)
        r = call(cfg, states[i], q)
        if cfg is SNAP:  # per call, like tools/snap.py
            budget.record("subq", 0.0, model=cfg["model"], note=note, prompt_tokens=r["in_tok"], completion_tokens=0)
        return r

    t0 = time.monotonic()
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(one, range(len(states))))
    wall = time.monotonic() - t0
    tok = sum(r["in_tok"] for r in res)
    if cfg is JEV:
        cost = tok / 1e6 * cfg["price"]
        _jev_spent[0] += cost
        budget.record("typesafe", cost, model=cfg["model"], note=note + f" {len(states)} req")
    errs = sum(1 for r in res if r["error"])
    print(f"[{cfg['provider']}] {note}: {len(states)} req, {tok} tok, wall {wall:.1f}s, errors {errs}", file=sys.stderr)
    return res, wall


def save(name, obj):
    (HERE / "raw").mkdir(exist_ok=True)
    with open(HERE / "raw" / name, "w") as f:
        json.dump(obj, f, ensure_ascii=False)


def load_set(name):
    return [json.loads(l) for l in open(HERE / "sets" / name)]
