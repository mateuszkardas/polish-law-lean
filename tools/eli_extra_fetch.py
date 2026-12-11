"""Fetch ELI metadata for acts outside the in-force cache (e.g. repealed executive acts).

Usage: python tools/eli_extra_fetch.py IDS_FILE   (one "DU/YYYY/N" per line)
Writes data/cache/eli_extra/DU/YYYY/N.json; skips ids already cached there or in data/cache/eli/act.
Kept separate from data/cache/eli/act, which other tools treat as the set of in-force acts.
Uses eli_fetch.get: eli.gov.pl mirror, ~2 req/s, one thread, long back-off on WAF / 429 / 5xx.
"""
import sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eli_fetch as ef  # noqa: E402

EXTRA = ef.ROOT / "data" / "cache" / "eli_extra"


def main():
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    stats = {}
    for i, eli in enumerate(ids, 1):
        p = EXTRA / (eli + ".json")
        if p.exists() or (ef.CACHE / "act" / (eli + ".json")).exists():
            s = "cached"
        else:
            s = "ok" if ef.cached(p, "/acts/" + eli) is not None else "404"
        stats[s] = stats.get(s, 0) + 1
        if s == "404":
            ef.log(eli, s)
        if i % 200 == 0:
            ef.log(f"{i}/{len(ids)} {stats}")
    ef.log("done", stats)


if __name__ == "__main__":
    main()
