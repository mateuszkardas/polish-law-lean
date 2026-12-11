"""Triage D8 flags (Polish statute -> EU act no longer in force) with the local LLM (llama-server :8000, free).

One question per (statute, unit, CELEX): is the reference intentionally historical/transitional, or does an operative
provision point at the expired EU act as if it still applied? Output data/flags/d8_triage.jsonl. The model only
sorts; every 'operative' item is read by hand (CLAUDE.md).

  .venv/bin/python tools/d8_triage.py
"""
import os
import csv, json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from d8_eu_refs import load_units

ROOT = Path(__file__).resolve().parent.parent
URL = os.environ.get("LOCAL_LLM_URL", "http://localhost:8000/v1/chat/completions")
OUT = ROOT / "data/flags/d8_triage.jsonl"

SYSTEM = """You review references from Polish statutes to EU legal acts. The cited EU act is no longer in force (its end-of-validity date is given). Decide what the Polish provision does with it. Answer with one JSON object:
{"verdict": "historical" | "operative" | "title_or_list" | "unsure", "confidence": 0.0-1.0, "reason": "<one sentence in English>"}
- historical: the provision deliberately concerns the past: an old programming period or financial framework (e.g. 2007-2013), cases, approvals, certificates, type-approvals or decisions issued under the old act, transitional or closing rules, definitions kept for old situations, repeal lists.
- operative: the provision governs current situations and applies, requires compliance with, or defines terms by the expired EU act as if it still applied (it should cite the successor act).
- title_or_list: the expired act is only named inside the title of another (newer) EU act, e.g. "... repealing Directive X", or inside a list of acts amended by another act.
- unsure: the text does not allow a decision."""


def ask(payload, retries=4):
    body = json.dumps({"model": "local", "messages": [{"role": "system", "content": SYSTEM},
                                                      {"role": "user", "content": payload}],
                       "max_tokens": 400, "temperature": 0, "response_format": {"type": "json_object"},
                       "chat_template_kwargs": {"enable_thinking": False}}).encode()
    err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=600) as r:
                d = json.load(r)
            return json.loads(re.search(r"\{.*\}", d["choices"][0]["message"]["content"], re.S).group(0))
        except Exception as e:  # noqa: BLE001 - server restart after a GPU hang: the watchdog brings it back
            err = e
            time.sleep(30 * (i + 1))
    return {"verdict": "error", "confidence": 0, "reason": str(err)[:200]}


def main():
    units, _ = load_units()
    meta = {r["eli"]: r for r in csv.DictReader(open(ROOT / "data/flags/statutes_meta.csv"))}
    flags = [json.loads(l) for l in open(ROOT / "data/flags/d8.jsonl")]
    seen, items = set(), []
    for f in flags:
        k = (f["eli"], f["addr"], f["celex"])
        if k in seen:
            continue
        seen.add(k)
        items.append(f)
    done = set()
    if OUT.exists():
        done = {(r["eli"], r["addr"], r["celex"]) for r in map(json.loads, open(OUT)) if r["verdict"] != "error"}
    todo = [f for f in items if (f["eli"], f["addr"], f["celex"]) not in done]
    print(f"{len(items)} items, {len(todo)} to ask", flush=True)

    def one(f):
        text = units.get((f["eli"], f["addr"]), ("", False))[0]
        m = meta.get(f["eli"], {})
        payload = (f"Polish statute: {m.get('tytul', f['eli'])} ({f['eli']}), enacted {m.get('data_aktu', '?')}\n"
                   f"Provision: {f['addr']}\nCited EU act: CELEX {f['celex']}, end of validity {f['eov']}\n"
                   f"Citation: {f['cite']}\n\nFull text of the provision:\n{text[:6000]}")
        return {**{k: f[k] for k in ("eli", "addr", "celex", "eov", "cite")}, **ask(payload)}

    with ThreadPoolExecutor(2) as ex, open(OUT, "a") as out:
        for n, r in enumerate(ex.map(one, todo), 1):
            out.write(json.dumps(r, ensure_ascii=False) + "\n")
            out.flush()
            if n % 25 == 0:
                print(n, flush=True)


if __name__ == "__main__":
    main()
