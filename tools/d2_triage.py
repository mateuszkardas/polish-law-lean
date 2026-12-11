"""Triage D2/D3 flags with the local LLM (llama-server :8000, free) before a human reads them.

For every flagged citation (act, unit, cite) the model sees: the citing provision, how the detector resolved the
reference, the flagged targets with their state, and the real units of the target article (or the neighbouring
article numbers if the article itself is absent). It answers JSON:
  verdict: parser_error | other_act | historical_ok | dangling | unsure, confidence, reason
Only 'dangling'/'unsure' go to human review. Resumable; output data/flags/d2_triage.jsonl.

  python tools/d2_triage.py [--limit N] [--only-acts DU/1974/141 ...]
"""
import os
import json, re, sys, time, collections, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/flags/d2_triage.jsonl"
URL = os.environ.get("LOCAL_LLM_URL", "http://localhost:8000/v1/chat/completions")
THINK = "--no-think" not in sys.argv

SYSTEM = """You check cross-references in Polish statutes for drafting errors. A detector flagged a citation whose
target unit seems not to exist (state "missing") or to be repealed (state "repealed") in the act the detector
thinks it refers to. Detectors make mistakes; decide which case this is.

Verdicts:
- "parser_error": the target text shown DOES contain the cited unit (maybe the detector mis-addressed it, e.g. ust vs §,
  a superscript number like 33^1, a lettered point), or the citation string was misread from the sentence.
- "other_act": the citation refers to a different act than the detector assumed (an act named later or earlier in the
  sentence, in the parent provision's lead-in, EU law, "tej ustawy" pointing elsewhere, a code cited by name).
- "historical_ok": the reference is intentionally to a repealed/old provision: transitional or final provisions,
  "w brzmieniu dotychczasowym", "przed dniem wejścia w życie", entry-into-force lists, provisions about past periods.
- "dangling": the citation really points to a unit that does not exist or is repealed in the act it refers to,
  and the citing provision is meant to apply today (a drafting error / stale reference).
- "unsure": cannot tell from what is shown.

First reason, then decide. Answer only with JSON, keys in this order:
{"reason": "2-3 short English sentences: what the citation points to, whether that unit exists in target_article_text, why",
 "verdict": "...", "confidence": 0.0-1.0}"""


def load_texts(acts_needed):
    texts = collections.defaultdict(dict)
    for f, src in (("data/units.jsonl", "lex"), ("data/units_pdf.jsonl", "pdf")):
        p = ROOT / f
        seen = set()
        for l in open(p):
            if '"eli": "' not in l:
                continue
            eli = l.split('"eli": "', 1)[1].split('"', 1)[0]
            if eli not in acts_needed:
                continue
            u = json.loads(l)
            if src == "pdf" and eli not in seen:
                texts[eli] = {}
                seen.add(eli)
            texts[eli][u["addr"]] = (u["text"] or "", u["repealed"])
    return texts


def titles():
    t = {}
    for f in (ROOT / "data/cache/eli/list/DU").glob("*.json"):
        for it in json.load(open(f))["items"]:
            t[it["ELI"]] = it["title"]
    return t


def art_key(a):
    m = re.match(r"(\d+)([a-z]*)(?:\^(\d+)([a-z]*))?", a)
    return (int(m.group(1)), m.group(2), int(m.group(3) or 0), m.group(4)) if m else (10**9, a, 0, "")


def target_view(units, target, limit=5000):
    art = target.split("/")[0]
    rows = [(a, t, r) for a, (t, r) in units.items() if a == art or a.startswith(art + "/")]
    if rows:
        out = []
        for a, t, r in rows:
            out.append(f"{a}: {'(uchylony) ' if r else ''}{t[:220]}")
        s = "\n".join(out)
        return s[:limit]
    arts = sorted({a.split("/")[0].split(":")[1] for a in units if a.startswith("art:")}, key=art_key)
    want = art_key(art.split(":")[1]) if ":" in art else None
    if want is None:
        return "(target act has no such unit)"
    near = sorted(arts, key=lambda x: abs(art_key(x)[0] - want[0]))[:16]
    return f"(article {art} does not exist in the target text; nearby articles: {', '.join(sorted(near, key=art_key))})"


