"""Polite, resumable fetcher for the Sejm ELI API.

api.sejm.gov.pl sits behind a WAF that blocked us (2026-12-10) after a burst of heavy search requests;
eli.gov.pl/api serves the same JSON. Default: eli.gov.pl, ~2 req/s, one thread, long back-off on
"Request Rejected" / 429 / 5xx. Everything is cached under data/cache/eli/ (gitignored); reruns skip
cached files, so the job can be killed and restarted at any time.

  python tools/eli_fetch.py lists                 # DU year lists 1918..2026  -> data/cache/eli/list/DU/<year>.json
  python tools/eli_fetch.py details [--types ...] # details of in-force acts -> data/cache/eli/act/DU/<year>/<pos>.json
  python tools/eli_fetch.py act DU/2024/1002      # one act (prints JSON)
"""
import argparse, json, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache" / "eli"
BASE = "https://eli.gov.pl/api"
UA = "poland-law-lean research fetcher (polite, cached)"
MIN_INTERVAL = 0.5
_last = 0.0


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def get(path: str, retries: int = 8):
    global _last
    delay = 60
    for attempt in range(retries):
        wait = MIN_INTERVAL - (time.time() - _last)
        if wait > 0:
            time.sleep(wait)
        _last = time.time()
        req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read()
            if body.lstrip().startswith(b"<"):
                raise urllib.error.HTTPError(path, 403, "WAF Request Rejected", None, None)
            return json.loads(body)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            log(f"HTTP {e.code} on {path} (attempt {attempt+1}); sleeping {delay}s")
        except Exception as e:  # timeouts, resets
            log(f"ERR {type(e).__name__} {e} on {path} (attempt {attempt+1}); sleeping {delay}s")
        time.sleep(delay)
        delay = min(delay * 2, 1800)
    raise RuntimeError(f"giving up on {path}")


def cached(path: Path, url: str):
    if path.exists():
        return json.loads(path.read_text())
    data = get(url)
    if data is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False))
        tmp.rename(path)
    return data


def cmd_lists(args):
    for y in range(args.start, args.end + 1):
        d = cached(CACHE / "list" / "DU" / f"{y}.json", f"/acts/DU/{y}")
        log(f"list DU {y}: {len(d['items']) if d else 0}")


def all_listed():
    for f in sorted((CACHE / "list" / "DU").glob("*.json")):
        for it in json.loads(f.read_text())["items"]:
            yield it


def cmd_details(args):
    types = set(args.types)
    todo = [it for it in all_listed()
            if it.get("type") in types and (args.all_status or it.get("status") in set(args.statuses))]
    # regulations first (D1 needs them), then by year descending
    order = {t: i for i, t in enumerate(args.types)}
    todo.sort(key=lambda it: (order[it["type"]], -it["year"], it["pos"]))
    log(f"details: {len(todo)} acts of types {args.types}")
    done = 0
    for it in todo:
        p = CACHE / "act" / "DU" / str(it["year"]) / f"{it['pos']}.json"
        if not p.exists():
            cached(p, f"/acts/DU/{it['year']}/{it['pos']}")
        done += 1
        if done % 250 == 0:
            log(f"details {done}/{len(todo)}")
    log(f"details finished {done}/{len(todo)}")


def cmd_act(args):
    pub, y, pos = args.eli.split("/")
    print(json.dumps(cached(CACHE / "act" / pub / y / f"{pos}.json", f"/acts/{pub}/{y}/{pos}"), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(required=True)
    a = sub.add_parser("lists"); a.add_argument("--start", type=int, default=1918); a.add_argument("--end", type=int, default=2026); a.set_defaults(f=cmd_lists)
    a = sub.add_parser("details"); a.add_argument("--types", nargs="+", default=["Rozporządzenie", "Ustawa"]); a.add_argument("--all-status", action="store_true")
    a.add_argument("--statuses", nargs="+", default=["obowiązujący", "akt posiada tekst jednolity"]); a.set_defaults(f=cmd_details)
    a = sub.add_parser("act"); a.add_argument("eli"); a.set_defaults(f=cmd_act)
    args = ap.parse_args()
    args.f(args)
