"""D6 wave 5: every in-force statute through SubQ Savant, several smaller statutes per call.

Why bundles: Savant's cost per call is dominated by its reasoning tokens (~30-100k, $0.50/M), not by the input
($0.10/M), so one call per small statute would cost ~25x the input. Each statute is self-contained for D6
(internal defects only), so packing several into one 4M-token context keeps the question the same.

Plan: acts from a list (one ELI per line), minus those already in results/d6/, texts from data/cache/pdf
(U if present, else O), greedy-packed in ELI order up to --chars per bundle (a bigger act is alone).
Calls run in parallel (--workers); results/d6_bundles/<n>.json; resumable (done bundles are skipped);
the run stops submitting when its own spend reaches --cap USD. Timing is logged for the throughput estimate.

  .venv/bin/python tools/d6_bundle.py plan  LIST [--chars 1000000] [--max-acts 15]
  .venv/bin/python tools/d6_bundle.py run   [--workers 12] [--cap 8]
"""
import argparse, json, sys, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subq
from d6_savant import clean

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "d6_bundles"
PLAN = OUT / "plan.json"
TXT = ROOT / "data" / "cache" / "d6text"
LOG = ROOT / "data" / "logs" / "d6_bundle.log"

PROMPT = """Jesteś legislatorem i redaktorem tekstów prawnych. Poniżej są pełne teksty {n} polskich ustaw (tekst ujednolicony z Kancelarii Sejmu albo, gdy go nie ma, tekst ogłoszony). Każdy akt zaczyna się wierszem „=== AKT <ELI> ===”. Przypisy redakcyjne zawierają listy nowelizacji i nie są normami. Każdy akt badaj osobno; nie porównuj aktów między sobą.

Zadanie: w każdym akcie znajdź WEWNĘTRZNE wady, czyli takie, które widać z samego tekstu tego aktu:
1. sprzeczne liczby, terminy, progi lub kwoty dla tej samej instytucji w różnych przepisach (np. 7 dni w jednym, 14 dni w drugim, gdy oba regulują ten sam termin i nie ma wyraźnego wyjątku);
2. odesłania wewnętrzne do jednostki, która w tym tekście nie istnieje albo jest oznaczona „(uchylony)”, „(pominięty)”, lub do jednostki o oczywiście innej treści niż ta, o której mowa w odesłaniu;
3. przepisy, które wzajemnie się wyłączają albo nakazują dwa różne skutki tej samej sytuacji, bez reguły kolizyjnej;
4. definicje lub pojęcia używane niespójnie (ten sam termin w dwóch znaczeniach, pojęcie zdefiniowane i potem zastąpione innym).

Nie zgłaszaj: celowych wyjątków („z zastrzeżeniem”, „chyba że”, „z wyjątkiem”), różnic dotyczących różnych instytucji, ocen celowości ani postulatów, braków poza danym aktem, przepisów zmieniających inne ustawy („pominięty”) ani przepisów przejściowych dotyczących zdarzeń zamkniętych.

Dla każdej wady podaj ELI aktu (dokładnie jak w nagłówku), DOKŁADNE oznaczenia jednostek (art., §, ust., pkt) i DOSŁOWNE cytaty z tekstu (krótkie, wystarczające do sprawdzenia), wyjaśnienie w 1–3 zdaniach i pewność 0–1. Najpewniejsze najpierw, najwyżej {cap} pozycji łącznie. Odpowiedz wyłącznie tablicą JSON:
[{{"eli": "DU/....", "type": "liczby|odeslanie|kolizja|pojecie", "units": ["art. ..."], "quotes": ["..."], "why": "...", "confidence": 0.0}}]

TEKSTY AKTÓW:
{text}
"""

lock = threading.Lock()
MAX_OUT = 160000   # 64k was spent entirely on reasoning for a 0.9 Mchar bundle (finish=length, empty answer)


def log(msg):
    line = time.strftime("%H:%M:%S ") + msg
    with lock:
        print(line, flush=True)
        with open(LOG, "a") as f:
            f.write(line + "\n")


def text_of(eli):
    TXT.mkdir(parents=True, exist_ok=True)
    cache = TXT / (eli.replace("/", "-") + ".txt")
    if cache.exists():
        return cache.read_text()
    base = ROOT / "data" / "cache" / "pdf" / eli.replace("/", "-")
    pdf = next((p for p in (Path(str(base) + "-U.pdf"), Path(str(base) + "-O.pdf")) if p.exists()), None)
    if not pdf:
        return None
    t = clean(pdf)
    cache.write_text(t)
    return t


