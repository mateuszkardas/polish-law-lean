"""Spend ledger with hard caps per provider (owner decision 2026-12-10).

Usage in code:
    from budget import guard, record
    guard("subq", est_usd=0.01)          # raises BudgetExceeded before a call
    record("subq", usd, model=..., note=...)
CLI: python tools/budget.py  -> summary
"""
import json, time, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "data" / "spend.jsonl"
CAPS = {"openrouter": 10.0, "typesafe": 15.0, "subq": 60.0}  # subq: owner 13.12.2026: panel still shows 15 $ after ~13.7 $ of estimates (promo); the API itself refuses when the real balance ends


class BudgetExceeded(RuntimeError):
    pass


def spent() -> dict:
    tot = {k: 0.0 for k in CAPS}
    if LEDGER.exists():
        for line in LEDGER.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                tot[r["provider"]] = tot.get(r["provider"], 0.0) + float(r["usd"])
    return tot


def guard(provider: str, est_usd: float = 0.0) -> None:
    s = spent().get(provider, 0.0)
    if s + est_usd > CAPS[provider]:
        raise BudgetExceeded(f"{provider}: spent {s:.4f} + est {est_usd:.4f} > cap {CAPS[provider]}")


def record(provider: str, usd: float, **meta) -> None:
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a") as f:
        f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "provider": provider, "usd": usd, **meta}) + "\n")


if __name__ == "__main__":
    s = spent()
    for k, cap in CAPS.items():
        print(f"{k:11s} {s.get(k,0):8.4f} / {cap:.2f} $")
