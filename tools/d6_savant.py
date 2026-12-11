"""D6 (semantics): ask SubQ Savant (4M context) for internal inconsistencies of one whole code.

Input: the Sejm unified text (data/cache/pdf/<ELI>-U.pdf). Output: results/d6/<ELI>.json with the raw answer,
the reasoning length, usage and cost. Savant only points; every item is then read and verified by hand
(rule from CLAUDE.md: a flag is a parser/model artefact until the provision has been read).

Run: uv run --no-project python tools/d6_savant.py DU/1974/141 [effort] [max_output_tokens]
"""
import json, re, sys, time
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "d6"

PROMPT = """Jesteś legislatorem i redaktorem tekstów prawnych. Poniżej jest pełny tekst ujednolicony jednego polskiego aktu ({title}), stan z Kancelarii Sejmu. Przypisy redakcyjne zawierają listy nowelizacji i nie są normami.

Zadanie: znajdź WEWNĘTRZNE wady tego aktu, czyli takie, które widać z samego tekstu:
1. sprzeczne liczby, terminy, progi lub kwoty dla tej samej instytucji w różnych przepisach (np. 7 dni w jednym, 14 dni w drugim, gdy oba regulują ten sam termin i nie ma wyraźnego wyjątku);
2. odesłania wewnętrzne do jednostki, która w tym tekście nie istnieje albo jest oznaczona „(uchylony)”, „(pominięty)”, lub do jednostki o oczywiście innej treści niż ta, o której mowa w odesłaniu;
3. przepisy, które wzajemnie się wyłączają albo nakazują dwa różne skutki tej samej sytuacji, bez reguły kolizyjnej;
4. definicje lub pojęcia używane niespójnie (ten sam termin w dwóch znaczeniach, pojęcie zdefiniowane i potem zastąpione innym).

Nie zgłaszaj: celowych wyjątków („z zastrzeżeniem”, „chyba że”, „z wyjątkiem”), różnic dotyczących różnych instytucji, ocen celowości ani postulatów, braków poza tym aktem.

Dla każdej wady podaj DOKŁADNE oznaczenia jednostek (art., §, ust., pkt) i DOSŁOWNE cytaty z tekstu (krótkie, wystarczające do sprawdzenia), wyjaśnienie w 1–3 zdaniach i pewność 0–1. Najpewniejsze najpierw, najwyżej 40 pozycji. Odpowiedz wyłącznie tablicą JSON:
[{{"type": "liczby|odeslanie|kolizja|pojecie", "units": ["art. ..."], "quotes": ["..."], "why": "...", "confidence": 0.0}}]

TEKST AKTU:
{text}
"""


def clean(pdf):
    t = "\n".join(p.get_text() for p in pymupdf.open(str(pdf)))
    t = re.sub(r"©Kancelaria Sejmu\s+s\. \d+/\d+\s+\d{4}-\d{2}-\d{2}", "", t)
    return re.sub(r"[ \t]+", " ", t)


def main():
    eli = sys.argv[1]
    effort = sys.argv[2] if len(sys.argv) > 2 else "high"
    max_out = int(sys.argv[3]) if len(sys.argv) > 3 else 64000
    pdf = ROOT / "data" / "cache" / "pdf" / (eli.replace("/", "-") + "-U.pdf")
    text = clean(pdf)
    title = next((l.strip() for l in text.splitlines() if l.strip().startswith(("USTAWA", "KODEKS"))), eli)
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    r = subq.chat([{"role": "user", "content": PROMPT.format(title=title, text=text)}], effort=effort,
                  max_tokens=max_out, note=f"d6 {eli}", retries=1)
    rec = {"eli": eli, "effort": effort, "chars": len(text), "secs": round(time.time() - t0),
           "finish": r["finish"], "usage": r["usage"], "usd": r["usd"],
           "reasoning_chars": len(r["reasoning"] or ""), "content": r["content"]}
    (OUT / (eli.replace("/", "-") + ".json")).write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    print(eli, rec["finish"], rec["usage"], f"${rec['usd']:.4f}", rec["secs"], "s")


if __name__ == "__main__":
    main()