def _call(payload, think, max_tokens):
    body = json.dumps({"model": "local", "messages": [{"role": "system", "content": SYSTEM},
                                                      {"role": "user", "content": payload}],
                       "max_tokens": max_tokens, "temperature": 0,
                       **({} if think else {"response_format": {"type": "json_object"}}),
                       "chat_template_kwargs": {"enable_thinking": think}}).encode()
    req = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)


def ask(payload, retries=4):
    err = None
    for i in range(retries):
        try:
            d = _call(payload, THINK, 4000 if THINK else 500)
        except Exception as e:            # server restart (Xid 8 hang) -> watchdog brings it back
            err = e
            time.sleep(30 * (i + 1))
            continue
        txt = d["choices"][0]["message"].get("content") or ""
        m = re.search(r"\{.*\}", txt, re.S)
        if m:
            try:
                out = json.loads(m.group(0))
                out["tokens"] = d["usage"]["completion_tokens"]
                return out
            except ValueError:
                pass
        # thinking ran out of budget or produced no JSON: one fast answer without thinking
        try:
            d = _call(payload, False, 500)
            out = json.loads(re.search(r"\{.*\}", d["choices"][0]["message"]["content"], re.S).group(0))
            out["fallback"] = True
            return out
        except Exception as e:
            err = e
    return {"verdict": "error", "confidence": 0, "reason": str(err)[:200]}


def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    only = set(sys.argv[sys.argv.index("--only-acts") + 1:]) if "--only-acts" in sys.argv else None
    rows = [json.loads(l) for l in open(ROOT / "data/flags/d2.jsonl")]
    groups = collections.OrderedDict()
    for r in rows:
        if only and r["act"] not in only:
            continue
        groups.setdefault((r["act"], r["unit"], r["cite"]), []).append(r)
    done = set()
    if OUT.exists():
        for l in open(OUT):
            d = json.loads(l)
            if d["verdict"] != "error":
                done.add((d["act"], d["unit"], d["cite"]))
    todo = [k for k in groups if k not in done][:limit]
    print(f"groups {len(groups)}, done {len(done)}, todo {len(todo)}", flush=True)
    acts = {k[0] for k in todo} | {r["target_act"] for k in todo for r in groups[k]}
    texts, ttl = load_texts(acts), titles()

    def one(k):
        g = groups[k]
        act, unit, cite = k
        citing = texts.get(act, {}).get(unit, ("", False))[0] or g[0]["context"]
        i = citing.find(cite[:20])
        if i >= 0:
            citing = citing[:i] + "[[" + citing[i:i + len(cite)] + "]]" + citing[i + len(cite):]
        tg = g[0]["target_act"]
        payload = json.dumps({
            "citing_act": ttl.get(act, act), "citing_unit": unit, "citing_text": citing[:2500],
            "parent_lead_in": texts.get(act, {}).get(unit.rsplit("/", 1)[0], ("", 0))[0][:600] if "/" in unit else "",
            "citation": cite,
            "detector_resolved_to": ttl.get(tg, tg) + (" (the citing act itself)" if tg == act else ""),
            "note": "target_article_text below is the CURRENT text of that resolved act (" + ttl.get(tg, tg)[:80] + "), not of the citing act" if tg != act else "target_article_text below is from the citing act itself",
            "flagged_targets": [{"unit": r["target"], "state": r["state"]} for r in g][:12],
            "target_article_text": target_view(texts.get(tg, {}), g[0]["target"]),
        }, ensure_ascii=False)
        a = ask(payload)
        return {"act": act, "unit": unit, "cite": cite, "target_act": tg,
                "targets": [r["target"] for r in g], "states": sorted({r["state"] for r in g}), "kind": g[0]["kind"],
                **{x: a.get(x) for x in ("verdict", "confidence", "reason", "tokens", "fallback")}}

    with OUT.open("a") as fo, ThreadPoolExecutor(2) as ex:
        for n, res in enumerate(ex.map(one, todo), 1):
            fo.write(json.dumps(res, ensure_ascii=False) + "\n"); fo.flush()
            if n % 50 == 0:
                print(time.strftime("%H:%M:%S"), n, "/", len(todo), flush=True)
    c = collections.Counter()
    for l in open(OUT):
        c[json.loads(l)["verdict"]] += 1
    print(dict(c))


if __name__ == "__main__":
    main()
