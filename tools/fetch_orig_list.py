"""Fetch original PDFs (type O) and ELI details for a list of acts, newest first, politely (pdf_fetch: 1 req/s).

  python tools/fetch_orig_list.py data/flags/d7_statute_ids.txt   (log: data/logs/fetch_orig_list.log)
"""
import sys, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_fetch as pf  # noqa: E402

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
st = collections.Counter()
for i, eli in enumerate(ids, 1):
    r = pf.fetch_pdf(eli, original=True)
    st[r.split()[0]] += 1
    if i % 100 == 0 or i == len(ids):
        print(time.strftime("%T"), i, len(ids), dict(st), flush=True)
print("done", dict(st), flush=True)
