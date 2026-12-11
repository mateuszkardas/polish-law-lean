"""Minimal client + helpers for TypeSafe Jev (System One model). Stdlib only.

Import from an ad-hoc script:
    import sys; sys.path.insert(0, "tools")
    from jevlib import ask, batch, noul, choice, score, top, value, windows, git_hunks, usage_report

Key comes from $TYPESAFE_AI_API_KEY. Jev returns typed judgments (noul/choice/score),
never text. Keep counting, dates and exact rules in code.
"""
from __future__ import annotations

import json
import os
import random
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, Iterable

API_URL = "https://api.typesafe.ai/v1/systemone"
MODEL = os.environ.get("JEV_MODEL", "jev-latest")
PRICE_PER_M_INPUT = 0.042  # USD per 1M input tokens; output tokens are free
MAX_RPS = 18  # account limit is 1200 req/min; stay a bit under

# ---------------------------------------------------------------- questions


def noul(instructions: Any, true: str | None = None, false: str | None = None) -> dict:
    """Yes/no. Answer value = probability of yes (0..1)."""
    q: dict = {"type": "noul", "instructions": instructions}
    if true or false:
        q["criteria"] = {k: v for k, v in (("true", true), ("false", false)) if v}
    return q


def choice(instructions: Any, options: dict | list) -> dict:
    """Pick one of options (<=255). options: {key: description} or [key, ...].
    Add a 'none' / 'other' option when nothing may fit."""
    crit = options if isinstance(options, dict) else {o: o for o in options}
    return {"type": "choice", "instructions": instructions, "criteria": crit}


def score(instructions: Any, levels: list) -> dict:
    """Ordered levels low->high (2..10). Describe concrete situations, not intensities.
    Answer value = expected level index (0..len-1); value(norm=True) gives 0..1."""
    return {"type": "score", "instructions": instructions, "criteria": levels}


# ---------------------------------------------------------------- transport

_usage = {"requests": 0, "input_tokens": 0, "output_tokens": 0, "errors": 0}
_lock = threading.Lock()
_next_slot = [0.0]


def _throttle() -> None:
    with _lock:
        now = time.monotonic()
        slot = max(now, _next_slot[0])
        _next_slot[0] = slot + 1.0 / MAX_RPS
    if slot > now:
        time.sleep(slot - now)


class JevError(RuntimeError):
    pass


def ask(state: Any, questions: dict, model: str | None = None, retries: int = 6, timeout: float = 60) -> dict:
    """One request: one state, many questions (evaluated in parallel server-side).
    Returns the `answers` map {qid: answer}."""
    key = os.environ.get("TYPESAFE_AI_API_KEY")
    if not key:
        raise JevError("TYPESAFE_AI_API_KEY is not set")
    body = json.dumps({"model": model or MODEL, "state": state, "questions": questions}).encode()
    delay = 1.0
    for attempt in range(retries + 1):
        _throttle()
        req = urllib.request.Request(
            API_URL,
            data=body,
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read())
            u = data.get("usage", {})
            with _lock:
                _usage["requests"] += 1
                _usage["input_tokens"] += u.get("input_tokens", 0)
                _usage["output_tokens"] += u.get("output_tokens", 0)
            return data["answers"]
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code in (429, 500, 502, 503, 504, 529) and attempt < retries:
                time.sleep(delay + random.random() * delay)
                delay *= 2
                continue
            raise JevError(f"HTTP {e.code}: {detail}") from None
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < retries:
                time.sleep(delay + random.random() * delay)
                delay *= 2
                continue
            raise JevError(f"network: {e}") from None
    raise JevError("unreachable")


def batch(
    items: Iterable[Any],
    questions: dict,
    state: Callable[[Any], Any] | None = None,
    workers: int = 16,
    model: str | None = None,
    progress: bool = True,
) -> list[dict]:
    """Ask the same questions about many items in parallel.
    state(item) builds the state (default: the item itself).
    Returns [{"item", "answers", "error"}] in input order; failures don't abort the batch."""
    items = list(items)
    build = state or (lambda x: x)
    done = [0]

    def run(it: Any) -> dict:
        try:
            res = {"item": it, "answers": ask(build(it), questions, model=model), "error": None}
        except Exception as e:  # keep going; caller sees per-item error
            with _lock:
                _usage["errors"] += 1
            res = {"item": it, "answers": {}, "error": str(e)}
        if progress and len(items) >= 20:
            with _lock:
                done[0] += 1
                if done[0] % max(1, len(items) // 10) == 0 or done[0] == len(items):
                    print(f"[jev] {done[0]}/{len(items)}", file=sys.stderr)
        return res

    with ThreadPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(run, items))


# ---------------------------------------------------------------- reading answers


def value(answers: dict, qid: str, norm: bool = False) -> Any:
    """noul -> P(yes); score -> expected level (norm=True: 0..1); choice -> chosen key.
    Missing -> None."""
    a = answers.get(qid)
    if not a:
        return None
    t = a.get("type")
    if t == "noul":
        return a["noul"]
    if t == "score":
        s = a["score"]
        return s / max(1, len(a.get("legend", {})) - 1) if norm else s
    if t == "choice":
        return a["choice"]
    return None


