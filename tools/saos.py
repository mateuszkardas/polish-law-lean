"""SAOS (System Analizy Orzeczeń Sądowych, saos.org.pl) client: public documented JSON API, no key.

Polite use: one request at a time, >= 0.5 s apart, everything cached under data/cache/saos/ (gitignored).
Coverage checked 2026-12-12: common courts up to 12.2026 (~477k), Supreme Court to 2016, Constitutional
Tribunal to 2015, KIO to 2018, no administrative courts. Some judgment dates in the data are wrong (e.g. 3013).

search(all=..., **filters) -> list of item dicts (id, judgmentDate, courtType, caseNumber, snippet)
get(id) -> full judgment dict (textContent is HTML)
text(j) -> plain text of a judgment
"""
import hashlib, html, json, re, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache" / "saos"
BASE = "https://www.saos.org.pl/api"
UA = "poland-law-lean research client (contact via repository owner)"
_last = [0.0]


def _fetch(url, retries=5):
    for k in range(retries + 1):
        wait = 0.5 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception:
            if k == retries:
                raise
            time.sleep(min(60, 3 * 2 ** k))


def search(all=None, page_size=100, max_items=1000, **filters):
    params = {k: v for k, v in filters.items() if v is not None}
    if all:
        params["all"] = all
    key = hashlib.sha1(json.dumps([params, page_size, max_items], sort_keys=True).encode()).hexdigest()[:20]
    cf = CACHE / "search" / (key + ".json")
    if cf.exists():
        return json.loads(cf.read_text())
    out, page = [], 0
    while len(out) < max_items:
        q = dict(params, pageSize=page_size, pageNumber=page, sortingField="JUDGMENT_DATE", sortingDirection="DESC")
        d = _fetch(BASE + "/search/judgments?" + urllib.parse.urlencode(q))
        items = d.get("items") or []
        for i in items:
            out.append({"id": i["id"], "date": i.get("judgmentDate"), "court": i.get("courtType"),
                        "case": (i.get("courtCases") or [{}])[0].get("caseNumber"),
                        "snippet": re.sub(r"</?em>", "", i.get("textContent") or "")[:400]})
        if len(items) < page_size:
            break
        page += 1
    cf.parent.mkdir(parents=True, exist_ok=True)
    cf.write_text(json.dumps(out, ensure_ascii=False))
    return out


def total(all=None, **filters):
    params = {k: v for k, v in filters.items() if v is not None}
    if all:
        params["all"] = all
    d = _fetch(BASE + "/search/judgments?" + urllib.parse.urlencode(dict(params, pageSize=1)))
    return d["info"]["totalResults"]


def get(jid):
    cf = CACHE / "j" / f"{jid}.json"
    if cf.exists():
        return json.loads(cf.read_text())
    d = _fetch(f"{BASE}/judgments/{jid}")["data"]
    cf.parent.mkdir(parents=True, exist_ok=True)
    cf.write_text(json.dumps(d, ensure_ascii=False))
    return d


def text(j):
    t = j.get("textContent") or ""
    t = re.sub(r"<br\s*/?>|</p>|</div>|</h\d>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def label(j):
    cc = (j.get("courtCases") or [{}])[0].get("caseNumber")
    div = (j.get("division") or {}).get("court", {}).get("name") or j.get("courtType")
    return f"{div}, {j.get('judgmentDate')}, {cc}"
