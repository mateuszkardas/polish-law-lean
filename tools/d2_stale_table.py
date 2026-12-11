"""results/d2_stale_refs.md: references in live statutes to repealed units (D2/D3 'repealed'), after Qwen triage
and a human read of every row (rejects listed in data/flags/d2_rejects.json by (act, unit, cite))."""
import json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
R = {}
for l in open(ROOT / "data/flags/d2_triage.jsonl"):
    r = json.loads(l); R[(r["act"], r["unit"], r["cite"])] = r
F = collections.defaultdict(list)
for l in open(ROOT / "data/flags/d2.jsonl"):
    r = json.loads(l); F[(r["act"], r["unit"], r["cite"])].append(r)
_rp = ROOT / "data/flags/d2_read.json"     # rows already read by a human: [citing act, citing unit, target unit]
READ = {tuple(x) for x in json.load(open(_rp))} if _rp.exists() else set()
def mark(k, fs):
    return "" if (k[0], k[1], fs[0]["at"]) in READ else "**[nowy, nieprzeczytany]** "
rej = {tuple(x[:3]): x[3] for x in json.load(open(ROOT / "data/flags/d2_rejects.json"))}
ttl = {}
for f in (ROOT / "data/cache/eli/list/DU").glob("*.json"):
    for it in json.load(open(f))["items"]:
        ttl[it["ELI"]] = it["title"]
def short(e):
    t = ttl.get(e, e)
    t = t.split(" r. ", 1)[-1].strip(" -–.") if " r. " in t else t
    return t[:70]
rows = []
for k, fs in F.items():
    if not all(f["state"] == "repealed" for f in fs) or fs[0]["src"] != "pdf":
        continue
    t = R.get(k)
    if not t or t["verdict"] != "dangling" or (t["confidence"] or 0) < 0.8:
        continue
    rows.append((k, fs))
acc_all = [(k, fs) for k, fs in rows if k not in rej]
# citing article inside a 'Przepisy przejściowe/dostosowujące/epizodyczne' chapter: usually spent, listed apart
trans_rows = [(k, fs) for k, fs in acc_all if fs[0].get("sec") == "T"]
acc = [(k, fs) for k, fs in acc_all if fs[0].get("sec") != "T"]
by_t = collections.defaultdict(list)
for k, fs in acc:
    by_t[(fs[0]["target_act"], fs[0]["at"])].append((k, fs))
with open(ROOT / "results/d2_stale_refs.md", "w") as fo:
    fo.write(f"""# Odesłania do uchylonych przepisów w obowiązujących ustawach (D2/D3)

Stan tekstów: ujednolicone PDF ISAP (zwykle z października–grudnia 2026). Każdy wiersz bez oznaczenia „nowy” przeczytałem (cytat w kontekście).
Stan celu („uchylony”, „utracił moc” albo cały rozdział „(uchylony)”) sprawdzony automatycznie w aktualnym tekście
ISAP, a dla części wierszy ręcznie w surowym PDF. **Historii (która nowelizacja i kiedy) jeszcze nie sprawdzałem**,
poza znaleziskami opisanymi w `d3_findings.md`.

Odrzucone po przeczytaniu: {len(rej)} (przepisy przejściowe, wygasłe, COVID, początki zakresów), lista w
`data/flags/d2_rejects.json`. Nieprzeczytanych (oznaczone): {sum(1 for k, fs in acc_all if mark(k, fs))}. Zostało **{len(acc)} odesłań** do **{len(by_t)} uchylonych jednostek** w przepisach
merytorycznych. Osobno, na końcu: {len(trans_rows)} odesłań z rozdziałów „Przepisy przejściowe / dostosowujące /
epizodyczne” (zwykle przepisy wygasłe, więc najpierw trzeba sprawdzić, czy przepis jeszcze działa).

Zastrzeżenie: odesłanie do uchylonego przepisu nie zawsze jest błędem. Bywa celowe (np. przy świadczeniach za
przeszłe okresy) albo ma znaczenie tylko historyczne. To są kandydaci do opisania, a nie gotowa lista błędów.

| Uchylona jednostka | Akt | Odsyła do niej (przepis) | Fragment |
|---|---|---|---|
""")
    for (ta, at), items in sorted(by_t.items(), key=lambda x: (-len(x[1]), x[0])):
        for k, fs in items:
            c = fs[0]["context"]; i = c.find(k[2][:12])
            frag = c[max(0, i - 80):i + len(k[2]) + 30].replace("|", "/").replace("\n", " ")
            src = "ta sama ustawa" if k[0] == ta else f"{k[0]} ({short(k[0])})"
            fo.write(f"| `{at}` | {ta} ({short(ta)}) | {src} `{k[1]}` | {mark(k, fs)}…{frag}… |\n")
    fo.write("\n## Odesłania z rozdziałów przejściowych\n\n| Uchylona jednostka | Akt | Odsyła do niej (przepis) | Fragment |\n|---|---|---|---|\n")
    for k, fs in sorted(trans_rows, key=lambda x: (x[1][0]["target_act"], x[1][0]["at"])):
        c = fs[0]["context"]; i = c.find(k[2][:12])
        frag = c[max(0, i - 80):i + len(k[2]) + 30].replace("|", "/").replace("\n", " ")
        ta = fs[0]["target_act"]
        src = "ta sama ustawa" if k[0] == ta else f"{k[0]} ({short(k[0])})"
        fo.write(f"| `{fs[0]['at']}` | {ta} ({short(ta)}) | {src} `{k[1]}` | {mark(k, fs)}…{frag}… |\n")
print(len(rows), len(acc), len(by_t), "trans", len(trans_rows))
