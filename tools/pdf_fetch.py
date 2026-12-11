"""Download the freshest official text PDF for statutes.

For each act: details (cached via eli_fetch) -> prefer 'U' (ISAP unified text, kept current after every
amendment, e.g. Prawo budowlane dated 2026-12-01), else 'O' (as published; current if never amended).
Saved as data/cache/pdf/<PUB>-<year>-<pos>-<type>.pdf. Polite: 1 req/s (shares the WAF with eli_fetch).

  python tools/pdf_fetch.py basis      # every statute cited as basis by an in-force regulation (from cached details)
  python tools/pdf_fetch.py statutes   # every in-force statute in the year lists
  python tools/pdf_fetch.py regs       # every in-force regulation (for preambles, M1/D1)
  python tools/pdf_fetch.py one DU/1994/414
"""
import json, glob, sys, time, urllib.parse, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eli_fetch as ef

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "cache" / "pdf"
ORIG = ROOT / "data/cache/pdf_orig"
ef.MIN_INTERVAL = 1.0
LIVE = {"obowiązujący", "akt posiada tekst jednolity"}


def details(eli: str):
    pub, y, pos = eli.split("/")
    return ef.cached(ef.CACHE / "act" / pub / y / f"{pos}.json", f"/acts/{pub}/{y}/{pos}")


def pick(d):
    texts = {t["type"]: t["fileName"] for t in d.get("texts") or []}
    for t in ("U", "O"):
        if t in texts and texts[t].lower().endswith(".pdf"):
            return t, texts[t]
    return None, None


def fetch_pdf(eli: str, original: bool = False):
    """original=True: the act as published (type O) into data/cache/pdf_orig/ - needed to read amendments,
    which unified texts show as '(pominięty)'. Kept apart so the unit index never mixes it with current texts."""
    d = details(eli)
    if not d:
        return "no-details"
    if original:
        texts = {t["type"]: t["fileName"] for t in d.get("texts") or []}
        typ, fn = ("O", texts["O"]) if texts.get("O", "").lower().endswith(".pdf") else (None, None)
    else:
        typ, fn = pick(d)
    if not typ:
        return "no-pdf"
    pub, y, pos = eli.split("/")
    out = ORIG if original else OUT
    dst = out / f"{pub}-{y}-{pos}-{typ}.pdf"
    if dst.exists():
        return "cached"
    wait = ef.MIN_INTERVAL - (time.time() - ef._last)
    if wait > 0:
        time.sleep(wait)
    ef._last = time.time()
    url = f"{ef.BASE}/acts/{pub}/{y}/{pos}/text/{typ}/{urllib.parse.quote(fn)}"  # ELI names may contain spaces
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ef.UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                body = r.read()
            if not body.startswith(b"%PDF"):
                raise RuntimeError("not a PDF (WAF?)")
            out.mkdir(parents=True, exist_ok=True)
            tmp = dst.with_suffix(".tmp")
            tmp.write_bytes(body)
            tmp.rename(dst)
            return f"ok {typ} {len(body)//1024}KB"
        except (ValueError, urllib.error.HTTPError) as e:
            if isinstance(e, urllib.error.HTTPError) and e.code in (429, 500, 502, 503, 504):
                ef.log(f"pdf {eli} attempt {attempt+1}: {e}; sleeping {60*(attempt+1)}s")
                time.sleep(60 * (attempt + 1))
                continue
            ef.log(f"pdf {eli}: permanent error {e}")  # bad URL or 404: retrying cannot help
            return "failed"
        except Exception as e:
            ef.log(f"pdf {eli} attempt {attempt+1}: {e}; sleeping {60*(attempt+1)}s")
            time.sleep(60 * (attempt + 1))
    return "failed"


def basis_ids():
    ids = {}
    for f in glob.glob(str(ROOT / "data/cache/eli/act/DU/*/*.json")):
        d = json.load(open(f))
        if d.get("type") == "Rozporządzenie" and d.get("status") in LIVE:
            for b in (d.get("references") or {}).get("Podstawa prawna", []):
                ids[b["id"]] = ids.get(b["id"], 0) + 1
    return [k for k, _ in sorted(ids.items(), key=lambda x: -x[1])]


def reg_ids():
    out = []
    for it in ef.all_listed():
        if it.get("type") == "Rozporządzenie" and it.get("status") in LIVE:
            out.append(it["ELI"])
    return sorted(out, key=lambda e: (-int(e.split("/")[1]), int(e.split("/")[2])))


def statute_ids():
    out = []
    for it in ef.all_listed():
        if it.get("type") == "Ustawa" and it.get("status") in LIVE:
            out.append(it["ELI"])
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "orig":      # pdf_fetch.py orig ELI [ELI ...]
        for e in sys.argv[2:]:
            print(e, fetch_pdf(e, original=True), flush=True)
        sys.exit(0)
    ids = {"basis": basis_ids, "statutes": statute_ids, "regs": reg_ids}.get(mode, lambda: [sys.argv[2]])()
    ef.log(f"pdf_fetch {mode}: {len(ids)} acts")
    for i, eli in enumerate(ids, 1):
        r = fetch_pdf(eli)
        if not r.startswith("cached"):
            ef.log(f"{i}/{len(ids)} {eli} {r}")
    ef.log("pdf_fetch finished")