def plan(args):
    done = {json.load(open(f))["eli"] for f in (ROOT / "results" / "d6").glob("*.json")}
    elis = [l.strip() for l in open(args.list) if l.strip() and not l.startswith("#")]
    acts, missing = [], []
    for e in sorted(set(elis) - done, key=lambda e: tuple(int(x) if x.isdigit() else x for x in e.split("/"))):
        t = text_of(e)
        (acts.append((e, len(t))) if t else missing.append(e))
    bundles, cur, size = [], [], 0
    for e, n in acts:
        if cur and (size + n > args.chars or len(cur) >= args.max_acts):
            bundles.append(cur); cur, size = [], 0
        cur.append(e); size += n
    if cur:
        bundles.append(cur)
    OUT.mkdir(parents=True, exist_ok=True)
    PLAN.write_text(json.dumps({"bundles": bundles, "missing": missing, "skipped_done": len(done)}, indent=1))
    tot = sum(n for _, n in acts)
    print(f"{len(acts)} acts, {tot/1e6:.1f} Mchar, {len(bundles)} bundles, missing {len(missing)}, done before {len(done)}")


def one(i, elis):
    out = OUT / f"{i:03d}.json"
    parts = [f"=== AKT {e} ===\n{text_of(e)}" for e in elis]
    text = "\n\n".join(parts)
    cap = min(80, 10 + 6 * len(elis))
    t0 = time.time()
    for wait in (60, 120, 180, 240, 300, 300, 300, 300):
        try:
            r = subq.chat([{"role": "user", "content": PROMPT.format(n=len(elis), cap=cap, text=text)}],
                          effort="high", max_tokens=MAX_OUT, note=f"d6w5 bundle {i:03d} ({len(elis)} acts)", retries=2)
            break
        except RuntimeError as e:   # concurrency limit (~10 parallel Savant calls): wait for a free slot
            if "Concurrent requests limit" not in str(e):
                raise
            time.sleep(wait)
            t0 = time.time()
    else:
        raise RuntimeError("concurrency limit: no free slot after ~30 min")
    rec = {"bundle": i, "elis": elis, "chars": len(text), "secs": round(time.time() - t0), "finish": r["finish"],
           "usage": r["usage"], "usd": r["usd"], "estimated": r.get("estimated"), "content": r["content"]}
    if not (rec["content"] or "").strip():      # nothing to read: keep it out of results so the next run retries
        (OUT / f"{i:03d}.empty.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
        raise RuntimeError(f"empty answer (finish={rec['finish']}, ${rec['usd']:.4f})")
    out.write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    return rec


def run(args):
    bundles = json.loads(PLAN.read_text())["bundles"]
    todo = [(i, b) for i, b in enumerate(bundles) if not (OUT / f"{i:03d}.json").exists()]
    spent = [0.0]
    t_start = time.time()
    log(f"run start: {len(todo)}/{len(bundles)} bundles, workers {args.workers}, cap ${args.cap}")
    it = iter(todo)
    with ThreadPoolExecutor(args.workers) as ex:
        futs = {}

        def submit():
            if spent[0] >= args.cap:
                return False
            nxt = next(it, None)
            if nxt is None:
                return False
            futs[ex.submit(one, *nxt)] = nxt
            return True

        for _ in range(args.workers):
            if not submit():
                break
        while futs:
            f = next(as_completed(futs))
            i, b = futs.pop(f)
            try:
                rec = f.result()
                spent[0] += rec["usd"]
                log(f"bundle {i:03d} ok {len(b)} acts {rec['chars']/1e6:.2f} Mchar {rec['secs']}s ${rec['usd']:.4f} "
                    f"finish={rec['finish']} run=${spent[0]:.3f} elapsed={round(time.time()-t_start)}s")
            except Exception as e:  # noqa: BLE001 - keep the wave going, log and retry on the next run
                log(f"bundle {i:03d} FAILED: {type(e).__name__}: {str(e)[:200]}")
            submit()
    log(f"run end: spent ${spent[0]:.3f}, elapsed {round(time.time()-t_start)}s")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("list"); p.add_argument("--chars", type=int, default=1_000_000)
    p.add_argument("--max-acts", type=int, default=15)
    r = sub.add_parser("run"); r.add_argument("--workers", type=int, default=10); r.add_argument("--cap", type=float, default=8.0)
    a = ap.parse_args()
    plan(a) if a.cmd == "plan" else run(a)