def prob(answers: dict, qid: str, option: str) -> float:
    """Probability of a specific choice option / score level."""
    return (answers.get(qid) or {}).get("probabilities", {}).get(str(option), 0.0)


def top(
    results: list[dict],
    key: str | Callable[[dict], float],
    k: int | None = None,
    threshold: float | None = None,
) -> list[dict]:
    """Sort results by a numeric key (qid of a noul/score, normalized, or fn(answers)->float),
    highest first; keep those >= threshold and at most k. Errored items are dropped."""
    fn = key if callable(key) else (lambda a: value(a, key, norm=True))
    scored = []
    for r in results:
        if r["error"]:
            continue
        v = fn(r["answers"])
        if v is None or (threshold is not None and v < threshold):
            continue
        scored.append({**r, "rank_value": v})
    scored.sort(key=lambda r: r["rank_value"], reverse=True)
    return scored[:k] if k else scored


def usage_report() -> str:
    u = _usage
    cost = u["input_tokens"] / 1e6 * PRICE_PER_M_INPUT
    return (f"[jev] requests={u['requests']} errors={u['errors']} "
            f"input_tokens={u['input_tokens']} cost=${cost:.4f}")


# ---------------------------------------------------------------- chunking helpers


def windows(lines: list[str], size: int = 40, overlap: int = 5, start: int = 1) -> list[dict]:
    """Overlapping line windows: [{"start", "end", "text"}] with 1-based inclusive line numbers."""
    out, step, i = [], max(1, size - overlap), 0
    while i < len(lines):
        chunk = lines[i:i + size]
        out.append({"start": start + i, "end": start + i + len(chunk) - 1, "text": "\n".join(chunk)})
        if i + size >= len(lines):
            break
        i += step
    return out


_NUM = re.compile(r"\d+")


def collapse_repeats(lines: list[str]) -> tuple[list[str], list[int]]:
    """Collapse runs of lines that differ only in digits (timestamps, counters).
    Returns (new_lines, original_line_numbers) so results map back to the source file."""
    out, nums, i = [], [], 0
    while i < len(lines):
        j, sig = i + 1, _NUM.sub("#", lines[i])
        while j < len(lines) and _NUM.sub("#", lines[j]) == sig:
            j += 1
        out.append(lines[i] if j - i == 1 else f"{lines[i]}  [repeated x{j - i}]")
        nums.append(i + 1)
        i = j
    return out, nums


DEFAULT_DIFF_SKIP = re.compile(
    r"(^|/)(package-lock\.json|bun\.lockb?|yarn\.lock|pnpm-lock\.yaml|uv\.lock|poetry\.lock|Cargo\.lock|go\.sum)$"
    r"|(^|/)(dist|build|node_modules|\.next|coverage|vendor)/"
    r"|\.(min\.js|min\.css|map|snap|svg|png|jpg|jpeg|gif|webp|ico|pdf|woff2?)$"
)


def git_hunks(
    rev: str | list[str] = "HEAD",
    paths: list[str] | None = None,
    cwd: str | None = None,
    skip: re.Pattern | None = DEFAULT_DIFF_SKIP,
    max_lines: int = 150,
) -> tuple[list[dict], list[str]]:
    """Split `git diff <rev>` into hunks: [{"file", "line" (new-side start), "header", "text"}].
    rev: e.g. "HEAD~5..HEAD", "main...feature", "--cached", or a list of args.
    Hunks longer than max_lines are split. Returns (hunks, skipped_files)."""
    args = ["git", "diff", "--no-color", "--no-ext-diff", "-U3"]
    args += rev if isinstance(rev, list) else rev.split()
    if paths:
        args += ["--", *paths]
    raw = subprocess.run(args, cwd=cwd, capture_output=True, text=True, errors="replace", check=True).stdout
    hunks, skipped, file, cur = [], [], None, None

    def flush() -> None:
        if cur and file:
            body = cur["lines"]
            for off in range(0, len(body), max_lines):
                part = body[off:off + max_lines]
                hunks.append({"file": file, "line": cur["line"], "header": cur["header"],
                              "text": "\n".join(part), "part": off // max_lines})

    for ln in raw.splitlines():
        if ln.startswith("diff --git "):
            flush(); cur = None
            m = re.match(r"diff --git a/(.*?) b/(.*)$", ln)
            file = m.group(2) if m else ln
            if skip and skip.search(file):
                skipped.append(file); file = None
        elif file is None:
            continue
        elif ln.startswith("@@"):
            flush()
            m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", ln)
            cur = {"line": int(m.group(1)) if m else 0, "header": ln, "lines": []}
        elif cur is not None:
            cur["lines"].append(ln)
        elif ln.startswith("Binary files"):
            skipped.append(file)
    flush()
    return hunks, skipped
