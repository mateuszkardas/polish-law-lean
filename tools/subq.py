"""Minimal SubQ client (OpenAI-compatible chat completions) with the budget guard.

Savant 1.4: 4M context, $0.10/1M input, $0.01/1M cached input, $0.50/1M output (release notes, 2026-12).
Every call: budget.guard() with an estimate before, budget.record() with the real usage after.
The key is read with tools/keys.py and never printed.
"""
import json, random, sys, time, urllib.error, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import budget, keys

URL = "https://api.subq.ai/v1/chat/completions"
PRICE = {"subq-savant-1.4": (0.10, 0.01, 0.50)}  # input, cached input, output per 1M tokens


def cost(model, usage):
    pin, pcache, pout = PRICE[model]
    p = usage.get("prompt_tokens", 0)
    c = (usage.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0
    o = usage.get("completion_tokens", 0)
    return ((p - c) * pin + c * pcache + o * pout) / 1e6


def chat(messages, model="subq-savant-1.4", effort="high", max_tokens=32000, note="", retries=4, timeout=3600):
    chars = sum(len(m["content"]) for m in messages if isinstance(m.get("content"), str))
    est = (chars / 2.5) * PRICE[model][0] / 1e6 + max_tokens * PRICE[model][2] / 1e6
    budget.guard("subq", est_usd=est)
    # Streaming (SSE): a long non-streamed request was dropped by the remote end with no response.
    body = json.dumps({"model": model, "messages": messages, "reasoning_effort": effort,
                       "max_tokens": max_tokens, "stream": True,
                       "stream_options": {"include_usage": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": "Bearer " + keys.get("SUBQ_AI_API_KEY"), "Content-Type": "application/json",
        "Accept": "text/event-stream"})
    for k in range(retries + 1):
        content, reasoning, finish, u, done = [], [], None, {}, False
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                for raw in r:
                    line = raw.decode(errors="ignore").strip()
                    if not line.startswith("data:"):
                        continue
                    data = line[5:].strip()
                    if data == "[DONE]":
                        done = True
                        break
                    ev = json.loads(data)
                    if ev.get("usage"):
                        u = ev["usage"]
                    for ch in ev.get("choices") or []:
                        d = ch.get("delta") or {}
                        if d.get("content"):
                            content.append(d["content"])
                        if d.get("reasoning"):
                            reasoning.append(d["reasoning"])
                        if ch.get("finish_reason"):
                            finish = ch["finish_reason"]
            if not done:
                raise ConnectionError("stream ended before [DONE]")
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="ignore")[:500]
            if e.code in (429, 504, 529) and k < retries:
                time.sleep(min(120, 5 * 2 ** k) + random.random() * 3)
                continue
            raise RuntimeError(f"SubQ HTTP {e.code}: {msg}") from None
        except (ConnectionError, OSError) as e:
            # A broken stream may still be billed: record a conservative estimate before retrying.
            got = sum(map(len, content)) + sum(map(len, reasoning))
            budget.record("subq", est - max_tokens * PRICE[model][2] / 1e6 + got / 3 * PRICE[model][2] / 1e6,
                          model=model, note=note + " (broken stream, estimate)")
            if k < retries:
                time.sleep(10 + random.random() * 5)
                continue
            raise
    estimated = not u
    usd = cost(model, u) if u else est
    budget.record("subq", usd, model=model, note=note + (" (no usage, estimate)" if estimated else ""),
                  prompt_tokens=u.get("prompt_tokens"), completion_tokens=u.get("completion_tokens"))
    return {"content": "".join(content), "reasoning": "".join(reasoning), "finish": finish, "usage": u,
            "usd": usd, "estimated": estimated}
